# flottrechner.de

Kostenlose Online-Rechner für den Alltag in Deutschland – live auf **[flottrechner.de](https://flottrechner.de/)**.

| Rechner | Link |
|---|---|
| Spritkostenrechner | https://flottrechner.de/spritkostenrechner/ |
| Mehrwertsteuerrechner | https://flottrechner.de/mehrwertsteuerrechner/ |
| Prozentrechner | https://flottrechner.de/prozentrechner/ |
| Arbeitszeitrechner | https://flottrechner.de/arbeitszeitrechner/ |
| Stundenlohnrechner | https://flottrechner.de/stundenlohnrechner/ |
| Altersrechner | https://flottrechner.de/altersrechner/ |
| Abfindungsrechner | https://flottrechner.de/abfindungsrechner/ |
| Pace-Rechner | https://flottrechner.de/pace-rechner/ |

## Aufbau

Statische Website ohne Framework und ohne Tracking: reines HTML, CSS und JavaScript. Alle Berechnungen laufen im Browser.

- `build.py` erzeugt die Rechnerseiten aus einer Vorlage, dazu `sitemap.xml` und `robots.txt`
- `seo.py` ergänzt Titel, Meta-Beschreibungen, Open Graph, strukturierte Daten (JSON-LD) und Brotkrumen
- `quality.py` ergänzt Quellen, Prüfdatum und die Seite „Über uns“
- `embed.py` fügt den Einbettungscode („Auf deiner Website einbinden“) hinzu

```bash
python3 build.py && python3 seo.py && python3 embed.py && python3 quality.py
```

Gehostet auf Cloudflare Pages.

## Einbinden

Jeder Rechner kann kostenlos auf anderen Websites eingebunden werden – den Code gibt es unter jedem Rechner auf flottrechner.de.

© 2026 Gagan Chaudhary · [Impressum](https://flottrechner.de/impressum/)
