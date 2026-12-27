# Exigences techniques · Écrans en famille

1. GitHub Pages depuis main sous mobil/ avec chemins relatifs. HTML, CSS et JavaScript sans dépendances. Fragments pour éviter les 404. Polices locales OFL.

2. Choix manuel, région puis navigateur. GeoJS dispose de 3,5 secondes. Repli sur la première langue compatible ou l’anglais. VPN et réseaux mobiles peuvent fausser la région.

3. localStorage avec préfixe mf pour langue et étapes. Accord et réponses en mémoire uniquement. Échapper les entrées avant affichage. CSS A4 et accès clavier.

4. Worker ChatGPT Sites et D1 sans lecture publique. Vérifier origine, type, taille, champ piège et requêtes préparées. Limite globale de 20 envois par minute et dédoublonnage sur cinq minutes. Lire les contenus non fiables dans la gestion privée de Sites.

`POST /contact` · `application/json`

```json
{"lang":"ca","topic":"idea","message":"Exemple de proposta","website":""}
```

HTTP 201 · 400 / 403 / 405 / 413 / 415 / 422 / 429 / 503

GitHub Pages héberge le site. GeoJS reçoit l’IP pour estimer la région et choisir la langue sans GPS. Le choix manuel et les étapes restent dans le navigateur. Sans suivi d’audience propre. La boîte ChatGPT Sites conserve sujet, langue, date et texte pour examiner les idées. Un nouvel envoi efface les entrées de plus de 90 jours.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [GeoJS](https://www.geojs.io/docs/v1/endpoints/geo/)
