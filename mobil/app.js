const $=s=>document.querySelector(s)
const languages={ca:'Català',es:'Español',en:'English',fr:'Français',de:'Deutsch'}
const get=k=>{try{return localStorage.getItem('mf:'+k)}catch{return null}}
function put(k,v){try{v==null?localStorage.removeItem('mf:'+k):localStorage.setItem('mf:'+k,v)}catch{}}
function regional({country_code:c,region:r='',city=''}) {
 if(c==='AD'||(c==='ES'&&/catal(onia|unya|uña|ogne|onia autonomous community)|barcelona|lleida|tarragona|girona|gerona|lerida|^ct\b/i.test(r.trim()+' '+city)))return 'ca'
 if('ES MX AR BO CL CO CR CU DO EC GQ GT HN NI PA PE PR PY SV UY VE'.split(' ').includes(c))return 'es'
 if(['FR','MC','SN','CI','BF','ML','NE','BJ','TG','GA','CD','CG','GN','HT','MG'].includes(c)||/qu[eé]bec|wallonia|gen[eè]ve|vaud|neuch[aâ]tel/i.test(r))return 'fr'
 if(['DE','AT','LI','CH'].includes(c))return 'de'
 if(['GB','US','IE','NZ','AU','ZA','CA','IN'].includes(c))return 'en'
 return fallback()
}
function fallback(){return (navigator.languages||[navigator.language]).map(x=>x.slice(0,2)).find(x=>Object.hasOwn(languages,x))||'en'}
let lang=Object.hasOwn(languages,get('lang'))?get('lang'):fallback(),t,route,section;
const answers=Array(6).fill(false),family={},selected=Array.from({length:14},(_,i)=>i<11),contact={topic:'idea',message:'',state:''}
const esc=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const loop=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const link=(path,label=t[path],cls='')=>'<a href="#'+path+'" class="'+cls+'" '+(section===path?'aria-current="page"':'')+'>'+label+'</a>'
const flag=l=>'<span aria-hidden="true" class="flag '+l+'"></span>'
const brand=()=>link('home','<img width="44" height="46" src="logo.svg" alt="">'+t.brand,'brand')
const nav=()=>['ages','contract','setup','research','about'].map(k=>link(k)).join('')
const topbar=()=>`<a class="skip" href="#main">${t.skip}</a><header><div class="wrap bar">${brand()}<nav>${nav()}</nav>
<details id="langs"><summary aria-label="${t.lang}">${flag(lang)}<span>${languages[lang]}</span><i></i></summary><div class="popover">${Object.keys(languages).map(l=>'<button data-lang="'+l+'" lang="'+l+'" aria-pressed="'+(lang===l)+'">'+flag(l)+languages[l]+'</button>').join('')}<button data-lang="auto">${t.auto}</button></div></details>
<details id="menu"><summary aria-label="${t.menu}"><svg width="25" height="22" viewBox="0 0 25 22" stroke="currentColor" stroke-width="2.5"><path d="M1 4h23M1 11h23M1 18h23"/></svg></summary><div class="popover">${nav()}${link('help')}${link('contact')}</div></details></div></header>`
const footer=()=>`<footer><div class="wrap"><div class="foot">${brand()}${link('help')}${link('about')}${link('contact')}${link('about/privacy',t.privacy)}${link('docs')}</div></div></footer>`
const drawings=[
'<g transform="rotate(-8 38 40)"><path fill="#fff9e6" d="M6 18q15-6 30 2 16-8 30-1v40q-14-4-30 3-16-7-30-2z"/><path d="M36 20v41M14 31l14-1m-14 8 14-1m-14 8h10m17-1 8-10 5 3 8-10m-6 0h6v6"/></g><path d="m7 9 3 3M21 3v6m46-1-4 4"/>',
'<g transform="rotate(7 34 34)"><rect x="10" y="10" width="42" height="54" rx="4" fill="#fffdf5"/><rect x="21" y="5" width="20" height="10" rx="4" fill="#f4b63d"/><path d="m17 27 3 3 5-6m-8 15 3 3 5-6m5-8h13m-13 12h9M17 53h12"/></g><path fill="#ffb626" d="m37 58 2-10 21-23q5-3 9 5L47 54z"/><path d="m40 48 7 6m10-25 7 6"/>',
'<g transform="rotate(-8 30 36)"><rect x="11" y="6" width="35" height="57" rx="7" fill="#fffaf0"/><path d="M24 12h9m-8 46h6m-12-34h19M19 34h15"/><circle cx="26" cy="24" r="3.5" fill="#ffb83d"/></g><path fill="#76bea3" d="M50 27q8 6 17 6 1 23-17 31-16-8-17-31 9 0 17-6Z"/><path d="m42 44 6 6 10-12M52 15l4-7m3 13 7-3"/>',
'<g transform="rotate(-6 35 35)"><path fill="#fffaf0" d="M10 8h34l9 10v44H10z"/><path d="M43 9v11h10M18 21h14M18 30h12M18 39h7M18 48h9"/></g><circle cx="44" cy="38" r="16" fill="#b6d9ff"/><path d="m56 50 11 12" stroke-width="8"/><path d="m36 41 6-7 4 5 6-8m7-15 4-6m0 12 7-1"/>']
const art=i=>'<svg class="art" aria-hidden="true" viewBox="0 0 75 70" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">'+drawings[i]+'</svg>'
function home(){return `<div class="hero"><div><h1>${t.headline.split('~')[0]}<br><span>${t.headline.split('~')[1]}</span></h1><p>${t.intro}</p><div class="actions">${link('ages',t.start,'btn')}${link('ages/4/yes',t.already,'line')}</div></div><img src="familia.webp" width="1536" height="1024" alt="" fetchpriority="high"></div>
<section class="resources"><h2>${t.explore}</h2><div class="tiles">${['ages','contract','setup','research'].map((k,i)=>link(k,art(i)+'<h3>'+t[k]+'</h3><p>'+t['desc'+k]+'</p>','tile t'+i)).join('')}</div></section>
<section class="introbox"><div><h2>${t.principle}</h2><p>${t.quote}</p>${link('review',t.review,'btn')}</div><div>${link('about',t.about,'line')} ${link('contact',t.contact,'line')}</div></section>
<div class="alert"><strong>${t.urgent}</strong> ${link('help',t.help,'line')}</div>`}
function head(k,sub='',title=t[k]){return `<div class="head"><div class="crumb">${link('home')} / ${t[k]}</div><h1>${title}</h1>${sub?'<p>'+sub+'</p>':''}</div>`}
const box=(title,txt,cls='')=>'<section class="box '+cls+'"><h2>'+title+'</h2><p>'+txt+'</p></section>'
const tab=(url,label,active)=>link(url,label,active?'on':'')
const actionLinks=()=>'<div class="actions">'+link('contract',t.contract,'btn')+link('setup',t.setup,'line')+'</div>'
function ages(){
 let j=/^[0-5]$/.test(route[1])?Number(route[1]):3,y=route[2]==='yes',h=[0,1,2,2,3,4][j]
 return head('ages',t.choose)+`<div class="tabs years">${bands.map((b,i)=>tab('ages/'+i+(y?'/yes':''),b+' '+t.years,j===i)).join('')}</div>
 <article class="guide"><h2>${t['age'+j]}</h2><div class="tabs">${tab('ages/'+j,t.before,!y)}${tab('ages/'+j+'/yes',t.already,y)}</div>
 ${box(t.today,t[(y?'has':'pre')+j],'t0')}${box(t.screens,t['screen'+j])}
 ${box(t.say,'«'+t['talk'+j]+'»','t1 say')}${box(t.next,t['test'+j]+' '+link('review',t.review,'line'))}
 ${box(t.guide,t['r'+h]+' '+link('research',t.source,'line'),'t2')}${actionLinks()}</article>`
}
const fieldNames=['child','parents','date','allowed','hours']
function contract(){return head('contract',t.contractintro)+`<div class="columns"><div class="controls"><div class="fields">${fieldNames.map(k=>'<label>'+t[k]+'<input type="'+(k==='date'?'date':'text')+'" data-field="'+k+'" maxlength="100" placeholder="'+(k==='hours'?t.example:'')+'" value="'+esc(family[k])+'"></label>').join('')}</div>
<h2>${t.rules}</h2>${loop(14,i=>'<label class="check"><input data-rule="'+i+'" type="checkbox" '+(selected[i]?'checked':'')+'>'+t['c'+i]+'</label>')}
<label>${t.custom}<textarea data-field="custom" rows="3" maxlength="800">${esc(family.custom)}</textarea></label><button class="line" id="reset">${t.reset}</button></div>
<div id="paper"><div id="preview"></div><button class="btn" id="print">${t.print}</button></div></div>`}
function preview(){
 const count=selected.filter(Boolean).length
 $('#preview').innerHTML='<h2>'+t.agree+'</h2>'+fieldNames.map(k=>'<p><b>'+t[k]+'</b> '+(family[k]?esc(k==='date'?new Date(family[k]+'T12:00:00').toLocaleDateString(lang):family[k]):'________________')+'</p>').join('')+'<ol>'+loop(14,i=>selected[i]?'<li>'+t['c'+i]+'</li>':'')+'</ol><p class="preserve">'+esc(family.custom||'')+'</p><div class="sign">'+t.sign+'<div>'+t.child+'</div><div>'+t.parents+'</div></div>'
 $('#print').disabled=!count&&!family.custom?.trim()
 $('#print').textContent=$('#print').disabled?t.empty:t.print
}
function source(id){return '<a class="line" rel="noreferrer" target="_blank" href="'+sources[id][1].replace('?hl=es','?hl='+(lang==='ca'?'es':lang)).replace('/es-es/','/'+({ca:'es-es',es:'es-es',fr:'fr-fr',en:'en-us',de:'de-de'})[lang]+'/')+'">'+sources[id][0]+'</a>'}
function setup(){
 const p=route[1]==='ios'?'i':'a',ids=p==='a'?['g0','g1','g2','g3','g4','g5','g6']:['i0','i1','i2','i3','i4','i5','i6']
 return head('setup',t.setupintro)+`<div class="tabs">${tab('setup/android','Android · Family Link',p==='a')}${tab('setup/ios','iPhone · iOS',p==='i')}</div>
 <div class="guide"><div class="meter">${t.done} <b id="count"></b><progress max="8"></progress></div>${loop(8,i=>{let [title,body]=t[i===7?'verify':p+i].split('~');return '<section class="step '+(i===7?'t2':'')+'"><label class="check"><input type="checkbox" data-step="'+p+i+'" '+(get(p+i)==='1'?'checked':'')+'><strong>'+(i+1)+'. '+title+'</strong></label><p>'+body+'</p>'+(i<7?'<small>'+t.manual+' · '+source(ids[i])+(p==='a'&&i===6?' · '+source('g7'):'')+'</small>':'')+'</section>'})}${actionLinks()}</div>`
}
function progress(){let n=document.querySelectorAll('[data-step]:checked').length;$('#count').textContent=n+' / 8';$('progress').value=n}
function research(){return head('research',t.researchintro)+'<article class="guide"><h2>'+t.guide+'</h2>'+loop(8,i=>(i===5?'<h2>'+t.study+'</h2>':'')+box(i<5?['0–3','4–6','7–12','13–16','17–18'][i]+' '+t.years:t[['sleep','trial','social'][i-5]],t['r'+i]+'<br>'+refs[i].map(source).join(' · ')))+'</article>'}
function help(){return head('help',t.urgent)+'<article class="guide">'+loop(4,i=>{let [title,body]=t['help'+i].split('~');return box(title,body+'<br>'+helprefs[i].map(source).join(' · '),i===0?'t1':'')})+'</article>'}
function about(){return head('about','',t.abouttitle)+'<article class="guide"><p>'+t.about0+'</p><p>'+t.about1+'</p>'+box(t.principle,t.about2,'t0')+'<p>'+t.invite+'</p>'+link('contact',t.contact,'btn')+'<div id="privacy">'+box(t.privacy,t.policy+' '+source('geo')+' · '+source('git'))+'</div>'+link('docs',t.docs,'line')+'</article>'}
function inbox(){return head('contact',t.invite)+`<form class="guide" id="form"><label>${t.topic}<select name="topic">${t.topics.split('~').map((v,i)=>{let k=['idea','article','error','altres'][i];return '<option value="'+k+'" '+(contact.topic===k?'selected':'')+'>'+v+'</option>'}).join('')}</select></label><label>${t.message}<textarea rows="7" minlength="10" maxlength="1800" name="message" required>${esc(contact.message)}</textarea></label>
<input type="text" name="website" tabindex="-1" hidden autocomplete="off">
<p>${t.notice} ${link('help',t.help,'line')} · ${link('about/privacy',t.privacy,'line')}</p><button class="btn" ${contact.state==='busy'?'disabled':''}>${t.send}</button><p role="status">${t[contact.state]||''}</p></form>`}
async function submit(e){
 e.preventDefault();const form=e.target,body=Object.fromEntries(new FormData(form));if(contact.state==='busy')return
 contact.state='busy';form.querySelector('button').disabled=true;form.querySelector('[role=status]').textContent='…';form.querySelector('textarea').readOnly=true
 try{
 const res=await fetch('https://mobil-familia-bustia.holistic-0976.chatgpt.site/contact',{method:'POST',credentials:'omit',headers:{'Content-Type':'application/json'},body:JSON.stringify({...body,lang}),signal:AbortSignal.timeout(14000)})
 contact.state=res.status===201?'sent':res.status===429?'duplicate':'fail'
 if(contact.state==='sent'&&contact.message===body.message)contact.message=''
 }catch{contact.state='fail'}
 if(section==='contact'){let f=$('#form');f.querySelector('button').disabled=false;f.querySelector('textarea').readOnly=false;f.querySelector('textarea').value=contact.message;f.querySelector('[role=status]').textContent=t[contact.state]}
}
function docs(){return head('docs')+'<article class="guide">'+['Guia','FR','TR','Plan'].map((k,i)=>'<p><a class="line" href="docs/'+k+(lang==='ca'?'':'.'+lang)+'.md">'+t[['content','fr','tr','plan'][i]]+'</a></p>').join('')+'</article>'}
function render(scroll=false){
 route=location.hash.slice(1).split('/');section=route[0]||'home';t=content[lang]
 const pages={home,ages,review,contract,setup,research,help,contact:inbox,about,docs}
 if(!Object.hasOwn(pages,section))section='home'
 document.documentElement.lang=lang;document.title=section==='home'?t.brand:t[section]+' · '+t.brand
 $('#app').innerHTML=topbar()+'<main id="main" tabindex="-1" class="wrap '+section+'">'+pages[section]()+'</main>'+footer()
 if(section==='contract')preview()
 if(section==='review')advice()
 if(section==='setup')progress()
 if(section==='contact')$('#form').onsubmit=submit
 if(scroll){$('#main').focus({preventScroll:true});scrollTo(0,0)}
 if(section==='about'&&route[1]==='privacy')$('#privacy').scrollIntoView()
}
document.addEventListener('click',e=>{
 const el=e.target.closest('a,button')
 document.querySelectorAll('details[open]').forEach(d=>{if(!d.contains(e.target)||el)d.open=false})
 if(!el)return
 if(el.dataset.lang){let l=el.dataset.lang;if(l==='auto'){put('lang',null);location.reload();return}put('lang',l);lang=l;render();$('#langs summary').focus({preventScroll:true})}
 if(el.id==='reset'){selected.forEach((_,i)=>selected[i]=i<11);render()}
 if(el.id==='again'){answers.fill(false);render(true)}
 if(el.id==='print')window.print()
 if(el.hash==='#main'){e.preventDefault();$('#main').focus()}
 if(el.hash&&el.hash===location.hash&&!el.target){e.preventDefault();render(true)}
})
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details[open]').forEach(d=>{d.open=false;d.querySelector('summary').focus()})})
document.addEventListener('input',({target:x})=>{
 if(x.dataset.question!=null){answers[Number(x.dataset.question)]=x.checked;advice()}
 if(x.dataset.field){family[x.dataset.field]=x.value;preview()}
 if(x.dataset.rule!=null){selected[+x.dataset.rule]=x.checked;preview()}
 if(x.dataset.step){put(x.dataset.step,x.checked?'1':null);progress()}
 if(x.name==='message'||x.name==='topic'){contact[x.name]=x.value;if(contact.state!=='busy'){contact.state='';$('#form [role=status]').textContent=''}}
})
window.addEventListener('hashchange',()=>render(true))
render()
if(!get('lang'))fetch('https://get.geojs.io/v1/ip/geo.json',{credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(3500)}).then(r=>r.json()).then(data=>{let l=regional(data);if(!get('lang')&&l!==lang&&!document.activeElement?.matches('input,textarea,select,summary')){lang=l;render()}}).catch(()=>{})
function review(){return head('review',t.reviewintro)+'<article class="guide">'+loop(6,i=>'<label class="check"><input type="checkbox" data-question="'+i+'" '+(answers[i]?'checked':'')+'>'+t['q'+i].split('~')[0]+'</label>')+'<section aria-live="polite" class="box t0" id="advice"></section>'+actionLinks()+'<p><button id="again" class="line">'+t.another+'</button></p></article>'}
function advice(){const i=answers.indexOf(false);$('#advice').innerHTML='<h2>'+t.done+' · '+answers.filter(Boolean).length+' / 6</h2><p>'+(i<0?t.qend:t['q'+i].split('~')[1])+'</p>'}
