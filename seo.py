# SEO-Nachbearbeitung aller Seiten: Titel, Beschreibung, Icons, Open Graph, strukturierte Daten, Brotkrumen.
import json, re, html

SITE = "https://flottrechner.de"
BRAND = "flottrechner"

PAGES = {
    "": ("Online-Rechner für den Alltag – kostenlos | flottrechner",
         "Kostenlose Online-Rechner für den Alltag: Spritkosten, Pace, Mehrwertsteuer, Prozent, Arbeitszeit, Stundenlohn, Alter und Abfindung. Sofort ein Ergebnis, ohne Anmeldung.",
         None, None),
    "spritkostenrechner": ("Spritkostenrechner – Fahrtkosten & Kosten pro Person",
         "Spritkosten für jede Fahrt sofort berechnen: Strecke, Verbrauch und Literpreis eingeben – mit Hin- und Rückfahrt und Aufteilung auf mehrere Personen.",
         "Spritkostenrechner", "UtilitiesApplication"),
    "pace-rechner": ("Pace-Rechner: Pace, Tempo & Zielzeit berechnen",
         "Pace-Rechner für Läufer: Pace in min/km aus Strecke und Zeit berechnen oder die Zielzeit für 5 km, 10 km, Halbmarathon und Marathon ermitteln.",
         "Pace-Rechner", "SportsApplication"),
    "mehrwertsteuerrechner": ("Mehrwertsteuerrechner (MwSt-Rechner): 19 % & 7 %",
         "MwSt berechnen: Netto in Brutto umrechnen oder die Mehrwertsteuer aus dem Bruttobetrag herausrechnen – mit 19 %, 7 % oder eigenem Steuersatz.",
         "Mehrwertsteuerrechner", "FinanceApplication"),
    "prozentrechner": ("Prozentrechner: Prozent berechnen mit Rechenweg",
         "Prozentrechner mit Rechenweg: Prozentwert, Prozentsatz, Grundwert und prozentuale Veränderung sofort berechnen – kostenlos und ohne Anmeldung.",
         "Prozentrechner", "UtilitiesApplication"),
    "arbeitszeitrechner": ("Arbeitszeitrechner: Arbeitsstunden mit Pause berechnen",
         "Arbeitszeit berechnen: Beginn, Ende und Pause eingeben – mit Dezimalstunden, Wochenstunden, Verdienst und den Pausenregeln nach Arbeitszeitgesetz.",
         "Arbeitszeitrechner", "BusinessApplication"),
    "stundenlohnrechner": ("Stundenlohnrechner: Gehalt in Stundenlohn umrechnen",
         "Stundenlohn berechnen: Monatsgehalt und Wochenstunden eingeben – oder vom Stundenlohn zum Monatsgehalt. Mit Vergleich zum Mindestlohn 2027 (14,60 €).",
         "Stundenlohnrechner", "FinanceApplication"),
    "altersrechner": ("Altersrechner: Alter auf den Tag genau berechnen",
         "Alter berechnen: Geburtsdatum eingeben und das genaue Alter in Jahren, Monaten, Tagen und Wochen sehen – plus Tage bis zum nächsten Geburtstag.",
         "Altersrechner", "UtilitiesApplication"),
    "abfindungsrechner": ("Abfindungsrechner: Abfindung nach Faustformel berechnen",
         "Abfindung berechnen: Monatsgehalt und Beschäftigungsjahre eingeben und die Abfindung nach der Faustformel (0,5 Gehälter pro Jahr) sehen.",
         "Abfindungsrechner", "FinanceApplication"),
}

def faqs(page):
    out = []
    for q, a in re.findall(r"<details><summary>(.*?)</summary>\s*<p>(.*?)</p></details>", page, re.S):
        out.append({"@type": "Question", "name": html.unescape(q.strip()),
                    "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a).strip())}})
    return out

def process(slug, title, desc, name, cat):
    path = f"{slug}/index.html" if slug else "index.html"
    page = open(path).read()
    url = f"{SITE}/{slug}/" if slug else f"{SITE}/"
    pre = "../" if slug else ""
    # alte SEO-Blöcke entfernen (idempotent)
    page = re.sub(r"\n<!-- seo -->.*?<!-- /seo -->", "", page, flags=re.S)
    page = re.sub(r'<nav class="crumbs".*?</nav>\n', "", page, flags=re.S)
    page = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title, quote=False)}</title>", page)
    page = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc)}">', page)
    graph = []
    if not slug:
        graph.append({"@type": "WebSite", "@id": SITE + "/#website", "name": BRAND, "alternateName": "flottrechner.de",
                      "url": SITE + "/", "inLanguage": "de-DE"})
    else:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Startseite", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url}]})
        graph.append({"@type": "WebApplication", "name": name, "url": url, "description": desc,
                      "applicationCategory": cat, "operatingSystem": "Alle (im Browser)", "inLanguage": "de-DE",
                      "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
                      "publisher": {"@id": SITE + "/#website"}})
        f = faqs(page)
        if f:
            graph.append({"@type": "FAQPage", "mainEntity": f})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    block = f"""
<!-- seo -->
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0b6e4f">
<link rel="icon" href="{pre}favicon.ico" sizes="48x48">
<link rel="icon" href="{pre}icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<!-- /seo -->"""
    page = page.replace('<link rel="stylesheet"', block.strip("\n") + '\n<link rel="stylesheet"', 1) if "<!-- seo -->" not in page else page
    if slug:
        crumbs = f'<nav class="crumbs" aria-label="Brotkrumen"><a href="../">Startseite</a> › <span>{name}</span></nav>\n'
        page = page.replace('<main><div class="wrap">\n', '<main><div class="wrap">\n  ' + crumbs, 1)
    open(path, "w").write(page)

def legal():
    for slug in ("impressum", "datenschutz"):
        p = f"{slug}/index.html"; page = open(p).read()
        if 'rel="icon"' not in page:
            page = page.replace('<link rel="stylesheet"', '<link rel="icon" href="../favicon.ico" sizes="48x48">\n<link rel="stylesheet"', 1)
        open(p, "w").write(page)

def notfound():
    page = open("impressum/index.html").read()
    body = re.search(r'<main><div class="wrap">.*?</div></main>', page, re.S).group(0)
    new = """<main><div class="wrap">
  <h1>Seite nicht gefunden</h1>
  <p class="lead">Diese Seite gibt es nicht (mehr). Vielleicht hilft einer unserer Rechner weiter:</p>
  <p><a href="/">Zur Startseite mit allen Rechnern</a></p>
</div></main>"""
    page = page.replace(body, new).replace("<title>Impressum – flottrechner.de</title>", "<title>Seite nicht gefunden – flottrechner</title>")
    page = page.replace('href="../', 'href="/')
    open("404.html", "w").write(page)

if __name__ == "__main__":
    for slug, v in PAGES.items():
        process(slug, *v)
    legal(); notfound()
    css = open("style.css").read()
    if ".crumbs" not in css:
        open("style.css", "a").write(".crumbs{font-size:.85rem;color:var(--muted);margin-bottom:10px}.crumbs a{color:var(--muted)}\n")
    print("ok")
