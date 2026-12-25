"""Idempotent post-processor: sources, review date, pace note, Über-uns page and footer link.
Run after build.py, seo.py and embed.py."""
import re, glob

STAND = "Zuletzt fachlich geprüft: 25. Dezember 2026"
G = "https://www.gesetze-im-internet.de"
SOURCES = {
    "spritkostenrechner": [
        ("ADAC: Spritverbrauch richtig messen und vergleichen", "https://www.adac.de/rund-ums-fahrzeug/auto-kaufen-verkaufen/autokosten/"),
        ("Markttransparenzstelle für Kraftstoffe (Bundeskartellamt)", "https://www.bundeskartellamt.de/DE/Aufgaben/MarkttransparenzstelleFuerKraftstoffe/mtsk_node.html"),
        ("§ 9 Abs. 1 Nr. 4 EStG – Entfernungspauschale", f"{G}/estg/__9.html"),
    ],
    "mehrwertsteuerrechner": [
        ("§ 12 UStG – Steuersätze", f"{G}/ustg_1980/__12.html"),
        ("Anlage 2 UStG – ermäßigt besteuerte Gegenstände", f"{G}/ustg_1980/anlage_2.html"),
        ("§ 19 UStG – Kleinunternehmer", f"{G}/ustg_1980/__19.html"),
        ("§ 33 UStDV – Rechnungen über Kleinbeträge", f"{G}/ustdv_1980/__33.html"),
    ],
    "prozentrechner": [
        ("Mathematische Grundlagen der Prozentrechnung (Formeln auf dieser Seite)", "#rechenweg"),
    ],
    "arbeitszeitrechner": [
        ("§ 3 ArbZG – Arbeitszeit der Arbeitnehmer", f"{G}/arbzg/__3.html"),
        ("§ 4 ArbZG – Ruhepausen", f"{G}/arbzg/__4.html"),
        ("§ 5 ArbZG – Ruhezeit", f"{G}/arbzg/__5.html"),
        ("§ 6 ArbZG – Nacht- und Schichtarbeit", f"{G}/arbzg/__6.html"),
        ("§ 9 ArbZG – Sonn- und Feiertagsruhe", f"{G}/arbzg/__9.html"),
    ],
    "stundenlohnrechner": [
        ("Mindestlohnkommission: Beschluss zur Anpassung 2026/2027", "https://www.mindestlohn-kommission.de/"),
        ("§ 8 SGB IV – Geringfügige Beschäftigung (Minijob)", f"{G}/sgb_4/__8.html"),
        ("§ 4 TzBfG – Verbot der Diskriminierung von Teilzeitbeschäftigten", f"{G}/tzbfg/__4.html"),
        ("Mindestlohngesetz (MiLoG)", f"{G}/milog/"),
    ],
    "altersrechner": [
        ("§ 187 BGB – Fristbeginn, Berechnung des Lebensalters", f"{G}/bgb/__187.html"),
        ("§ 188 BGB – Fristende", f"{G}/bgb/__188.html"),
        ("§ 2 BGB – Eintritt der Volljährigkeit", f"{G}/bgb/__2.html"),
    ],
    "abfindungsrechner": [
        ("§ 1a KSchG – Abfindungsanspruch bei betriebsbedingter Kündigung", f"{G}/kschg/__1a.html"),
        ("§ 34 EStG – außerordentliche Einkünfte (Fünftelregelung)", f"{G}/estg/__34.html"),
        ("§ 24 EStG – Entschädigungen", f"{G}/estg/__24.html"),
        ("§ 4 KSchG – Frist für die Kündigungsschutzklage", f"{G}/kschg/__4.html"),
        ("§ 158 und § 159 SGB III – Ruhen des Anspruchs und Sperrzeit", f"{G}/sgb_3/__158.html"),
    ],
    "pace-rechner": [
        ("World Athletics: offizielle Wettkampfdistanzen (Marathon 42,195 km)", "https://worldathletics.org/"),
        ("Riegel, P. S. (1981): Athletic Records and Human Endurance, American Scientist 69", "https://www.jstor.org/stable/27850427"),
    ],
    "rabattrechner": [
        ("§ 11 PAngV – Preisangabe bei Preisermäßigungen", f"{G}/pangv_2022/__11.html"),
    ],
    "minuten-in-dezimal": [
        ("Umrechnung: 1 Stunde = 60 Minuten = 100 Industrieminuten (Formeln auf dieser Seite)", "#rechenweg"),
    ],
    "pendlerpauschale-rechner": [
        ("§ 9 Abs. 1 Nr. 4 EStG – Entfernungspauschale", f"{G}/estg/__9.html"),
        ("§ 4 Abs. 5 Nr. 6c EStG – Tagespauschale (Homeoffice)", f"{G}/estg/__4.html"),
        ("§ 9a EStG – Arbeitnehmer-Pauschbetrag", f"{G}/estg/__9a.html"),
        ("Bundesregierung: Höhere Pendlerpauschale ab 2026", "https://www.bundesregierung.de/breg-de/service/newsletter-und-abos/newsletter-verbraucherschutz/steueraenderungsgesetz-bundesrat-2383684"),
    ],
    "ueberstundenrechner": [
        ("§ 612 BGB – Vergütung", f"{G}/bgb/__612.html"),
        ("§ 3 ArbZG – Arbeitszeit der Arbeitnehmer", f"{G}/arbzg/__3.html"),
        ("§ 3b EStG – Zuschläge für Sonntags-, Feiertags- oder Nachtarbeit", f"{G}/estg/__3b.html"),
        ("Mindestlohngesetz (MiLoG)", f"{G}/milog/"),
    ],
    "zinseszinsrechner": [
        ("§ 20 EStG – Kapitalvermögen, Sparer-Pauschbetrag (Abs. 9)", f"{G}/estg/__20.html"),
        ("§ 32d EStG – Gesonderter Steuertarif für Einkünfte aus Kapitalvermögen", f"{G}/estg/__32d.html"),
        ("Einlagensicherungsgesetz (EinSiG) – 100.000 € je Kunde und Bank", f"{G}/einsig/"),
    ],
    "kreditrechner": [
        ("§ 6 PAngV – Verbraucherdarlehen, effektiver Jahreszins", f"{G}/pangv_2022/__6.html"),
        ("§ 495 BGB – Widerrufsrecht bei Verbraucherdarlehen", f"{G}/bgb/__495.html"),
        ("§ 500 BGB – Vorzeitige Rückzahlung", f"{G}/bgb/__500.html"),
        ("§ 502 BGB – Vorfälligkeitsentschädigung", f"{G}/bgb/__502.html"),
    ],
    "etf-sparplan-rechner": [
        ("§ 20 InvStG – Teilfreistellung", f"{G}/invstg_2018/__20.html"),
        ("§ 18 InvStG – Vorabpauschale", f"{G}/invstg_2018/__18.html"),
        ("§ 32d EStG – Abgeltungsteuer", f"{G}/estg/__32d.html"),
        ("§ 20 EStG – Sparer-Pauschbetrag (Abs. 9)", f"{G}/estg/__20.html"),
    ],
    "zinsrechner": [
        ("§ 288 BGB – Verzugszinsen", f"{G}/bgb/__288.html"),
        ("§ 247 BGB – Basiszinssatz", f"{G}/bgb/__247.html"),
        ("Deutsche Bundesbank: Basiszinssatz", "https://www.bundesbank.de/de/bundesbank/organisation/agb-und-regelungen/basiszinssatz-607820"),
    ],
}
PACE_NOTE = ('<p class="note">Die Zielzeiten gehen von einem gleichmäßigen Tempo aus. '
             'Steigungen, Untergrund, Wetter und Ermüdung sind nicht berücksichtigt.</p>')

UEBER = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Über flottrechner – wer die Rechner pflegt und wie sie geprüft werden</title>
<meta name="description" content="Wer hinter flottrechner.de steht, wie die Rechner funktionieren, auf welchen Quellen sie beruhen und wie Sie Fehler melden können.">
<link rel="canonical" href="https://flottrechner.de/ueber-uns/">
<link rel="icon" href="../favicon-48.png" type="image/png" sizes="48x48">
<link rel="stylesheet" href="../style.css">
</head>
<body>
<header class="site"><div class="wrap">
  <a class="logo" href="../">flott<span>rechner</span></a>
  <nav class="top"><a href="../">Alle Rechner</a></nav>
</div></header>
<main><div class="wrap">
  <nav class="crumbs" aria-label="Brotkrumen"><a href="../">Startseite</a> › <span>Über uns</span></nav>
  <h1>Über flottrechner</h1>
  <p class="lead">flottrechner.de ist eine kleine, unabhängige Sammlung kostenloser Rechner für Alltag, Arbeit und Freizeit in Deutschland.</p>

  <h2>Wer steht dahinter?</h2>
  <p>Die Website wird von Gagan Chaudhary betrieben. Er arbeitet beruflich mit Finanz- und Fondsbuchhaltungssystemen bei einer Bank und betreut dort Anwendungen, in denen genaue Berechnungen und nachvollziehbare Zahlen täglich wichtig sind. Diese Sorgfalt soll auch für die Rechner auf flottrechner.de gelten. Die vollständigen Kontaktdaten stehen im <a href="../impressum/">Impressum</a>.</p>

  <h2>Wie die Rechner arbeiten</h2>
  <p>Alle Berechnungen laufen direkt in Ihrem Browser. Ihre Eingaben werden nicht an uns übertragen und nicht gespeichert. Unter jedem Rechner steht die verwendete Formel, damit Sie das Ergebnis selbst nachprüfen können.</p>

  <h2>Quellen und Aktualisierung</h2>
  <p>Gesetzliche Werte wie Mindestlohn, Mehrwertsteuersätze oder Pausenregeln stammen aus den Gesetzestexten auf gesetze-im-internet.de und aus amtlichen Veröffentlichungen. Jede Rechnerseite nennt ihre Quellen und das Datum der letzten fachlichen Prüfung. Ändern sich Werte, etwa der Mindestlohn zum Jahreswechsel, werden die Rechner angepasst.</p>

  <h2>Was die Rechner nicht leisten</h2>
  <p>Die Ergebnisse sind sorgfältig berechnete Schätzungen. Sie ersetzen keine Steuer-, Rechts- oder Finanzberatung. Bei Abfindungen, Steuern oder Arbeitsrecht hängt das Ergebnis im Einzelfall von weiteren Umständen ab.</p>

  <h2>Finanzierung</h2>
  <p>Die Rechner sind kostenlos und ohne Anmeldung nutzbar. Künftig kann die Website durch Werbung finanziert werden. Werbung hat keinen Einfluss auf die Berechnungen.</p>

  <h2>Fehler gefunden?</h2>
  <p>Wenn Ihnen ein Fehler oder ein veralteter Wert auffällt, schreiben Sie bitte an <a href="mailto:gaganveermaan@gmail.com">gaganveermaan@gmail.com</a>. Hinweise werden geprüft und berichtigt.</p>
</div></main>
<footer class="site"><div class="wrap">
  <div><a href="../ueber-uns/">Über uns</a><a href="../impressum/">Impressum</a><a href="../datenschutz/">Datenschutz</a></div>
  <div>© 2026 flottrechner.de</div>
</div></footer>
</body>
</html>
"""

def sources_html(slug):
    items = "".join(
        f'<li><a href="{u}"{"" if u.startswith("#") else " rel=\"noopener\""}>{t}</a></li>'
        for t, u in SOURCES[slug])
    return (f'<section class="sources" id="quellen"><h2>Quellen</h2><ul>{items}</ul>'
            f'<p class="stand">{STAND}</p></section>\n  ')

for f in sorted(glob.glob("*/index.html")) + ["index.html", "404.html"]:
    s = open(f).read()
    # footer link to Über uns (relative path depends on depth)
    pre = "" if f in ("index.html", "404.html") else "../"
    if f == "404.html":
        pre = "/"
    s = re.sub(r'<a href="(\.\./|/)?ueber-uns/">Über uns</a>', "", s)
    s = re.sub(r'(<div>)(<a href="(?:\.\./|/)?impressum/">Impressum</a>)',
               lambda m: f'{m.group(1)}<a href="{pre}ueber-uns/">Über uns</a>{m.group(2)}', s, count=1)
    slug = f.split("/")[0]
    if slug in SOURCES:
        s = re.sub(r'<section class="sources".*?</section>\n  ', "", s, flags=re.S)
        s = s.replace("<h2>Passende Rechner</h2>", sources_html(slug) + "<h2>Passende Rechner</h2>", 1)
    if slug == "pace-rechner" and PACE_NOTE not in s:
        s = s.replace("  <h2>Pace-Tabelle", "  " + PACE_NOTE + "\n\n  <h2>Pace-Tabelle", 1)
    if slug == "minuten-in-dezimal" and 'id="rechenweg"' not in s:
        s = s.replace("<h2>So wird gerechnet</h2>", '<h2 id="rechenweg">So wird gerechnet</h2>', 1)
    if slug == "prozentrechner" and 'id="rechenweg"' not in s:
        s = s.replace("<h2>Die drei Grundformeln</h2>", '<h2 id="rechenweg">Die drei Grundformeln</h2>', 1)
    open(f, "w").write(s)

import os
os.makedirs("ueber-uns", exist_ok=True)
open("ueber-uns/index.html", "w").write(UEBER)

sm = open("sitemap.xml").read()
if "/ueber-uns/" not in sm:
    sm = sm.replace("</urlset>", "  <url><loc>https://flottrechner.de/ueber-uns/</loc><lastmod>2026-12-25</lastmod></url>\n</urlset>")
    open("sitemap.xml", "w").write(sm)

css = open("style.css").read()
if "/* sources */" not in css:
    css = css.rstrip() + "\n\n/* sources */\n.sources ul{padding-left:1.1rem;margin:.4rem 0}.sources li{margin:.25rem 0}.sources .stand{font-size:.85rem;color:var(--muted)}\n@media (max-width:640px){main table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}}\n"
    open("style.css", "w").write(css)
print("ok")
