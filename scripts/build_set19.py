#!/usr/bin/env python3
"""Build a static Set 19 version of the existing augment reference.

Game text and art: Riot Data Dragon. Only factual name/rarity/round and
letter ratings are taken from the independent reference pages. The practical
notes are original editorial heuristics, not copied from BunnyMuffins.
"""
from collections import defaultdict, Counter
from datetime import date
from difflib import SequenceMatcher
from html import unescape
from pathlib import Path
import json
import re
import unicodedata
import urllib.request
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
RIOT_BASE = "https://ddragon.leagueoflegends.com/cdn/16.23.1"
RIOT = RIOT_BASE + "/data/en_US/tft-augments.json"
STAGES = "https://tft-boost.net/tierlist/augments"
RANK_URLS = {"Silver": "https://tftguide.org/en/augments/silver",
             "Gold": "https://tftguide.org/en/augments/gold",
             "Prismatic": "https://tftguide.org/en/augments/prism"}
DISABLED_SOURCE = "https://tftraits.com/augments/"
PATCH = "https://teamfighttactics.leagueoflegends.com/en-gb/news/game-updates/teamfight-tactics-patch-19-1/"
DISABLED = {"Bronze For Life", "Bronze For Life II", "Challenger's Grace",
            "Clockwork Accelerator", "Cognitive Tax", "Cognitive Tax+",
            "Component Buffet", "Explosive Growth", "Explosive Growth+",
            "Going Long", "Know Your Enemy", "Loaded Dice", "Malicious Monetization",
            "Retribution", "Stand United"}
ROUNDS = ("2-1", "3-2", "4-2")
TIERS = ("Silver", "Gold", "Prismatic")
UA = "Mozilla/5.0 (compatible; personal TFT augment reference; data snapshot)"

def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(request, timeout=40) as response:
        return response.read().decode("utf-8-sig")

def soup(url):
    return BeautifulSoup(fetch(url), "html.parser")

def clean(s):
    s = str(s or "").replace("\r", " ").replace("\n", " ")
    s = re.sub(r"<br\s*/?>", " ", s, flags=re.I)
    s = re.sub(r"<[^>]*>", "", s)
    return re.sub(r"\s+", " ", unescape(s)).strip()

def norm(s):
    s = unicodedata.normalize("NFKC", clean(s)).casefold().replace("’", "'")
    return re.sub(r"[^\w+]", "", s)

def aliases(s):
    n = norm(s)
    result = {n}
    # The first tier of several legacy augments dropped its 'I' in Set 19.
    if re.search(r"\sI$", s):
        result.add(norm(s[:-2]))
    else:
        result.add(norm(s + " I"))
    return result

def original_guide(name, desc, tier, tags):
    n = norm(name)
    if n in {norm(x) for x in DISABLED}:
        return "Currently marked disabled; not a normal draft option."
    if re.match(r"Pyramid Scheme, Level [2-8]$", name, re.I):
        return "Received through Pyramid Scheme rather than selected as a normal augment."
    specific = {
        "3/4 Time": "Flexible opener; use the immediate resources for tempo or interest. Do not force the eventual random unit.",
        "4/4 Time": "Use the resources to stabilize Stage 3 while leaving room for the incoming 4-cost.",
        "Advanced Loan": "Strong immediate economy if you can convert the gold into a board or interest; plan for the lower next augment tier.",
        "Advanced Loan+": "Use the cash for a decisive Stage 3 upgrade or level; budget for the lower next augment tier.",
        "Aim High": "Fast 8/9 option only if you can realistically unlock and field multiple distinct legendary champions.",
        "All That Shimmers": "Pick an economy artifact your current board can activate consistently; avoid sacrificing too much tempo for gold.",
        "All That Shimmers+": "Prioritize a gold-generating artifact that works immediately with your upgraded units.",
        "Augmented Power": "Delayed power; prefer when your Stage 3 board is stable enough to pass on immediate combat strength.",
        "Axe Crescendo": "Olaf reroll direction. Commit with early copies, usable AD items, and a credible frontline.",
        "Bite Marks": "Elise carry reroll; look for early copies and AP melee sustain before committing.",
        "Dancin' n' Prancin'": "Lillia carry reroll; prioritize early copies, AP fighter items and enough frontline support.",
        "He's Electric": "Kennen carry reroll; early takedowns and itemized Kennen matter for permanent scaling.",
        "Punch Line": "Sett reroll; take with copies and AD fighter items, and keep enough frontline to let him work.",
        "Lifeguard on Duty": "Renekton reroll direction; take with copies and AD fighter items. Passive scaling was reduced in 19.1c.",
        "Tibbers! I Can't See the Stage": "Annie/Tibbers reroll direction; seek early Annie copies and compatible caster items.",
        "Backline Blueprint": "Good for flexible openers with a frontline; let the awarded champion and emblem guide your pivot.",
        "Frontline Foundation": "Strengthens an early tank and provides direction; useful if the emblem can support your eventual board.",
        "Backup Bows": "Best when your opener has attack speed users and bow-based carry options; slam an item early to preserve HP.",
        "Carve a Path": "Prefer AD openers and physical damage carries that can complete the damage quest quickly.",
        "Flowing Tears": "Prefer frequent casters and usable mana-item slams so the delayed tears arrive on time.",
        "Extra Buckles": "Useful if tank items are scarce and your frontline can accumulate the required damage taken.",
        "Battle of the Bands": "Fits flexible boards already able to maintain two useful bands without fielding weak units just for the bonus.",
        "Big Solo": "Heartsteel-specific. Compare the boosted Biases with the opportunity cost of the other augment and a normal flex board.",
        "Small Squad": "Heartsteel splash direction; only commit if its small-trait bonus fits your main carry and frontline.",
        "Dance Party": "Choreographer direction with an upgraded, winning board; the payout depends on survivors.",
        "Deathbringer": "Rock direction early; maximize Idol scaling with upgrades and takedowns rather than waiting on a weak board.",
        "Rock All Nite": "Rock direction with a durable Idol/frontline so the fight lasts long enough to gain value.",
        "Dig on This": "Jazz flex board with multiple meaningful active traits; avoid forcing weak units solely to gain trait count.",
        "Death by a Thousand Cuts": "Swiftstriker opener with attack-speed users; accelerate the attack milestones without compromising board strength.",
        "Light up the Sky": "Ionic Spark direction with an upgraded board; favor extended fights where repeated damage matters.",
        "reroll.exe": "Hyperpop economy or reroll direction. Use early Ziggs and Hype to generate extra rolls rather than rolling blindly.",
        "Star Power": "K/DA reroll direction; strongest when early K/DA copies let you repeatedly complete two-star upgrades.",
        "Pain into Passion": "True Damage commitment; plan your Bling and A/B-side win/loss pattern, and preserve enough HP to cash out.",
        "Unearthed Treasure": "Beach Pop direction; position to empower several useful Beach Pop units and keep the board strong.",
        "Trait Ladder": "Flex direction; plan the next meaningful trait milestones and don't destroy a strong board to chase them.",
        "Pyramid Scheme": "Late-game economy choice; judge whether enough player combats remain to spread the scheme.",
        "Prismatic Ticket": "Reroll or high-roll-down strategy. Take if you have a clear target and enough time and gold to use the extra rolls.",
        "World Tour": "Early long-term item economy; strongest when you can afford to wait for multiple completed-item payouts.",
        "The Drop": "Combat power for longer fights; a durable frontline makes the delayed heal and damage more reliable.",
        "The Drop II": "Useful on a stable board with long fights; ensure the frontline lives until the delayed effect.",
        "Called Shot": "Only take if scouting suggests you can maintain a strong win streak; an immediate loss undermines the payoff.",
        "Calculated Loss": "Fits deliberate early loss-streak economy; stabilize on schedule rather than losing unnecessary HP.",
        "Clear Mind": "Fast-leveling option if the current board can stay competitive while keeping the bench empty.",
        "Cluttered Mind": "Fast-leveling option with a cheap full bench; avoid blocking key upgrades and pivots.",
        "Level Up!": "Fast 8/9 plan; spend efficiently on levels while keeping enough gold for the stabilization roll.",
        "Time Skip": "Only with a board that can survive the shop lock; plan the level and roll timing after the XP arrives.",
        "Commerce Core": "Late reroll or level 8 roll-down; best when you have specific valuable upgrades and time to spend recurring rolls.",
        "The Golden Egg": "Greedy late pick; require enough HP and board strength to survive the hatch timer.",
        "Call To Chaos": "High-variance bailout or flexible late board; take only if several reward types can realistically help.",
        "Flexible": "Emblem-driven flex; only chase verticals that your items, units and emblem draws actually support.",
        "The Trait Tree": "Emblem-driven direction; adapt to the actual emblem combination rather than force a predetermined comp.",
        "The Trait Tree+": "Emblem-driven pivot with an established Stage 3 board; use the Reforger if the trait mix is unusable.",
        "Recombobulator": "Scout the costs of your current board and assess the risk of losing a coherent upgraded composition.",
        "Double Trouble": "Reroll-oriented: pick a useful duplicate carry or frontline pair and budget board slots for both.",
        "Pandora's Bench": "Useful for a clear reroll or high-cost upgrade plan; preserve pairs and use the rotating slots deliberately.",
        "Pandora's Items": "Flexible if item direction is unclear or components are awkward; still slam usable tempo items.",
        "Twin Guardians": "Best if two strong front-row tanks can safely hold the frontline without losing essential positioning.",
        "Hold the Line": "Front-row-heavy board with meaningful backline damage; maximize the buff without exposing carries.",
        "Rare Collection": "Best when the comp naturally fields several useful unlockable champions; don't force low-quality units for stacks.",
        "One Buff Two Buff": "Flexible when both buffs have good users or immediate carry and tank item gaps need filling.",
        "Lifeguard on Duty": "Renekton reroll; commit only with copies, AD fighter items and a supporting board. His scaling was nerfed on Dec 8.",
        "Magic Roll": "Flexible reward augment; compare immediate tempo and economy needs and be ready for different outcomes.",
        "Cheat Code": "Take if you can execute the requested actions without damaging your economy or positioning.",
        "Cheat Code II": "Plan each code around natural game actions; avoid sacrificing important tempo just to unlock a reward.",
        "Cheat Code III": "Highest-commitment code rewards; plan actions and timing around your actual board and economy."
    }
    by_name = {norm(k): v for k,v in specific.items()}
    if n in by_name:
        return by_name[n]
    if name.endswith(" Prismatic Tour") or name.endswith(" Prismatic Tour+"):
        trait = name.split(" Prismatic Tour")[0]
        return f"High-commitment {trait} vertical. Check the quest in the effect, the time remaining, your copies and emblem access before taking."
    if name.endswith(" Circlet") or name.endswith(" Crown"):
        trait = name.rsplit(" ",1)[0]
        return f"{trait} emblem direction. Prefer when the emblem unlocks a meaningful breakpoint and the granted item fits your carry or tank."
    if "Hero" in tags:
        return "Hero carry direction; commit only with enough early copies, suitable items and an upgrade plan."
    if "Traits" in tags:
        return "Trait or composition-specific; take when your current units and items support the required breakpoint."
    if "Leveling" in tags:
        return "Best for a realistic fast-leveling route; ensure enough gold remains to roll for upgrades at the next power spike."
    if "Reroll" in tags:
        return "Use with a clear upgrade target and the appropriate shop odds; avoid spending rolls before the planned level."
    if "Econ" in tags:
        return "Economy option; prefer when the payout timing fits your leveling or reroll plan and you can afford the tempo cost."
    if "Items" in tags:
        if "AP" in tags and "AD" not in tags:
            return "Prefer a caster/AP direction with usable item slots; prioritize an immediate slam if it protects health."
        if "AD" in tags and "AP" not in tags:
            return "Prefer an AD/attack-speed direction with compatible holders; use the items to maintain tempo."
        return "Take when the extra item power fills a real carry or frontline gap, ideally with upgraded holders."
    if "Combat" in tags:
        if "AD" in tags and "AP" not in tags:
            return "Best with a coherent physical-damage board and upgraded carry; compare immediate combat value."
        if "AP" in tags and "AD" not in tags:
            return "Best with upgraded magic-damage or caster units that benefit directly from the effect."
        return "Prefer when your current or planned board can activate the combat effect consistently."
    return "Conditional pick: check the effect's trigger, your board strength and whether the reward fits your intended level or carry."

def classify(name, desc):
    text = (name + " " + desc).casefold()
    tags = []
    def add(tag, condition):
        if condition and tag not in tags:
            tags.append(tag)
    add("Traits", bool(re.search(r"\bemblems?\b|\btraits?\b|prismatic quest|\b(?:heartsteel|beach pop|hyperpop|k/da|pentakill|ionic spark|true damage|choreographer|swiftstriker|jazz|illbeats|renegade)\s+(?:champions|allies|active|biases|emblem)", text)))
    add("Hero", "your strongest" in text and "becomes" in text)
    add("Econ", bool(re.search(r"\b(?:gold|interest|economy|loot orb)\b", text)))
    add("Reroll", bool(re.search(r"\b(?:rerolls?|shop refreshes?|duplicators?|3.star|three.star)\b", text)))
    add("Leveling", bool(re.search(r"\b(?:xp|experience|level up|reach level|buy xp)\b", text)))
    add("Items", bool(re.search(r"\b(?:items?|components?|artifacts?|anvils?|gloves|recurve bow|needlessly large rod|b\.f\. sword|tear of the goddess|giant.s belt|radiant|reforger)\b", text)))
    add("Combat", bool(re.search(r"\b(?:armor|magic resist|damage|health|shield|heal|durability|attack speed|critical strike|mana regen|omnivamp|combat start|stun)\b", text)))
    add("AD", bool(re.search(r"\b(?:attack damage|physical damage|b\.f\. sword|recurve bow|deathblade|attack speed)\b", text)))
    add("AP", bool(re.search(r"\b(?:ability power|magic damage|mana regen|needlessly large rod|tear of the goddess|deathcap|caster)\b", text)))
    return tags

def rank_data(url, tier):
    page = soup(url)
    title = clean(page.title.get_text() if page.title else page.get_text(" ", strip=True)[:300])
    if "19" not in title and not re.search(r"Set\s*19", page.get_text(" ", strip=True)[:1000], re.I):
        raise RuntimeError(f"Rank source is not Set 19: {url}")
    ranks = defaultdict(list)
    for img in page.find_all("img", alt=True):
        name = clean(img.get("alt"))
        if not name or len(name)>85:
            continue
        for parent in list(img.parents)[:6]:
            parts = [clean(x) for x in parent.stripped_strings]
            if len(parts)>15 or len(" ".join(parts))>1100:
                break
            if not any(norm(p)==norm(name) for p in parts):
                continue
            candidates = [p for p in parts if p in ("S","A","B","C","D","E")]
            if len(candidates)==1:
                ranks[norm(name)].append(candidates[0])
                break
            # Some cards display the rank as a badge title rather than text.
            for el in parent.find_all(attrs={"title": True}):
                m = re.fullmatch(r"(?:Tier\s*)?([SABCDE])(?:\s*Tier)?", str(el["title"]).strip(), re.I)
                if m:
                    ranks[norm(name)].append(m.group(1).upper())
                    break
            if norm(name) in ranks:
                break
    return {k: vals for k,vals in ranks.items() if k}

def get_rank(name,tier,rank_maps):
    if tier not in rank_maps:
        return "Unranked"
    m = rank_maps[tier]
    vals = m.get(norm(name))
    if not vals:
        for alt in aliases(name)-{norm(name)}:
            if alt in m:
                vals = m[alt]
                break
    # Distinct same-name stage variants may have different scores. Do not
    # arbitrarily assign one of the conflicting scores.
    return vals[0] if vals and len(set(vals))==1 else "Unranked"

def main():
    source = json.loads(fetch(RIOT))
    data = source["data"]
    raw = [v for v in data.values() if isinstance(v,dict) and v.get("name") and v.get("description")]
    if len(raw)<280 or sum("19" in str(v.get("id","")) for v in raw)<40:
        raise RuntimeError(f"Riot export is unexpectedly small or not Set 19 ({len(raw)})")
    names = {norm(v["name"]): v["name"] for v in raw}
    alias_names = {}
    for v in raw:
        for a in aliases(v["name"]):
            alias_names.setdefault(a, norm(v["name"]))
    table = soup(STAGES)
    if "Set 19" not in table.get_text(" ",strip=True)[:6000]:
        raise RuntimeError("Stage reference is not Set 19")
    stage_rows = defaultdict(list)
    for tr in table.find_all("tr"):
        cells = tr.find_all("td",recursive=False)
        if len(cells)<4:
            continue
        name = clean(cells[0].get_text(" ",strip=True))
        tier_match = re.search(r"\b(Silver|Gold|Prismatic)\b", cells[1].get_text(" ",strip=True),re.I)
        if not tier_match:
            continue
        tier = tier_match.group(1).title()
        key = norm(name)
        if key not in names:
            key = alias_names.get(key,key)
        if key not in names:
            # The table appends a band/trait label to certain augment names.
            options = [k for k in names if key.startswith(k) and len(k)>=5 and not key[len(k):].startswith("+")]
            if options:
                key = max(options,key=len)
        rounds = [s for s in ROUNDS if s in cells[2].get_text(" ",strip=True)]
        stage_rows[key].append({"tier":tier,"rounds":rounds,"effect":clean(cells[3].get_text(" ",strip=True))})
    if len(stage_rows)<260:
        raise RuntimeError(f"Only {len(stage_rows)} distinct stage entries parsed; refusing partial dataset")
    rank_maps = {t:rank_data(u,t) for t,u in RANK_URLS.items()}
    print("Source totals: Riot",len(raw),"stage names",len(stage_rows),"rank names",{t:len(m) for t,m in rank_maps.items()})
    if sum(len(m) for m in rank_maps.values())<230:
        raise RuntimeError("Rank extraction coverage is too low; refusing to publish stale or invented ranks")

    out=[]
    for v in raw:
        name=clean(v["name"])
        desc=clean(v["description"])
        key=norm(name)
        candidates=stage_rows.get(key,[])
        if not candidates:
            for a in aliases(name)-{key}:
                if a in stage_rows:
                    candidates=stage_rows[a]
                    break
        rank_tiers=[t for t,m in rank_maps.items() if any(a in m for a in aliases(name))]
        granted=bool(re.match(r"Pyramid Scheme,\s*Level\s*[2-8]$",name,re.I))
        disabled=any(key==norm(n) for n in DISABLED)
        # Exclude export-only rows unless they have an independent roster match,
        # are new-set data, or have a documented special status.
        if not candidates and not rank_tiers and not granted and not disabled and "19" not in str(v.get("id","")):
            continue
        selected=candidates
        if candidates:
            scores=[SequenceMatcher(None,norm(desc),norm(c["effect"])).ratio() for c in candidates]
            best=max(scores)
            if best>=0.84:
                # Match distinct stage variants by their official effect; if
                # text cannot disambiguate, retain the combined verified rounds.
                selected=[c for c,s in zip(candidates,scores) if s>=max(0.84,best-0.045)]
            candidate_tiers={c["tier"] for c in selected}
            if len(candidate_tiers)>1 and len(rank_tiers)==1 and rank_tiers[0] in candidate_tiers:
                selected=[c for c in selected if c["tier"]==rank_tiers[0]]
            ct={c["tier"] for c in selected}
            tier=next(iter(ct)) if len(ct)==1 else "Unknown"
        else:
            tier=rank_tiers[0] if len(rank_tiers)==1 else "Unknown"
        rounds=[s for s in ROUNDS if any(s in c["rounds"] for c in selected)]
        image=v.get("image") or {}
        icon=(RIOT_BASE+"/img/"+image.get("group","tft-augment")+"/"+urllib.parse.quote(image["full"])) if image.get("full") else ""
        tags=classify(name,desc)
        status="Disabled" if disabled else "Granted" if granted else "Available" if rounds else "Unknown"
        row={"id":str(v.get("id",key)), "name":name, "description":desc,
             "tier":tier, "rank":get_rank(name,tier,rank_maps),
             "appears":",".join(rounds), "guide":original_guide(name,desc,tier,tags),
             "tags":tags,"guideSource":"Editorial (Set 19)","availability":status,"iconUrl":icon}
        if name=="Lifeguard on Duty":
            row.update(patch="19.1c",patchNote="Passive AD per second: 12% to 9%.")
        if name in ("Heartsteel Prismatic Tour","Heartsteel Prismatic Tour+"):
            row.update(patch="19.1c",patchNote="Standard quest thresholds: damage mitigated 130,000; physical damage 125,000; magic damage 75,000.")
        out.append(row)
    # Collapse duplicate exported IDs with identical visible text, but retain
    # different descriptions or tiers, especially stage-specific variants.
    unique={}
    for row in out:
        k=(row["name"],row["tier"],row["description"])
        if k in unique:
            a=unique[k]
            a["appears"]=",".join(s for s in ROUNDS if s in (a["appears"]+","+row["appears"]))
            if a["availability"]=="Unknown" and row["availability"]=="Available": a["availability"]="Available"
        else:
            unique[k]=row
    out=list(unique.values())
    counts=Counter(r["tier"] for r in out)
    ranked=sum(r["rank"]!="Unranked" for r in out)
    offered=sum(bool(r["appears"]) for r in out)
    available=sum(r["availability"]=="Available" for r in out)
    unknown=sum(r["availability"]=="Unknown" for r in out)
    print("Output:",len(out),"tier counts",dict(counts),"ranked",ranked,"with stages",offered,"available",available,"unconfirmed",unknown)
    assert 300<=len(out)<=450, "Unexpected number of Set 19 records"
    assert all(counts[t]>65 for t in TIERS), "Missing rarity"
    assert ranked>=230 and offered>=270 and counts["Unknown"]<=30, "Insufficient rank/stage coverage"
    assert any(r["name"]=="Axe Crescendo" for r in out)
    assert any(r["name"]=="Heartsteel Prismatic Tour" for r in out)
    assert len({r["id"] for r in out})==len(out), "Duplicate internal IDs"
    out.sort(key=lambda r:(r["name"].casefold(),r["tier"],r["appears"]))
    (ROOT/"set19-data.json").write_text(json.dumps({"set":19,"patch":"19.1c","snapshot":date.today().isoformat(),"sourceVersion":source.get("version"),"augments":out},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    page=(ROOT/"index.html").read_text(encoding="utf-8")
    if "const DATA=[" not in page:
        raise RuntimeError("Unexpected original page structure")
    page=re.sub(r"const DATA=\[.*?\];\s*(?=let sortKey)",lambda _: "const DATA="+json.dumps(out,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")+";\n",page,count=1,flags=re.S)
    page=page.replace("TFT Set 18 Augment Reference","TFT Set 19 Augment Reference")
    page=re.sub(r'<div class="eyebrow">.*?</div>','<div class="eyebrow">Set 19 · Prismatic Tour / Patch 19.1c</div>',page,count=1)
    page=re.sub(r'<div class="snapshot">.*?</div>',f'<div class="snapshot">Updated: {date.today().strftime("%d %b %Y")}</div>',page,count=1)
    page=re.sub(r'(<section class="hero">.*?<p>).*?(</p>)',r'\1Search the Set 19 augment roster by effect, rarity, editorial meta rating, offered round, and practical use. Combine filters, e.g. <b>Gold economy augments at 3-2</b>.\2',page,count=1,flags=re.S)
    note=f'<div class="update-note"><b>Patch 19.1c (8 Dec 2026):</b> {len(out)} distinct exported variants; {offered} with round data and {ranked} with a verified tier-list rating. {unknown} entries have unconfirmed availability. Game text and icons use Riot Data Dragon; launch-export text may lag mid-patch changes, which are annotated where verified. <a href="{PATCH}" target="_blank" rel="noopener">Riot patch notes</a></div>'
    page=re.sub(r'<div class="update-note">.*?</div>',lambda _: note,page,count=1,flags=re.S)
    page=page.replace('<option>Prismatic</option></select>','<option>Prismatic</option><option>Unknown</option></select>',1)
    page=page.replace('<option>Traits</option><option>AD</option>','<option>Traits</option><option>Hero</option><option>AD</option>')
    page=page.replace('<option>Disabled</option></select>','<option>Disabled</option><option>Unknown</option><option>Granted</option></select>',1)
    page=page.replace('<option>Available</option><option>All</option>', '<option value="Available">Available / unconfirmed</option><option>All</option>',1)
    page=page.replace("Guide <span class=", "Guide (editorial) <span class=",1)
    page=page.replace("Appears is the normal augment round availability listed by BunnyMuffins.","Appears is the normal offered round from the Set 19 reference. Not listed means the offer round is unconfirmed or the effect is not normally offered. A rating is a tier-list opinion, not match statistics.")
    footer=f'<footer class="footer">Sources: <a href="{RIOT}" target="_blank" rel="noopener">Riot Data Dragon (game text and original augment art)</a>; <a href="{STAGES}" target="_blank" rel="noopener">TFT-Boost Set 19 round and rarity reference</a>; <a href="{RANK_URLS["Silver"]}" target="_blank" rel="noopener">TFTGuide Silver</a>, <a href="{RANK_URLS["Gold"]}" target="_blank" rel="noopener">Gold</a> and <a href="{RANK_URLS["Prismatic"]}" target="_blank" rel="noopener">Prismatic (editorial ratings, 19.1c)</a>; <a href="{DISABLED_SOURCE}" target="_blank" rel="noopener">TFTraits disabled status</a>; <a href="{PATCH}" target="_blank" rel="noopener">official patch notes</a>. Practical notes are original editorial guidance, not match-derived recommendations. Missing ratings remain unranked. Riot Games does not endorse this fan reference.</footer>'
    page=re.sub(r'<footer class="footer">.*?</footer>',lambda _:footer,page,count=1,flags=re.S)
    page=page.replace("object-fit:cover}.augment-fallback", "object-fit:contain}.augment-fallback")
    page=page.replace("if(state.availability==='Available' && r.availability==='Disabled')return false;", "if(state.availability==='Available' && ['Disabled','Granted'].includes(r.availability))return false;")
    page=page.replace("if(state.availability==='Disabled' && r.availability!=='Disabled')return false;", "if(!['All','Available'].includes(state.availability) && r.availability!==state.availability)return false;")
    page=page.replace("const AUGMENT_BY_NAME=new Map(DATA.map(r=>[r.name,r]));","const AUGMENT_BY_NAME=new Map(DATA.map(r=>[r.id,r]));")
    start=page.index("function augmentIconCandidates(r)")
    end=page.index("function augmentIconUrl(r)",start)
    page=page[:start]+'''function augmentIconCandidates(r){
  const tierNumber=r.tier==="Silver"?1:r.tier==="Gold"?2:3;
  return [r.iconUrl,ICON_BASE+"Missing-T"+tierNumber+".png"].filter(Boolean);
}
'''+page[end:]
    page=page.replace('data-augment-name="\${esc(r.name)}"','data-augment-name="\${esc(r.id)}"')
    page=page.replace('r.availability===\'Disabled\'?\'<span class="disabled-pill">Disabled</span>\':\'\'','r.availability!==\'Available\'?\'<span class="disabled-pill">\'+esc(r.availability)+\'</span>\':\'\'')
    start=page.index("function updateGuideSourceStatus()")
    end=page.index("function render()",start)
    page=page[:start]+'''function updateGuideSourceStatus(){
 const el=$('#guideSourceStatus'); if(!el)return;
 el.classList.add('warn');
 el.innerHTML='<b>Guide source:</b> Original Set 19 editorial guidance; <a href="https://bunnymuffins.lol/augments/" target="_blank" rel="noopener">BunnyMuffins</a> still labels its guide Set 18, so its earlier advice and rankings have not been presented as current.';
}
'''+page[end:]
    assert "Set 18 / Patch 18" not in page
    assert "data-augment-name=\"\${esc(r.id)}\"" in page
    assert "const DATA=[" in page
    (ROOT/"index.html").write_text(page,encoding="utf-8")
    print("Generated static index.html and set19-data.json successfully.")

if __name__=="__main__":
    import urllib.parse
    main()
