# Technische Anforderungen · Handy & Familie

1. GitHub Pages ab main unter mobil/ mit relativen Pfaden. HTML, CSS und JavaScript ohne Laufzeitbibliotheken. Fragmentnavigation verhindert 404. Lokale OFL-Schriften.

2. Manuelle Wahl vor Region vor Browser. GeoJS hat 3,5 Sekunden. Rückfall auf erste unterstützte Browsersprache oder Englisch. VPN und Mobilfunk können die Region verfälschen.

3. localStorage mit Präfix mf für Sprache und Schritte. Vertrag und App-Antworten nur im Arbeitsspeicher. Eingaben vor Vorschau maskieren. A4-Druck und Tastaturbedienung.

4. ChatGPT Sites Worker und D1 ohne öffentlichen Lesezugriff. Herkunft, Typ und Größe prüfen. Fangfeld und vorbereitete Abfragen. Insgesamt 20 Nachrichten pro Minute, fünf Minuten Duplikatsperre. Ungeprüfte Inhalte privat über Sites lesen.

`POST /contact` · `application/json`

```json
{"lang":"ca","topic":"idea","message":"Exemple de proposta","website":""}
```

HTTP 201 · 400 / 403 / 405 / 413 / 415 / 422 / 429 / 503

Hosting bei GitHub Pages. GeoJS erhält die IP zur regionalen Sprachwahl ohne GPS. Manuelle Auswahl und Einrichtungsschritte bleiben im Browser. Keine eigene Analyse. Das Postfach bei ChatGPT Sites speichert Thema, Sprache, Datum und Text für die Auswertung. Neue Eingänge löschen Einträge über 90 Tage.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [GeoJS](https://www.geojs.io/docs/v1/endpoints/geo/)
