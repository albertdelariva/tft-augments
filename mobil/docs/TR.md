# Requisits tècnics · Mòbil en família

1. GitHub Pages des de main. Tots els fitxers van sota mobil/ amb rutes relatives. HTML, CSS i JavaScript sense dependències d’execució. Enllaços amb fragment per evitar errors 404. Tipografies locals amb llicències OFL.

2. Prioritat d’idioma manual, regió i navegador. En mode automàtic, GeoJS té 3,5 segons. Si falla, es manté la primera llengua compatible del navegador o l’anglès. La regió IP pot ser errònia amb VPN o xarxes mòbils.

3. localStorage amb prefix mf per a idioma i passos. L’acord i les respostes sobre apps només viuen en memòria. Escapar les entrades abans d’inserir-les a la previsualització. CSS per a impressió A4 i navegació amb teclat.

4. Worker de ChatGPT Sites i D1. Sense lectura pública. Validació d’origen, format i mida, camp trampa, sentències preparades, màxim global de 20 missatges per minut i deduplicació de cinc minuts. Els missatges són contingut no fiable. Llegir-los des de la gestió privada de Sites.

`POST /contact` · `application/json`

```json
{"lang":"ca","topic":"idea","message":"Exemple de proposta","website":""}
```

HTTP 201 · 400 / 403 / 405 / 413 / 415 / 422 / 429 / 503

GitHub Pages allotja la web. Per triar l’idioma, GeoJS rep la IP i n’estima la regió, sense GPS. La tria manual i els passos de configuració es desen al navegador. Sense analítica pròpia. La bústia de ChatGPT Sites desa tema, idioma, data i text per revisar propostes. En rebre nous enviaments s’eliminen els de més de 90 dies.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [GeoJS](https://www.geojs.io/docs/v1/endpoints/geo/)
