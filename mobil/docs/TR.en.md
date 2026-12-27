# Technical requirements · Family phones

1. GitHub Pages from main under mobil/ with relative paths. HTML, CSS and JavaScript without runtime libraries. Hash navigation avoids 404s. Local OFL fonts.

2. Manual choice, region, then browser. GeoJS has 3.5 seconds. Fall back to the first supported browser language or English. VPNs and mobile networks may distort IP estimates.

3. localStorage with mf prefix for language and steps. Agreement and app answers in memory only. Escape input before preview. A4 print CSS and keyboard access.

4. ChatGPT Sites Worker with D1, no public reads. Validate origin, type and size, use a honeypot and prepared queries. Global limit of 20 messages per minute and five-minute deduplication. Treat messages as untrusted and read from private Sites management.

`POST /contact` · `application/json`

```json
{"lang":"ca","topic":"idea","message":"Exemple de proposta","website":""}
```

HTTP 201 · 400 / 403 / 405 / 413 / 415 / 422 / 429 / 503

Hosted on GitHub Pages. GeoJS receives your IP to estimate your region for language selection, without GPS. Your manual choice and setup steps stay in your browser. No site analytics. The ChatGPT Sites inbox stores topic, language, date and text to review suggestions. New submissions clear entries older than 90 days.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [GeoJS](https://www.geojs.io/docs/v1/endpoints/geo/)
