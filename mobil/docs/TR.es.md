# Requisitos técnicos · Móvil en familia

1. GitHub Pages desde main bajo mobil/ con rutas relativas. HTML, CSS y JavaScript sin dependencias. Fragmentos para evitar errores 404 y fuentes locales OFL.

2. Prioridad manual, región y navegador. GeoJS dispone de 3,5 segundos. Si falla, primer idioma compatible del navegador o inglés. La IP puede fallar con VPN o redes móviles.

3. localStorage con prefijo mf para idioma y pasos. Acuerdo y respuestas solo en memoria. Escapar entradas antes de mostrarlas. CSS para A4 y acceso por teclado.

4. Worker de ChatGPT Sites y D1 sin lectura pública. Validar origen, tipo y tamaño. Campo trampa, consultas preparadas, 20 mensajes por minuto en total y deduplicación de cinco minutos. Leer mensajes no fiables desde la gestión privada de Sites.

`POST /contact` · `application/json`

```json
{"lang":"ca","topic":"idea","message":"Exemple de proposta","website":""}
```

HTTP 201 · 400 / 403 / 405 / 413 / 415 / 422 / 429 / 503

GitHub Pages aloja la web. Para elegir idioma, GeoJS recibe la IP y estima la región sin GPS. La selección manual y los pasos se guardan en el navegador. Sin analítica propia. El buzón de ChatGPT Sites guarda tema, idioma, fecha y texto para revisar propuestas. Al recibir envíos se eliminan los de más de 90 días.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [GeoJS](https://www.geojs.io/docs/v1/endpoints/geo/)
