# Erzeugt die Rechner-Seiten aus einer gemeinsamen Vorlage.
import os, re

SITE = "https://flottrechner.de"
STAND = "Stand: Dezember 2026. Alle Angaben ohne Gewähr."

TOOLS = [  # slug, Name, Kurzbeschreibung
    ("spritkostenrechner", "Spritkostenrechner", "Fahrtkosten für Benzin, Diesel oder Strom, auch pro Person"),
    ("pace-rechner", "Pace-Rechner", "Pace, Tempo, Zielzeit und Zwischenzeiten für Läufer"),
    ("mehrwertsteuerrechner", "Mehrwertsteuerrechner", "Netto, Brutto und MwSt. mit 19 % oder 7 %"),
    ("prozentrechner", "Prozentrechner", "Prozentwert, Grundwert, Prozentsatz und Veränderung"),
    ("rabattrechner", "Rabattrechner", "Preis nach Rabatt, Rabatt in Prozent und Originalpreis"),
    ("arbeitszeitrechner", "Arbeitszeitrechner", "Arbeitsstunden mit Pausen, für Tag oder Woche"),
    ("ueberstundenrechner", "Überstundenrechner", "Überstunden und ihre Vergütung mit Zuschlag"),
    ("minuten-in-dezimal", "Minuten in Dezimal", "Stunden und Minuten in Dezimalstunden umrechnen"),
    ("stundenlohnrechner", "Stundenlohnrechner", "Vom Monatsgehalt zum Stundenlohn und zurück"),
    ("pendlerpauschale-rechner", "Pendlerpauschale-Rechner", "Entfernungspauschale 2026 mit 0,38 € ab km 1"),
    ("zinseszinsrechner", "Zinseszinsrechner", "Sparen mit Zins, Zinseszins und Sparrate"),
    ("kreditrechner", "Kreditrechner", "Monatsrate, Zinskosten und Tilgungsplan"),
    ("etf-sparplan-rechner", "ETF-Sparplan-Rechner", "Sparplan mit Rendite, Kosten und Steuern"),
    ("zinsrechner", "Zinsrechner", "Zinsen für Tage, Monate oder Jahre berechnen"),
    ("altersrechner", "Altersrechner", "Alter auf den Tag genau und Altersunterschied"),
    ("abfindungsrechner", "Abfindungsrechner", "Abfindung nach der Faustformel berechnen"),
]
NAME = {s: n for s, n, _ in TOOLS}

RELATED = {
    "spritkostenrechner": ["pendlerpauschale-rechner", "prozentrechner", "pace-rechner"],
    "pace-rechner": ["minuten-in-dezimal", "spritkostenrechner", "altersrechner"],
    "mehrwertsteuerrechner": ["rabattrechner", "prozentrechner", "stundenlohnrechner"],
    "prozentrechner": ["rabattrechner", "zinseszinsrechner", "mehrwertsteuerrechner"],
    "rabattrechner": ["prozentrechner", "mehrwertsteuerrechner"],
    "arbeitszeitrechner": ["ueberstundenrechner", "minuten-in-dezimal", "stundenlohnrechner"],
    "ueberstundenrechner": ["arbeitszeitrechner", "stundenlohnrechner", "minuten-in-dezimal"],
    "minuten-in-dezimal": ["arbeitszeitrechner", "ueberstundenrechner", "stundenlohnrechner"],
    "stundenlohnrechner": ["ueberstundenrechner", "arbeitszeitrechner", "kreditrechner"],
    "pendlerpauschale-rechner": ["spritkostenrechner", "stundenlohnrechner"],
    "altersrechner": ["pace-rechner", "arbeitszeitrechner"],
    "abfindungsrechner": ["stundenlohnrechner", "ueberstundenrechner"],
    "zinseszinsrechner": ["etf-sparplan-rechner", "zinsrechner", "kreditrechner"],
    "kreditrechner": ["zinsrechner", "zinseszinsrechner", "prozentrechner"],
    "etf-sparplan-rechner": ["zinseszinsrechner", "zinsrechner", "prozentrechner"],
    "zinsrechner": ["zinseszinsrechner", "kreditrechner", "etf-sparplan-rechner"],
}

def related_html(slug):
    return '<div class="related">' + "".join(
        f'<a href="../{r}/">{NAME[r]}</a>' for r in RELATED[slug]) + "</div>"

HEAD = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{site}/{slug}/">
<link rel="stylesheet" href="../style.css">
</head>
<body>
<header class="site"><div class="wrap">
  <a class="logo" href="../">flott<span>rechner</span></a>
  <nav class="top"><a href="../">Alle Rechner</a></nav>
</div></header>

<main><div class="wrap">
"""
FOOT = """
  <h2>Passende Rechner</h2>
  {related}

  <p class="stand">{stand}</p>
</div></main>

<footer class="site"><div class="wrap">
  <div><a href="../impressum/">Impressum</a><a href="../datenschutz/">Datenschutz</a></div>
  <div>© 2026 flottrechner.de</div>
</div></footer>

<script src="../app.js"></script>
<script>
{script}
</script>
</body>
</html>
"""

def faq(items):
    return '<h2>Häufige Fragen</h2>\n  <div class="faq">\n' + "\n".join(
        f'    <details><summary>{q}</summary>\n      <p>{a}</p></details>' for q, a in items) + "\n  </div>"

def write(slug, title, desc, body, script, stand=STAND):
    os.makedirs(slug, exist_ok=True)
    html = HEAD.format(title=title, desc=desc, site=SITE, slug=slug) + body + FOOT.format(
        related=related_html(slug), stand=stand, script=script)
    open(f"{slug}/index.html", "w").write(html)

PAGES = {}
def page(slug):
    def deco(fn):
        PAGES[slug] = fn
        return fn
    return deco

# ---------- Mehrwertsteuerrechner ----------
@page("mehrwertsteuerrechner")
def mwst():
    body = """  <h1>Mehrwertsteuerrechner</h1>
  <p class="lead">Rechnen Sie Netto in Brutto um, ziehen Sie die Mehrwertsteuer aus einem Bruttobetrag heraus oder ermitteln Sie Netto und Brutto aus dem Steuerbetrag – mit 19 %, 7 % oder eigenem Satz.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Richtung">
      <button type="button" id="m-netto" aria-pressed="true">Netto → Brutto</button>
      <button type="button" id="m-brutto" aria-pressed="false">Brutto → Netto</button>
      <button type="button" id="m-steuer" aria-pressed="false">MwSt-Betrag → Netto</button>
    </div>
    <div class="grid">
      <div>
        <label for="betrag" id="l-betrag">Nettobetrag</label>
        <div class="unit"><input id="betrag" type="text" inputmode="decimal" value="100"><em>€</em></div>
      </div>
      <div>
        <label for="satz">Steuersatz</label>
        <select id="satz">
          <option value="19">19 % (Regelsatz)</option>
          <option value="7">7 % (ermäßigt)</option>
          <option value="custom">anderer Satz</option>
        </select>
      </div>
      <div id="f-eigen" hidden>
        <label for="eigen">Eigener Steuersatz</label>
        <div class="unit"><input id="eigen" type="text" inputmode="decimal" value="16"><em>%</em></div>
      </div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Nettobetrag</dt><dd id="r-netto">–</dd></div>
        <div><dt>Mehrwertsteuer</dt><dd id="r-mwst">–</dd></div>
        <div><dt>Bruttobetrag</dt><dd id="r-brutto">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Brutto = Netto × (1 + Steuersatz). Netto = Brutto ÷ (1 + Steuersatz). Die enthaltene Mehrwertsteuer ist die Differenz. Beispiel: 100 € netto plus 19 % ergeben 119 € brutto; in 119 € brutto stecken 19 € Mehrwertsteuer.</p>

  <h2>Welcher Steuersatz gilt?</h2>
  <table>
    <thead><tr><th>Beispiele</th><th>Satz</th></tr></thead>
    <tbody>
      <tr><td>Die meisten Waren und Dienstleistungen, Getränke im Restaurant</td><td>19 %</td></tr>
      <tr><td>Viele Lebensmittel, Bücher und Zeitungen, Speisen im Restaurant (dauerhaft seit 1. Januar 2026) – jeweils nur, soweit § 12 Abs. 2 UStG und Anlage 2 sie begünstigen</td><td>7 %</td></tr>
    </tbody>
  </table>

  <h2>Beispielbeträge</h2>
  <table>
    <thead><tr><th>Netto</th><th>+ 19 %</th><th>Brutto (19 %)</th><th>+ 7 %</th><th>Brutto (7 %)</th></tr></thead>
    <tbody id="tabelle"></tbody>
  </table>

  """ + faq([
        ("Was ist der Unterschied zwischen Mehrwertsteuer und Umsatzsteuer?", "Im Alltag meinen beide Begriffe dasselbe. Im Steuerrecht heißt die Steuer Umsatzsteuer; „Mehrwertsteuer“ ist die übliche Bezeichnung auf Kassenbons und Rechnungen."),
        ("Wie rechne ich die Mehrwertsteuer aus einem Bruttobetrag heraus?", "Teilen Sie den Bruttobetrag durch 1,19 (bei 19 %) oder 1,07 (bei 7 %). Das Ergebnis ist der Nettobetrag; die Differenz zum Brutto ist die enthaltene Mehrwertsteuer."),
        ("Warum sind 19 % von brutto nicht die enthaltene Mehrwertsteuer?", "Weil sich die 19 % auf den Nettobetrag beziehen. In 119 € stecken 19 € Steuer, das sind nur rund 15,97 % des Bruttobetrags."),
        ("Welcher Steuersatz gilt seit 2026 im Restaurant?", "Für Speisen gilt seit dem 1. Januar 2026 dauerhaft der ermäßigte Satz von 7 %, egal ob vor Ort gegessen oder mitgenommen. Getränke bleiben bei 19 %."),
    ])
    script = """(function(){
  let modus = 'netto';
  function satz(){
    const s = FR.$('satz').value;
    FR.$('f-eigen').hidden = s !== 'custom';
    return s === 'custom' ? FR.num(FR.$('eigen').value) : Number(s);
  }
  function setModus(m){
    modus = m;
    FR.$('m-netto').setAttribute('aria-pressed', m === 'netto');
    FR.$('m-brutto').setAttribute('aria-pressed', m === 'brutto');
    FR.$('m-steuer').setAttribute('aria-pressed', m === 'steuer');
    FR.$('l-betrag').textContent = m === 'netto' ? 'Nettobetrag' : m === 'brutto' ? 'Bruttobetrag' : 'Enthaltene Mehrwertsteuer';
    calc();
  }
  function calc(){
    const b = FR.num(FR.$('betrag').value), s = satz();
    const err = FR.$('err'); err.textContent = '';
    if (!(b >= 0) || !(s >= 0)) {
      ['r-main','r-netto','r-mwst','r-brutto'].forEach(id => FR.$(id).textContent = '–');
      err.textContent = 'Bitte einen Betrag und einen Steuersatz eingeben.'; return;
    }
    if (modus === 'steuer' && !(s > 0)) {
      ['r-main','r-netto','r-mwst','r-brutto'].forEach(id => FR.$(id).textContent = '–');
      err.textContent = 'Für diese Richtung muss der Steuersatz größer als 0 sein.'; return;
    }
    const netto = modus === 'netto' ? b : modus === 'brutto' ? b / (1 + s/100) : b / (s/100);
    const brutto = modus === 'netto' ? b * (1 + s/100) : modus === 'brutto' ? b : netto + b;
    const mwst = brutto - netto;
    FR.$('r-main').innerHTML = modus === 'netto' ? FR.eur(brutto) + ' <small>brutto</small>'
      : modus === 'brutto' ? FR.eur(netto) + ' <small>netto</small>'
      : FR.eur(netto) + ' <small>netto</small> · ' + FR.eur(brutto) + ' <small>brutto</small>';
    FR.$('r-netto').textContent = FR.eur(netto);
    FR.$('r-mwst').textContent = FR.eur(mwst) + ' (' + FR.fmt(s, s % 1 ? 1 : 0) + ' %)';
    FR.$('r-brutto').textContent = FR.eur(brutto);
  }
  FR.$('m-netto').onclick = () => setModus('netto');
  FR.$('m-brutto').onclick = () => setModus('brutto');
  FR.$('m-steuer').onclick = () => setModus('steuer');
  FR.live(['betrag','satz','eigen'], calc);
  FR.$('tabelle').innerHTML = [10,50,100,250,500,1000].map(n =>
    `<tr><td>${FR.eur(n)}</td><td>${FR.eur(n*0.19)}</td><td>${FR.eur(n*1.19)}</td><td>${FR.eur(n*0.07)}</td><td>${FR.eur(n*1.07)}</td></tr>`).join('');
})();"""
    write("mehrwertsteuerrechner",
          "Mehrwertsteuerrechner: Netto & Brutto mit 19 % oder 7 % – flottrechner.de",
          "Mehrwertsteuer berechnen: Netto in Brutto umrechnen oder die MwSt. aus dem Bruttobetrag herausrechnen – mit 19 %, 7 % oder eigenem Steuersatz.",
          body, script)

# ---------- Prozentrechner ----------
@page("prozentrechner")
def prozent():
    body = """  <h1>Prozentrechner</h1>
  <p class="lead">Berechnen Sie Prozentwert, Prozentsatz, Grundwert oder die prozentuale Veränderung zwischen zwei Zahlen.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Was möchten Sie berechnen?">
      <button type="button" data-m="wert" aria-pressed="true">x % von y</button>
      <button type="button" data-m="satz" aria-pressed="false">x ist wie viel % von y</button>
      <button type="button" data-m="grund" aria-pressed="false">x ist y % von ?</button>
      <button type="button" data-m="diff" aria-pressed="false">Veränderung in %</button>
    </div>
    <div class="grid">
      <div>
        <label for="a" id="la">Prozentsatz</label>
        <div class="unit"><input id="a" type="text" inputmode="decimal" value="15"><em id="ua">%</em></div>
      </div>
      <div>
        <label for="b" id="lb">Grundwert</label>
        <div class="unit"><input id="b" type="text" inputmode="decimal" value="200"><em id="ub"></em></div>
      </div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl><div><dt>Rechenweg</dt><dd id="r-weg">–</dd></div></dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>Die drei Grundformeln</h2>
  <table>
    <thead><tr><th>Gesucht</th><th>Formel</th><th>Beispiel</th></tr></thead>
    <tbody>
      <tr><td>Prozentwert</td><td>Grundwert × Prozentsatz ÷ 100</td><td>15 % von 200 = 30</td></tr>
      <tr><td>Prozentsatz</td><td>Prozentwert ÷ Grundwert × 100</td><td>30 von 200 = 15 %</td></tr>
      <tr><td>Grundwert</td><td>Prozentwert ÷ Prozentsatz × 100</td><td>30 sind 15 % von 200</td></tr>
      <tr><td>Veränderung</td><td>(Neu − Alt) ÷ Alt × 100</td><td>von 80 auf 100 = +25 %</td></tr>
    </tbody>
  </table>

  """ + faq([
        ("Wie rechne ich Prozent im Kopf?", "10 % sind ein Zehntel, 1 % ist ein Hundertstel. 15 % von 200: 10 % sind 20, 5 % sind 10, zusammen 30."),
        ("Was ist der Unterschied zwischen Prozent und Prozentpunkten?", "Steigt ein Zinssatz von 2 % auf 3 %, ist er um einen Prozentpunkt gestiegen, aber um 50 Prozent. Prozentpunkte beschreiben den Abstand zweier Prozentsätze."),
        ("Warum gleichen sich +20 % und −20 % nicht aus?", "Weil sich die Prozente auf unterschiedliche Grundwerte beziehen: 100 plus 20 % ergibt 120, davon 20 % weniger sind 96."),
        ("Wie berechne ich einen Rabatt?", "Wählen Sie „x % von y“: Prozentsatz = Rabatt, Grundwert = Preis. Das Ergebnis ist die Ersparnis; der neue Preis wird zusätzlich angezeigt."),
    ])
    script = """(function(){
  let m = 'wert';
  const L = {
    wert: ['Prozentsatz','%','Grundwert',''],
    satz: ['Prozentwert (x)','','Grundwert (y)',''],
    grund: ['Prozentwert (x)','','Prozentsatz (y)','%'],
    diff: ['Alter Wert','','Neuer Wert','']
  };
  function setM(n){
    m = n;
    document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m));
    const l = L[m]; FR.$('la').textContent = l[0]; FR.$('ua').textContent = l[1]; FR.$('lb').textContent = l[2]; FR.$('ub').textContent = l[3];
    calc();
  }
  const f = (n) => FR.fmt(n, Math.abs(n) < 100 && n % 1 ? 2 : (n % 1 ? 2 : 0));
  function calc(){
    const a = FR.num(FR.$('a').value), b = FR.num(FR.$('b').value);
    const err = FR.$('err'); err.textContent = '';
    if (!Number.isFinite(a) || !Number.isFinite(b)) { FR.$('r-main').textContent='–'; FR.$('r-weg').textContent='–'; err.textContent='Bitte zwei Zahlen eingeben.'; return; }
    let main, weg;
    if (m === 'wert') { const r = b*a/100; main = f(r); weg = `${f(b)} × ${f(a)} ÷ 100 = ${f(r)} · ${f(b)} + ${f(a)} % = ${f(b+r)} · ${f(b)} − ${f(a)} % = ${f(b-r)}`; }
    else if (m === 'satz') { if (b === 0) { err.textContent='Der Grundwert darf nicht 0 sein.'; return; } const r = a/b*100; main = f(r)+' %'; weg = `${f(a)} ÷ ${f(b)} × 100 = ${f(r)} %`; }
    else if (m === 'grund') { if (b === 0) { err.textContent='Der Prozentsatz darf nicht 0 sein.'; return; } const r = a/b*100; main = f(r); weg = `${f(a)} ÷ ${f(b)} × 100 = ${f(r)}`; }
    else { if (a === 0) { err.textContent='Der alte Wert darf nicht 0 sein.'; return; } const r = (b-a)/Math.abs(a)*100; main = (r > 0 ? '+' : '') + f(r)+' %'; weg = `(${f(b)} − ${f(a)}) ÷ ${f(Math.abs(a))} × 100 = ${f(r)} %`; }
    FR.$('r-main').textContent = main; FR.$('r-weg').textContent = weg;
  }
  document.querySelectorAll('.tabs button').forEach(b => b.onclick = () => setM(b.dataset.m));
  FR.live(['a','b'], calc);
})();"""
    write("prozentrechner",
          "Prozentrechner: Prozent online berechnen – flottrechner.de",
          "Prozentrechner mit Rechenweg: Prozentwert, Prozentsatz, Grundwert und prozentuale Veränderung sofort berechnen – kostenlos und ohne Anmeldung.",
          body, script)

# ---------- Arbeitszeitrechner ----------
@page("arbeitszeitrechner")
def arbeitszeit():
    body = """  <h1>Arbeitszeitrechner</h1>
  <p class="lead">Berechnen Sie Ihre Arbeitszeit aus Beginn, Ende und Pause – für einen Tag oder eine ganze Woche, mit Über- und Minusstunden, Hinweis auf die gesetzlichen Pausen und optional Ihrem Verdienst.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Zeitraum">
      <button type="button" id="m-tag" aria-pressed="true">Ein Tag</button>
      <button type="button" id="m-woche" aria-pressed="false">Ganze Woche</button>
    </div>
    <div class="grid" id="f-tag">
      <div><label for="beginn">Arbeitsbeginn</label><input id="beginn" type="time" value="08:00"></div>
      <div><label for="ende">Arbeitsende</label><input id="ende" type="time" value="16:45"></div>
      <div><label for="pause">Pause</label><div class="unit"><input id="pause" type="text" inputmode="numeric" value="45"><em>Min.</em></div></div>
      <div><label for="tage">Arbeitstage pro Woche</label><input id="tage" type="number" min="1" max="7" step="1" value="5"></div>
    </div>
    <div id="f-woche" hidden>
      <table class="week">
        <thead><tr><th>Tag</th><th>Beginn</th><th>Ende</th><th>Pause (Min.)</th></tr></thead>
        <tbody id="w-body"></tbody>
      </table>
      <p class="hint">Freie Tage einfach leer lassen.</p>
      <div class="grid"><div><label for="soll">Vertragliche Wochenstunden</label><div class="unit"><input id="soll" type="text" inputmode="decimal" value="40"><em>Std.</em></div></div></div>
    </div>
    <div class="grid">
      <div><label for="lohn">Stundenlohn <span class="hint">(optional)</span></label><div class="unit"><input id="lohn" type="text" inputmode="decimal" placeholder="z. B. 15,50"><em>€</em></div></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Als Dezimalzahl</dt><dd id="r-dez">–</dd></div>
        <div><dt id="d-anw">Anwesenheit inkl. Pause</dt><dd id="r-anw">–</dd></div>
        <div><dt id="d-woche">Pro Woche</dt><dd id="r-woche">–</dd></div>
        <div><dt id="d-lohn">Verdienst pro Tag</dt><dd id="r-lohn">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Arbeitszeit = Ende − Beginn − Pause. Endet die Schicht nach Mitternacht, rechnet der Rechner automatisch über den Tageswechsel. Für die Lohnabrechnung werden Minuten oft als Dezimalzahl angegeben: 7 Stunden 30 Minuten sind 7,5 Stunden.</p>

  <h2>Pflichtpausen nach dem Arbeitszeitgesetz</h2>
  <table>
    <thead><tr><th>Arbeitszeit am Tag</th><th>Mindestpause</th></tr></thead>
    <tbody>
      <tr><td>bis 6 Stunden</td><td>keine</td></tr>
      <tr><td>mehr als 6 bis 9 Stunden</td><td>30 Minuten</td></tr>
      <tr><td>mehr als 9 Stunden</td><td>45 Minuten</td></tr>
    </tbody>
  </table>
  <p>Die Pause muss im Voraus feststehen und darf in Abschnitte von mindestens 15 Minuten aufgeteilt werden. Länger als sechs Stunden hintereinander darf niemand ohne Pause arbeiten (§ 4 ArbZG). Werktäglich sind in der Regel höchstens 8, ausnahmsweise 10 Stunden erlaubt (§ 3 ArbZG). Zwischen zwei Arbeitstagen müssen mindestens 11 Stunden Ruhezeit liegen (§ 5 ArbZG).</p>
  <p class="note">Der Rechner prüft nur, ob die eingegebene Pausenlänge zur Arbeitszeit passt. Ob die Pause rechtzeitig und in zulässigen Abschnitten genommen wurde, kann er nicht prüfen.</p>

  <h2>Minuten in Dezimalstunden</h2>
  <table>
    <thead><tr><th>Minuten</th><th>Dezimal</th><th>Minuten</th><th>Dezimal</th></tr></thead>
    <tbody>
      <tr><td>5</td><td>0,08</td><td>35</td><td>0,58</td></tr>
      <tr><td>10</td><td>0,17</td><td>40</td><td>0,67</td></tr>
      <tr><td>15</td><td>0,25</td><td>45</td><td>0,75</td></tr>
      <tr><td>20</td><td>0,33</td><td>50</td><td>0,83</td></tr>
      <tr><td>25</td><td>0,42</td><td>55</td><td>0,92</td></tr>
      <tr><td>30</td><td>0,50</td><td>60</td><td>1,00</td></tr>
    </tbody>
  </table>

  """ + faq([
        ("Zählt die Pause zur Arbeitszeit?", "Nein. Gesetzliche Ruhepausen sind keine Arbeitszeit und werden in der Regel nicht bezahlt. Der Rechner zieht die Pause deshalb von der Anwesenheitszeit ab."),
        ("Wie rechne ich Minuten in Dezimalstunden um?", "Teilen Sie die Minuten durch 60. 45 Minuten sind 45 ÷ 60 = 0,75 Stunden."),
        ("Was gilt bei Nachtschichten?", "Liegt das Ende vor dem Beginn, geht der Rechner davon aus, dass die Schicht über Mitternacht geht, und rechnet 24 Stunden hinzu."),
        ("Muss mein Arbeitgeber die Arbeitszeit erfassen?", "Nach der Rechtsprechung des Bundesarbeitsgerichts müssen Arbeitgeber die Arbeitszeit ihrer Beschäftigten erfassen. Wie genau, regeln Betrieb und Tarifvertrag."),
    ])
    script = """(function(){
  const TAGE = ['Mo','Di','Mi','Do','Fr','Sa','So'];
  let modus = 'tag';
  FR.$('w-body').innerHTML = TAGE.map((t, i) => {
    const w = i < 5;
    return `<tr><td>${t}</td><td><input type="time" id="wb${i}" aria-label="${t} Beginn" value="${w ? '08:00' : ''}"></td>` +
      `<td><input type="time" id="we${i}" aria-label="${t} Ende" value="${w ? '16:30' : ''}"></td>` +
      `<td><input type="text" inputmode="numeric" id="wp${i}" aria-label="${t} Pause in Minuten" value="${w ? '30' : ''}"></td></tr>`;
  }).join('');
  function min(t){ const [h,m] = String(t).split(':').map(Number); return (t && Number.isFinite(h) && Number.isFinite(m)) ? h*60+m : NaN; }
  const hm = x => { const v = Math.round(Math.abs(x)); return (x < 0 ? '−' : '') + Math.floor(v/60) + ' Std. ' + String(v%60).padStart(2,'0') + ' Min.'; };
  const pflicht = a => a > 540 ? 45 : a > 360 ? 30 : 0;
  function setModus(m){
    modus = m;
    FR.$('m-tag').setAttribute('aria-pressed', m === 'tag');
    FR.$('m-woche').setAttribute('aria-pressed', m === 'woche');
    FR.$('f-tag').hidden = m !== 'tag'; FR.$('f-woche').hidden = m !== 'woche';
    FR.$('d-anw').textContent = m === 'tag' ? 'Anwesenheit inkl. Pause' : 'Arbeitstage';
    FR.$('d-woche').textContent = m === 'tag' ? 'Pro Woche' : 'Differenz zum Soll';
    FR.$('d-lohn').textContent = m === 'tag' ? 'Verdienst pro Tag' : 'Verdienst pro Woche';
    calc();
  }
  const ids = ['r-main','r-dez','r-anw','r-woche','r-lohn'];
  function tag(){
    const b = min(FR.$('beginn').value), e = min(FR.$('ende').value);
    const p = FR.num(FR.$('pause').value) || 0, lohn = FR.num(FR.$('lohn').value);
    const tage = Math.min(7, Math.max(1, Math.round(FR.num(FR.$('tage').value) || 5)));
    const err = FR.$('err');
    if (!Number.isFinite(b) || !Number.isFinite(e)) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte Beginn und Ende eingeben.'; return; }
    let anw = e - b; if (anw <= 0) anw += 1440;
    const arbeit = anw - p;
    if (arbeit <= 0) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Die Pause ist länger als die Anwesenheit.'; return; }
    FR.$('r-main').innerHTML = hm(arbeit) + ' <small>Arbeitszeit</small>';
    FR.$('r-dez').textContent = FR.fmt(arbeit/60) + ' Std.';
    FR.$('r-anw').textContent = hm(anw);
    FR.$('r-woche').textContent = FR.fmt(arbeit*tage/60) + ' Std.';
    FR.$('r-lohn').textContent = lohn > 0 ? FR.eur(arbeit/60*lohn) : '–';
    if (p < pflicht(arbeit)) err.textContent = `Hinweis: Bei dieser Arbeitszeit schreibt das Arbeitszeitgesetz mindestens ${pflicht(arbeit)} Minuten Pause vor.`;
    else if (arbeit > 600) err.textContent = 'Hinweis: Mehr als 10 Stunden Arbeit am Tag sind nach dem Arbeitszeitgesetz in der Regel nicht erlaubt.';
  }
  function woche(){
    const err = FR.$('err'), lohn = FR.num(FR.$('lohn').value), soll = FR.num(FR.$('soll').value);
    let sum = 0, n = 0; const hinweise = [];
    for (let i = 0; i < 7; i++) {
      const b = min(FR.$('wb'+i).value), e = min(FR.$('we'+i).value), p = FR.num(FR.$('wp'+i).value) || 0;
      if (!Number.isFinite(b) && !Number.isFinite(e)) continue;
      if (!Number.isFinite(b) || !Number.isFinite(e)) { hinweise.push(`${TAGE[i]}: Beginn und Ende angeben`); continue; }
      let anw = e - b; if (anw <= 0) anw += 1440;
      const a = anw - p;
      if (a <= 0) { hinweise.push(`${TAGE[i]}: Pause länger als Anwesenheit`); continue; }
      if (p < pflicht(a)) hinweise.push(`${TAGE[i]}: mindestens ${pflicht(a)} Min. Pause nötig`);
      else if (a > 600) hinweise.push(`${TAGE[i]}: mehr als 10 Stunden`);
      sum += a; n++;
    }
    if (!n) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte mindestens einen Arbeitstag ausfüllen.'; return; }
    FR.$('r-main').innerHTML = hm(sum) + ' <small>pro Woche</small>';
    FR.$('r-dez').textContent = FR.fmt(sum/60) + ' Std.';
    FR.$('r-anw').textContent = n + (n === 1 ? ' Tag' : ' Tage') + ' · Ø ' + hm(sum/n);
    if (soll > 0) { const d = sum - soll*60; FR.$('r-woche').textContent = Math.abs(d) < 0.5 ? 'genau im Soll' : (d > 0 ? '+' : '') + hm(d) + (d > 0 ? ' Überstunden' : ' Minusstunden'); }
    else FR.$('r-woche').textContent = '–';
    FR.$('r-lohn').textContent = lohn > 0 ? FR.eur(sum/60*lohn) : '–';
    if (hinweise.length) err.textContent = 'Hinweis: ' + hinweise.join(' · ');
    else if (sum > 48*60) err.textContent = 'Hinweis: Mehr als 48 Stunden pro Woche sind nach dem Arbeitszeitgesetz nur vorübergehend und mit Ausgleich zulässig.';
  }
  function calc(){ FR.$('err').textContent = ''; modus === 'tag' ? tag() : woche(); }
  FR.$('m-tag').onclick = () => setModus('tag');
  FR.$('m-woche').onclick = () => setModus('woche');
  const w = []; for (let i = 0; i < 7; i++) w.push('wb'+i, 'we'+i, 'wp'+i);
  FR.live(['beginn','ende','pause','lohn','tage','soll'].concat(w), calc);
})();"""
    write("arbeitszeitrechner",
          "Arbeitszeitrechner: Arbeitsstunden mit Pause berechnen – flottrechner.de",
          "Arbeitszeit berechnen: Beginn, Ende und Pause eingeben und Arbeitsstunden, Dezimalstunden, Wochenstunden und Verdienst sehen – mit Pausenregeln nach ArbZG.",
          body, script)

# ---------- Stundenlohnrechner ----------
@page("stundenlohnrechner")
def stundenlohn():
    body = """  <h1>Stundenlohnrechner</h1>
  <p class="lead">Rechnen Sie Ihr Monatsgehalt in einen Stundenlohn um – oder umgekehrt – und vergleichen Sie ihn mit dem Mindestlohn.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Richtung">
      <button type="button" id="m-monat" aria-pressed="true">Monatsgehalt → Stundenlohn</button>
      <button type="button" id="m-stunde" aria-pressed="false">Stundenlohn → Monatsgehalt</button>
    </div>
    <div class="grid">
      <div>
        <label for="betrag" id="l-betrag">Monatsgehalt (brutto)</label>
        <div class="unit"><input id="betrag" type="text" inputmode="decimal" value="3000"><em>€</em></div>
      </div>
      <div>
        <label for="std">Wochenarbeitszeit</label>
        <div class="unit"><input id="std" type="text" inputmode="decimal" value="40"><em>Std.</em></div>
      </div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Arbeitsstunden pro Monat</dt><dd id="r-mstd">–</dd></div>
        <div><dt>Jahresgehalt (12 Monate)</dt><dd id="r-jahr">–</dd></div>
        <div><dt>Vergleich Mindestlohn 2027</dt><dd id="r-ml">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Ein Monat hat im Durchschnitt 52 ÷ 12 ≈ 4,33 Wochen. Monatliche Arbeitsstunden = Wochenstunden × 4,33. Stundenlohn = Monatsgehalt ÷ monatliche Arbeitsstunden. Beispiel: 3.000 € bei 40 Stunden pro Woche ergeben rund 173,3 Stunden und damit 17,31 € pro Stunde.</p>

  <h2>Gesetzlicher Mindestlohn</h2>
  <table>
    <thead><tr><th>Gültig ab</th><th>Mindestlohn pro Stunde</th></tr></thead>
    <tbody>
      <tr><td>1. Januar 2026</td><td>13,90 €</td></tr>
      <tr><td>1. Januar 2027</td><td>14,60 €</td></tr>
    </tbody>
  </table>
  <p>Mit dem Mindestlohn steigt auch die Minijob-Grenze: 603 € im Monat in 2026 und 633 € ab 2027. Der Rechner zeigt immer den Brutto-Stundenlohn; Steuern und Sozialabgaben sind nicht abgezogen.</p>

  """ + faq([
        ("Mit wie vielen Wochen pro Monat wird gerechnet?", "Mit 52 Wochen ÷ 12 Monate ≈ 4,33 Wochen. So gleichen sich kurze und lange Monate über das Jahr aus."),
        ("Ist das Ergebnis brutto oder netto?", "Brutto. Wenn Sie ein Bruttogehalt eingeben, ist auch der Stundenlohn brutto. Steuern und Sozialabgaben sind nicht abgezogen."),
        ("Werden Urlaubs- und Weihnachtsgeld berücksichtigt?", "Nein. Möchten Sie Sonderzahlungen einrechnen, addieren Sie sie zum Jahresgehalt und teilen Sie durch 12, bevor Sie den Betrag eingeben."),
        ("Wie hoch ist der Mindestlohn 2027?", "Ab dem 1. Januar 2027 beträgt der gesetzliche Mindestlohn 14,60 € pro Stunde, 2026 sind es 13,90 €."),
    ])
    script = """(function(){
  const W = 52/12, ML = 14.60;
  let modus = 'monat';
  function setModus(m){
    modus = m;
    FR.$('m-monat').setAttribute('aria-pressed', m === 'monat');
    FR.$('m-stunde').setAttribute('aria-pressed', m === 'stunde');
    FR.$('l-betrag').textContent = m === 'monat' ? 'Monatsgehalt (brutto)' : 'Stundenlohn (brutto)';
    FR.$('betrag').value = m === 'monat' ? '3000' : '17,50';
    calc();
  }
  function calc(){
    const b = FR.num(FR.$('betrag').value), s = FR.num(FR.$('std').value);
    const err = FR.$('err'); err.textContent = '';
    if (!(b > 0) || !(s > 0)) { ['r-main','r-mstd','r-jahr','r-ml'].forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte Betrag und Wochenstunden als positive Zahlen eingeben.'; return; }
    const mstd = s * W;
    const stunde = modus === 'monat' ? b / mstd : b;
    const monat = modus === 'monat' ? b : b * mstd;
    FR.$('r-main').innerHTML = modus === 'monat' ? FR.eur(stunde) + ' <small>pro Stunde</small>' : FR.eur(monat) + ' <small>pro Monat</small>';
    FR.$('r-mstd').textContent = FR.fmt(mstd, 1) + ' Std.';
    FR.$('r-jahr').textContent = FR.eur(monat * 12);
    const d = stunde - ML;
    FR.$('r-ml').textContent = d >= 0 ? FR.eur(d) + ' darüber' : FR.eur(-d) + ' darunter';
    if (d < 0) err.textContent = 'Hinweis: Dieser Stundenlohn liegt unter dem Mindestlohn von 14,60 €, der ab 1. Januar 2027 gilt.';
  }
  FR.$('m-monat').onclick = () => setModus('monat');
  FR.$('m-stunde').onclick = () => setModus('stunde');
  FR.live(['betrag','std'], calc);
})();"""
    write("stundenlohnrechner",
          "Stundenlohnrechner: Monatsgehalt in Stundenlohn umrechnen – flottrechner.de",
          "Stundenlohn berechnen: Monatsgehalt und Wochenstunden eingeben – oder vom Stundenlohn zum Monatsgehalt. Mit Vergleich zum Mindestlohn 2027 von 14,60 €.",
          body, script)

# ---------- Altersrechner ----------
@page("altersrechner")
def alter():
    body = """  <h1>Altersrechner</h1>
  <p class="lead">Berechnen Sie Ihr genaues Alter in Jahren, Monaten und Tagen, wie lange es noch bis zum nächsten Geburtstag dauert – oder den Altersunterschied zwischen zwei Personen.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Was möchten Sie berechnen?">
      <button type="button" id="m-alter" aria-pressed="true">Alter</button>
      <button type="button" id="m-diff" aria-pressed="false">Altersunterschied</button>
    </div>
    <div class="grid">
      <div><label for="geb" id="l-geb">Geburtsdatum</label><input id="geb" type="date" value="1990-05-15"></div>
      <div><label for="stichtag" id="l-stich">Stichtag <span class="hint">(Standard: heute)</span></label><input id="stichtag" type="date"></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt id="d-tage">Alter in Tagen</dt><dd id="r-tage">–</dd></div>
        <div><dt id="d-wochen">Alter in Wochen</dt><dd id="r-wochen">–</dd></div>
        <div><dt id="d-monate">Alter in Monaten</dt><dd id="r-monate">–</dd></div>
        <div><dt id="d-next">Nächster Geburtstag</dt><dd id="r-next">–</dd></div>
        <div><dt id="d-wtag">Geboren an einem</dt><dd id="r-wtag">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Der Rechner zählt zuerst die vollen Jahre, dann die vollen Monate und zuletzt die restlichen Tage bis zum Stichtag. Schaltjahre werden berücksichtigt. Für Menschen, die am 29. Februar geboren sind, zählt der Rechner in Nicht-Schaltjahren den 1. März. Im Alltag feiern viele schon am 28. Februar; für rechtliche Fristen kann eine andere Zählweise gelten.</p>

  """ + faq([
        ("Wie berechne ich mein Alter in Tagen?", "Der Rechner zählt alle Tage vom Geburtsdatum bis zum Stichtag, einschließlich der Schalttage. Das Ergebnis steht unter „Alter in Tagen“."),
        ("Kann ich das Alter zu einem anderen Datum berechnen?", "Ja. Tragen Sie unter „Stichtag“ ein beliebiges Datum ein, zum Beispiel den Tag einer Prüfung oder des Renteneintritts."),
        ("Wann hat man am 29. Februar Geburtstag?", "In Nicht-Schaltjahren gibt es den 29. Februar nicht. Der Rechner zählt dann den 1. März; viele feiern aber am 28. Februar. Eine einheitliche Regel für alle Zwecke gibt es nicht."),
    ])
    script = """(function(){
  const WT = ['Sonntag','Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag'];
  const pad = n => String(n).padStart(2,'0');
  const iso = d => d.getFullYear() + '-' + pad(d.getMonth()+1) + '-' + pad(d.getDate());
  const parse = s => { const m = /^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(s||''); return m ? new Date(Date.UTC(+m[1], +m[2]-1, +m[3])) : null; };
  const dim = (y, m) => new Date(Date.UTC(y, m+1, 0)).getUTCDate();
  const heute = iso(new Date());
  FR.$('stichtag').value = heute;
  let modus = 'alter';
  function bday(y, g){ // Geburtstag im Jahr y (29.2. -> 1.3.)
    const m = g.getUTCMonth(), d = g.getUTCDate();
    return (m === 1 && d === 29 && dim(y,1) === 28) ? new Date(Date.UTC(y, 2, 1)) : new Date(Date.UTC(y, m, d));
  }
  function ymd(g, s){
    let y = s.getUTCFullYear() - g.getUTCFullYear(), mo = s.getUTCMonth() - g.getUTCMonth(), d = s.getUTCDate() - g.getUTCDate();
    if (d < 0) { mo--; let pm = s.getUTCMonth() - 1, py = s.getUTCFullYear(); if (pm < 0) { pm = 11; py--; } d += dim(py, pm); }
    if (mo < 0) { y--; mo += 12; }
    return [y, mo, d];
  }
  function setModus(m){
    modus = m;
    FR.$('m-alter').setAttribute('aria-pressed', m === 'alter');
    FR.$('m-diff').setAttribute('aria-pressed', m === 'diff');
    FR.$('l-geb').textContent = m === 'alter' ? 'Geburtsdatum' : 'Geburtsdatum Person 1';
    FR.$('l-stich').innerHTML = m === 'alter' ? 'Stichtag <span class="hint">(Standard: heute)</span>' : 'Geburtsdatum Person 2';
    if (m === 'diff' && FR.$('stichtag').value === heute) FR.$('stichtag').value = '1993-09-02';
    if (m === 'alter' && FR.$('stichtag').value === '1993-09-02') FR.$('stichtag').value = heute;
    FR.$('d-tage').textContent = m === 'alter' ? 'Alter in Tagen' : 'Unterschied in Tagen';
    FR.$('d-wochen').textContent = m === 'alter' ? 'Alter in Wochen' : 'Unterschied in Wochen';
    FR.$('d-monate').textContent = m === 'alter' ? 'Alter in Monaten' : 'Unterschied in Monaten';
    FR.$('d-next').textContent = m === 'alter' ? 'Nächster Geburtstag' : 'Älter ist';
    FR.$('d-wtag').textContent = m === 'alter' ? 'Geboren an einem' : 'Wochentage der Geburt';
    calc();
  }
  function calc(){
    let g = parse(FR.$('geb').value), s = parse(FR.$('stichtag').value);
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-tage','r-wochen','r-monate','r-next','r-wtag'];
    if (!g || !s) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte ein gültiges Datum eingeben.'; return; }
    let aelter = '';
    if (modus === 'diff') {
      if (s < g) { const t = g; g = s; s = t; aelter = 'Person 2'; } else aelter = s > g ? 'Person 1' : 'beide gleich alt';
      FR.$('r-wtag').textContent = WT[parse(FR.$('geb').value).getUTCDay()] + ' / ' + WT[parse(FR.$('stichtag').value).getUTCDay()];
    } else if (s < g) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Der Stichtag liegt vor dem Geburtsdatum.'; return; }
    const [y, mo, d] = ymd(g, s);
    const tage = Math.round((s - g) / 864e5);
    FR.$('r-main').innerHTML = `${y} <small>Jahre</small> ${mo} <small>Monate</small> ${d} <small>Tage</small>` + (modus === 'diff' ? ' <small>Unterschied</small>' : '');
    FR.$('r-tage').textContent = tage.toLocaleString('de-DE');
    FR.$('r-wochen').textContent = Math.floor(tage/7).toLocaleString('de-DE') + ' Wochen, ' + (tage%7) + ' Tage';
    FR.$('r-monate').textContent = (y*12 + mo).toLocaleString('de-DE') + ' volle Monate';
    if (modus === 'diff') { FR.$('r-next').textContent = aelter; return; }
    let nb = bday(s.getUTCFullYear(), g); if (nb < s) nb = bday(s.getUTCFullYear()+1, g);
    const bis = Math.round((nb - s) / 864e5);
    FR.$('r-next').textContent = bis === 0 ? 'Heute – herzlichen Glückwunsch!' : bis === 1 ? `morgen (${WT[nb.getUTCDay()]})` : `in ${bis} Tagen (${WT[nb.getUTCDay()]})`;
    FR.$('r-wtag').textContent = WT[g.getUTCDay()];
  }
  FR.$('m-alter').onclick = () => setModus('alter');
  FR.$('m-diff').onclick = () => setModus('diff');
  FR.live(['geb','stichtag'], calc);
})();"""
    write("altersrechner",
          "Altersrechner: Alter auf den Tag genau berechnen – flottrechner.de",
          "Altersrechner: Geburtsdatum eingeben und das genaue Alter in Jahren, Monaten, Tagen und Wochen sehen – plus Tage bis zum nächsten Geburtstag.",
          body, script)

# ---------- Abfindungsrechner ----------
@page("abfindungsrechner")
def abfindung():
    body = """  <h1>Abfindungsrechner</h1>
  <p class="lead">Schätzen Sie die Höhe einer Abfindung nach der gängigen Faustformel: halbes Monatsgehalt pro Beschäftigungsjahr.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="gehalt">Monatsgehalt (brutto)</label><div class="unit"><input id="gehalt" type="text" inputmode="decimal" value="3500"><em>€</em></div></div>
      <div><label for="jahre">Beschäftigungsjahre</label><div class="unit"><input id="jahre" type="text" inputmode="decimal" value="8"><em>Jahre</em></div></div>
      <div><label for="faktor">Faktor <span class="hint">(üblich 0,5)</span></label><input id="faktor" type="text" inputmode="decimal" value="0,5"></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Bei Faktor 0,25</dt><dd id="r-025">–</dd></div>
        <div><dt>Bei Faktor 0,5</dt><dd id="r-05">–</dd></div>
        <div><dt>Bei Faktor 1,0</dt><dd id="r-1">–</dd></div>
        <div><dt>Bei Faktor 1,5</dt><dd id="r-15">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Abfindung = Monatsgehalt × Beschäftigungsjahre × Faktor. Der Faktor 0,5 entspricht der Abfindung nach § 1a Kündigungsschutzgesetz. Diese gilt aber nur in einem Sonderfall: Der Arbeitgeber kündigt betriebsbedingt, weist im Kündigungsschreiben auf die Abfindung hin, und Sie erheben innerhalb von drei Wochen keine Kündigungsschutzklage. Nur dort wird ein Zeitraum von mehr als sechs Monaten auf ein volles Jahr aufgerundet. In allen anderen Fällen ist 0,5 lediglich eine verbreitete Faustformel für Verhandlungen. Beispiel: 3.500 € × 8 Jahre × 0,5 = 14.000 €.</p>

  <h2>Wovon der Faktor abhängt</h2>
  <p>Die folgende Übersicht ist eine grobe, unverbindliche Orientierung. Im Einzelfall kann die Abfindung deutlich darunter oder darüber liegen.</p>
  <table>
    <thead><tr><th>Situation</th><th>Beispielhafte Spanne</th></tr></thead>
    <tbody>
      <tr><td>Kündigung wahrscheinlich wirksam, schwache Verhandlungsposition</td><td>0,25 bis 0,5</td></tr>
      <tr><td>Übliche Einigung vor dem Arbeitsgericht</td><td>0,5</td></tr>
      <tr><td>Kündigung angreifbar, langer Kündigungsschutz, Sonderkündigungsschutz</td><td>1,0 bis 1,5</td></tr>
    </tbody>
  </table>
  <p class="note">Einen gesetzlichen Anspruch auf eine Abfindung gibt es nur in Sonderfällen. Die Höhe ist Verhandlungssache. Dieser Rechner ersetzt keine Rechtsberatung.</p>

  """ + faq([
        ("Habe ich Anspruch auf eine Abfindung?", "In der Regel nicht. Ein Anspruch besteht etwa, wenn der Arbeitgeber sie bei einer betriebsbedingten Kündigung nach § 1a KSchG anbietet, oder wenn sie in einem Sozialplan oder Vergleich vereinbart wird."),
        ("Muss ich eine Abfindung versteuern?", "Ja, Abfindungen sind einkommensteuerpflichtig. Unter Umständen gilt die Fünftelregelung, die die Steuerlast mindert. Seit 2025 wird sie nicht mehr vom Arbeitgeber, sondern erst über die Steuererklärung berücksichtigt."),
        ("Fallen auf die Abfindung Sozialabgaben an?", "Eine echte Abfindung für den Verlust des Arbeitsplatzes ist in der Regel frei von Sozialversicherungsbeiträgen."),
        ("Welches Monatsgehalt zählt?", "Üblich ist das letzte Bruttomonatsgehalt. Oft werden Sonderzahlungen anteilig eingerechnet, etwa ein Zwölftel des Weihnachtsgelds."),
    ])
    script = """(function(){
  function calc(){
    const g = FR.num(FR.$('gehalt').value), j = FR.num(FR.$('jahre').value), f = FR.num(FR.$('faktor').value);
    const err = FR.$('err'); err.textContent = '';
    if (!(g > 0) || !(j > 0) || !(f > 0)) { ['r-main','r-025','r-05','r-1','r-15'].forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte Gehalt, Jahre und Faktor als positive Zahlen eingeben.'; return; }
    const a = x => FR.eur(g * j * x);
    FR.$('r-main').innerHTML = a(f) + ' <small>brutto</small>';
    FR.$('r-025').textContent = a(0.25); FR.$('r-05').textContent = a(0.5); FR.$('r-1').textContent = a(1); FR.$('r-15').textContent = a(1.5);
  }
  FR.live(['gehalt','jahre','faktor'], calc);
})();"""
    write("abfindungsrechner",
          "Abfindungsrechner: Abfindung nach Faustformel berechnen – flottrechner.de",
          "Abfindung berechnen: Monatsgehalt und Beschäftigungsjahre eingeben und die Abfindung nach der Faustformel (0,5 Gehälter pro Jahr) und mit anderen Faktoren sehen.",
          body, script)

# ---------- Minuten in Dezimal ----------
@page("minuten-in-dezimal")
def minuten_dezimal():
    rows = "".join(
        f"<tr><td>{m}</td><td>{m/60:.2f}".replace(".", ",") + f"</td><td>{m+30}</td><td>{(m+30)/60:.2f}".replace(".", ",") + "</td></tr>"
        for m in range(1, 31))
    body = """  <h1>Minuten in Dezimal umrechnen</h1>
  <p class="lead">Rechnen Sie Stunden und Minuten in Dezimalstunden um – oder Dezimalstunden zurück in Stunden und Minuten. Praktisch für Stundenzettel, Lohnabrechnung und Rechnungen.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Richtung">
      <button type="button" id="m-dez" aria-pressed="true">Std:Min → Dezimal</button>
      <button type="button" id="m-zeit" aria-pressed="false">Dezimal → Std:Min</button>
    </div>
    <div class="grid" id="f-zeit">
      <div><label for="std">Stunden</label><div class="unit"><input id="std" type="text" inputmode="numeric" value="7"><em>Std.</em></div></div>
      <div><label for="min">Minuten</label><div class="unit"><input id="min" type="text" inputmode="numeric" value="45"><em>Min.</em></div></div>
    </div>
    <div class="grid" id="f-dez" hidden>
      <div><label for="dez">Dezimalstunden</label><div class="unit"><input id="dez" type="text" inputmode="decimal" value="7,75"><em>Std.</em></div></div>
    </div>
    <div class="grid">
      <div><label for="lohn">Stundensatz <span class="hint">(optional)</span></label><div class="unit"><input id="lohn" type="text" inputmode="decimal" placeholder="z. B. 18,00"><em>€</em></div></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Stunden und Minuten</dt><dd id="r-hm">–</dd></div>
        <div><dt>Dezimalstunden</dt><dd id="r-dez">–</dd></div>
        <div><dt>Industrieminuten</dt><dd id="r-ind">–</dd></div>
        <div><dt>Betrag</dt><dd id="r-lohn">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Eine Stunde hat 60 Minuten. Um Minuten in Dezimalstunden umzurechnen, teilen Sie die Minuten durch 60 und addieren das Ergebnis zu den vollen Stunden. Beispiel: 7 Stunden 45 Minuten = 7 + 45 ÷ 60 = 7 + 0,75 = 7,75 Stunden.</p>
  <p>Der Rückweg funktioniert umgekehrt: Die Zahl vor dem Komma sind die vollen Stunden, die Nachkommastellen multiplizieren Sie mit 60. Beispiel: 8,4 Stunden = 8 Stunden und 0,4 × 60 = 24 Minuten, also 8:24.</p>

  <h2>Warum Dezimalstunden?</h2>
  <p>Mit Uhrzeiten lässt sich schlecht rechnen, weil eine Stunde 60 und nicht 100 Minuten hat. Wer 7:45 Stunden mit einem Stundenlohn von 18 € multiplizieren will, muss die Zeit zuerst in eine Dezimalzahl verwandeln: 7,75 × 18 € = 139,50 €. Deshalb arbeiten Lohnabrechnung, Zeiterfassungssysteme, Handwerkerrechnungen und Tabellenkalkulationen fast immer mit Dezimalstunden.</p>

  <h2>Der häufigste Fehler: 7,30 ist nicht 7:30</h2>
  <p>7:30 bedeutet sieben Stunden und dreißig Minuten – das sind 7,5 Dezimalstunden. Die Dezimalzahl 7,30 entspricht dagegen nur 7 Stunden und 18 Minuten. Wer auf dem Stundenzettel Uhrzeit und Dezimalzahl verwechselt, verliert bei 30 Minuten zwölf Minuten Arbeitszeit, bei einer Woche mit fünf solchen Tagen also eine volle Stunde. Prüfen Sie deshalb immer, welches Format ein Formular erwartet.</p>

  <h2>Was sind Industrieminuten?</h2>
  <p>In vielen Betrieben wird die Stunde in 100 Industrieminuten statt 60 Minuten geteilt. Eine Industrieminute ist ein Hundertstel einer Stunde, also 36 Sekunden. 45 normale Minuten sind 75 Industrieminuten – genau die Nachkommastellen der Dezimalstunde 0,75. Der Rechner zeigt die Industrieminuten deshalb gleich mit an.</p>

  <h2>Rundung bei Dezimalstunden</h2>
  <p>Manche Minutenwerte ergeben keine glatte Dezimalzahl: 10 Minuten sind 0,1666… Stunden. Der Rechner rundet die Anzeige auf zwei Nachkommastellen (0,17), rechnet intern aber genau weiter. Bei langen Stundenlisten lohnt es sich, erst alle Minuten zu addieren und dann umzurechnen, statt jede Zeile einzeln zu runden – so entstehen keine Rundungsdifferenzen.</p>

  <h2>Umrechnungstabelle Minuten in Dezimal</h2>
  <table>
    <thead><tr><th>Minuten</th><th>Dezimal</th><th>Minuten</th><th>Dezimal</th></tr></thead>
    <tbody>""" + rows + """</tbody>
  </table>

  """ + faq([
        ("Wie rechne ich Minuten in Dezimal um?", "Teilen Sie die Minuten durch 60. 15 Minuten sind 0,25, 30 Minuten 0,5 und 45 Minuten 0,75 Stunden. Die vollen Stunden bleiben vor dem Komma stehen."),
        ("Wie viel sind 20 Minuten als Dezimalzahl?", "20 ÷ 60 = 0,333… Stunden, gerundet 0,33. In Industrieminuten sind das 33 Industrieminuten."),
        ("Wie rechne ich Dezimalstunden in Minuten um?", "Multiplizieren Sie die Nachkommastellen mit 60. 0,6 Stunden sind 0,6 × 60 = 36 Minuten, 2,6 Stunden also 2 Stunden und 36 Minuten."),
        ("Wie rechne ich Arbeitszeit in Excel in Dezimal um?", "Steht die Zeit als Uhrzeit in einer Zelle, multiplizieren Sie sie mit 24 und formatieren das Ergebnis als Zahl: =A1*24. Aus 07:45 wird dann 7,75."),
        ("Was ist der Unterschied zwischen Industrieminuten und Dezimalstunden?", "Es ist dieselbe Einteilung in anderer Schreibweise: 0,75 Dezimalstunden sind 75 Industrieminuten. Beide teilen die Stunde in 100 Teile."),
    ])
    script = """(function(){
  let modus = 'dez';
  function setModus(m){
    modus = m;
    FR.$('m-dez').setAttribute('aria-pressed', m === 'dez');
    FR.$('m-zeit').setAttribute('aria-pressed', m === 'zeit');
    FR.$('f-zeit').hidden = m !== 'dez'; FR.$('f-dez').hidden = m !== 'zeit';
    calc();
  }
  function calc(){
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-hm','r-dez','r-ind','r-lohn'];
    let h;
    if (modus === 'dez') {
      const s = FR.num(FR.$('std').value || '0'), m = FR.num(FR.$('min').value || '0');
      if (!(s >= 0) || !(m >= 0)) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte Stunden und Minuten als Zahlen ab 0 eingeben.'; return; }
      h = s + m / 60;
      FR.$('r-main').innerHTML = FR.fmt(h) + ' <small>Dezimalstunden</small>';
    } else {
      h = FR.num(FR.$('dez').value);
      if (!(h >= 0)) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte eine Dezimalzahl ab 0 eingeben, z. B. 7,75.'; return; }
    }
    const total = Math.round(h * 60), hh = Math.floor(total / 60), mm = total % 60;
    const hm = hh + ':' + String(mm).padStart(2, '0');
    if (modus === 'zeit') FR.$('r-main').innerHTML = hm + ' <small>Std:Min</small>';
    FR.$('r-hm').textContent = hh + ' Std. ' + mm + ' Min.';
    FR.$('r-dez').textContent = FR.fmt(h) + ' Std.';
    FR.$('r-ind').textContent = FR.fmt(h * 100, 0) + ' Industrieminuten';
    const l = FR.num(FR.$('lohn').value);
    FR.$('r-lohn').textContent = l > 0 ? FR.eur(h * l) : '–';
  }
  FR.$('m-dez').onclick = () => setModus('dez');
  FR.$('m-zeit').onclick = () => setModus('zeit');
  FR.live(['std','min','dez','lohn'], calc);
})();"""
    write("minuten-in-dezimal",
          "Minuten in Dezimal umrechnen: Rechner & Tabelle – flottrechner.de",
          "Minuten in Dezimalstunden umrechnen und zurück: 7:45 Std. = 7,75. Mit Industrieminuten, Umrechnungstabelle und Betrag für Stundenzettel und Lohn.",
          body, script)

# ---------- Rabattrechner ----------
@page("rabattrechner")
def rabatt():
    body = """  <h1>Rabattrechner</h1>
  <p class="lead">Berechnen Sie den reduzierten Preis, den Rabatt in Prozent oder den ursprünglichen Preis – auch für zwei Rabatte hintereinander.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Was möchten Sie berechnen?">
      <button type="button" data-m="preis" aria-pressed="true">Preis nach Rabatt</button>
      <button type="button" data-m="prozent" aria-pressed="false">Rabatt in %</button>
      <button type="button" data-m="original" aria-pressed="false">Ursprünglicher Preis</button>
    </div>
    <div class="grid">
      <div><label for="a" id="la">Ursprünglicher Preis</label><div class="unit"><input id="a" type="text" inputmode="decimal" value="79,99"><em id="ua">€</em></div></div>
      <div><label for="b" id="lb">Rabatt</label><div class="unit"><input id="b" type="text" inputmode="decimal" value="25"><em id="ub">%</em></div></div>
      <div id="f-c"><label for="c">Zusätzlicher Rabatt <span class="hint">(optional)</span></label><div class="unit"><input id="c" type="text" inputmode="decimal" placeholder="z. B. 10"><em>%</em></div></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Ursprünglicher Preis</dt><dd id="r-alt">–</dd></div>
        <div><dt>Ersparnis</dt><dd id="r-spar">–</dd></div>
        <div><dt>Rabatt insgesamt</dt><dd id="r-proz">–</dd></div>
        <div><dt>Neuer Preis</dt><dd id="r-neu">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Neuer Preis = ursprünglicher Preis × (1 − Rabatt ÷ 100). Ersparnis = ursprünglicher Preis − neuer Preis. Beispiel: 79,99 € mit 25 % Rabatt ergeben 79,99 × 0,75 = 59,99 €; Sie sparen 20,00 €.</p>
  <p>Den Rabatt in Prozent erhalten Sie, wenn Sie die Ersparnis durch den ursprünglichen Preis teilen: (alter Preis − neuer Preis) ÷ alter Preis × 100. Ist nur der reduzierte Preis bekannt, rechnen Sie zurück: ursprünglicher Preis = neuer Preis ÷ (1 − Rabatt ÷ 100).</p>

  <h2>Zwei Rabatte sind nicht die Summe</h2>
  <p>„20 % auf alles, an der Kasse noch einmal 10 %“ klingt nach 30 %, ist aber weniger. Der zweite Rabatt bezieht sich auf den bereits reduzierten Preis: 100 € minus 20 % sind 80 €, davon 10 % weniger sind 72 €. Der Gesamtrabatt beträgt also 28 %, nicht 30 %. Allgemein gilt: Gesamtrabatt = 1 − (1 − r₁) × (1 − r₂). Tragen Sie den zweiten Rabatt im Feld „Zusätzlicher Rabatt“ ein, dann zeigt der Rechner den echten Gesamtrabatt.</p>

  <h2>Rabatte schnell im Kopf rechnen</h2>
  <ul>
    <li><strong>10 %</strong>: Komma eine Stelle nach links. 10 % von 49 € sind 4,90 €.</li>
    <li><strong>25 %</strong>: ein Viertel. 25 % von 80 € sind 20 €.</li>
    <li><strong>50 %</strong>: die Hälfte.</li>
    <li><strong>15 %</strong>: 10 % plus die Hälfte davon. 15 % von 60 € sind 6 € + 3 € = 9 €.</li>
    <li><strong>30 %</strong>: dreimal 10 %. 30 % von 120 € sind 36 €.</li>
  </ul>

  <h2>Rabatt, Skonto und Streichpreis</h2>
  <p>Ein <strong>Rabatt</strong> ist ein Preisnachlass, der beim Kauf gewährt wird, etwa im Schlussverkauf oder mit einem Gutscheincode. <strong>Skonto</strong> ist dagegen ein Nachlass für schnelles Bezahlen einer Rechnung, zum Beispiel „2 % Skonto bei Zahlung innerhalb von 10 Tagen“. Gerechnet wird beides gleich; der Rechner funktioniert also auch für Skonto.</p>
  <p>Wirbt ein Händler gegenüber Verbrauchern mit einer Preisermäßigung für eine Ware, muss er nach § 11 der Preisangabenverordnung den niedrigsten Gesamtpreis angeben, den er in den letzten 30 Tagen vor der Ermäßigung verlangt hat. Ein Vergleich mit einer unverbindlichen Preisempfehlung (UVP) des Herstellers ist etwas anderes als eine echte Preissenkung. Rechnen Sie deshalb im Zweifel mit dem bisherigen eigenen Preis des Händlers.</p>

  <h2>Beispiele</h2>
  <table>
    <thead><tr><th>Preis</th><th>− 10 %</th><th>− 20 %</th><th>− 25 %</th><th>− 30 %</th><th>− 50 %</th></tr></thead>
    <tbody id="tabelle"></tbody>
  </table>

  """ + faq([
        ("Wie berechne ich den Preis nach einem Rabatt?", "Multiplizieren Sie den Preis mit (100 − Rabatt) ÷ 100. Bei 30 % Rabatt auf 60 € also 60 × 0,7 = 42 €."),
        ("Wie viel Prozent Rabatt bekomme ich?", "Teilen Sie die Ersparnis durch den ursprünglichen Preis und multiplizieren Sie mit 100. Von 50 € auf 40 € sind (50 − 40) ÷ 50 × 100 = 20 % Rabatt."),
        ("Wie rechne ich vom reduzierten Preis auf den alten Preis zurück?", "Teilen Sie den reduzierten Preis durch (1 − Rabatt ÷ 100). 42 € nach 30 % Rabatt waren vorher 42 ÷ 0,7 = 60 €."),
        ("Ergeben 20 % und 10 % Rabatt zusammen 30 %?", "Nein, nur 28 %. Der zweite Rabatt wird vom bereits reduzierten Preis abgezogen."),
        ("Wird der Rabatt vom Brutto- oder vom Nettopreis abgezogen?", "Im Laden sind Preise für Verbraucher Bruttopreise inklusive Mehrwertsteuer; der Rabatt wird davon abgezogen. Prozentual ist das Ergebnis gleich, egal ob Sie mit Netto oder Brutto rechnen."),
    ])
    script = """(function(){
  let m = 'preis';
  const L = {
    preis:    ['Ursprünglicher Preis','€','Rabatt','%', true],
    prozent:  ['Ursprünglicher Preis','€','Neuer Preis','€', false],
    original: ['Neuer Preis','€','Rabatt','%', true]
  };
  function setM(n){
    m = n;
    document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m));
    const l = L[m]; FR.$('la').textContent = l[0]; FR.$('ua').textContent = l[1]; FR.$('lb').textContent = l[2]; FR.$('ub').textContent = l[3];
    FR.$('f-c').hidden = !l[4];
    FR.$('b').value = m === 'prozent' ? '59,99' : '25';
    FR.$('a').value = m === 'original' ? '59,99' : '79,99';
    calc();
  }
  const pct = x => FR.fmt(x, Math.abs(x - Math.round(x)) < 0.005 ? 0 : 2) + ' %';
  function calc(){
    const a = FR.num(FR.$('a').value), b = FR.num(FR.$('b').value);
    const c = FR.$('f-c').hidden ? 0 : (FR.num(FR.$('c').value) || 0);
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-alt','r-spar','r-proz','r-neu'];
    const stop = t => { ids.forEach(i => FR.$(i).textContent='–'); err.textContent = t; };
    if (!(a > 0) || !(b >= 0)) return stop('Bitte positive Zahlen eingeben.');
    if (m !== 'prozent' && (b >= 100 || c >= 100 || c < 0)) return stop('Ein Rabatt muss zwischen 0 und unter 100 % liegen.');
    let alt, neu;
    const faktor = (1 - b/100) * (1 - c/100);
    if (m === 'preis') { alt = a; neu = a * faktor; FR.$('r-main').innerHTML = FR.eur(neu) + ' <small>neuer Preis</small>'; }
    else if (m === 'original') { neu = a; alt = a / faktor; FR.$('r-main').innerHTML = FR.eur(alt) + ' <small>ursprünglich</small>'; }
    else { alt = a; neu = b; if (neu > alt) err.textContent = 'Hinweis: Der neue Preis ist höher als der alte – das ist ein Aufschlag, kein Rabatt.'; FR.$('r-main').innerHTML = pct((alt - neu) / alt * 100) + ' <small>Rabatt</small>'; }
    FR.$('r-alt').textContent = FR.eur(alt);
    FR.$('r-spar').textContent = FR.eur(alt - neu);
    FR.$('r-proz').textContent = pct((alt - neu) / alt * 100);
    FR.$('r-neu').textContent = FR.eur(neu);
  }
  document.querySelectorAll('.tabs button').forEach(b => b.onclick = () => setM(b.dataset.m));
  FR.live(['a','b','c'], calc);
  FR.$('tabelle').innerHTML = [10,20,50,100,250,500].map(p =>
    '<tr><td>' + FR.eur(p) + '</td>' + [10,20,25,30,50].map(r => '<td>' + FR.eur(p * (1 - r/100)) + '</td>').join('') + '</tr>').join('');
})();"""
    write("rabattrechner",
          "Rabattrechner: Preis nach Rabatt & Prozent berechnen – flottrechner.de",
          "Rabatt berechnen: reduzierten Preis, Rabatt in Prozent oder ursprünglichen Preis ermitteln – auch für zwei Rabatte hintereinander und Skonto.",
          body, script)

# ---------- Pendlerpauschale ----------
@page("pendlerpauschale-rechner")
def pendler():
    body = """  <h1>Pendlerpauschale-Rechner 2026</h1>
  <p class="lead">Berechnen Sie Ihre Entfernungspauschale für 2026 – 0,38 € ab dem ersten Kilometer – mit Homeoffice-Tagen und einer Schätzung Ihrer Steuerersparnis.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="km">Entfernung Wohnung – Arbeit <span class="hint">(einfach)</span></label><div class="unit"><input id="km" type="text" inputmode="numeric" value="25"><em>km</em></div></div>
      <div><label for="tage">Tage im Büro pro Jahr</label><div class="unit"><input id="tage" type="text" inputmode="numeric" value="180"><em>Tage</em></div></div>
      <div><label for="ho">Homeoffice-Tage pro Jahr</label><div class="unit"><input id="ho" type="text" inputmode="numeric" value="40"><em>Tage</em></div></div>
      <div>
        <label for="vm">Verkehrsmittel</label>
        <select id="vm">
          <option value="auto">eigenes oder überlassenes Auto</option>
          <option value="andere">Bus, Bahn, Fahrrad, zu Fuß, Fahrgemeinschaft (Mitfahrer)</option>
        </select>
      </div>
      <div><label for="wk">Weitere Werbungskosten <span class="hint">(optional)</span></label><div class="unit"><input id="wk" type="text" inputmode="decimal" placeholder="z. B. 300"><em>€</em></div></div>
      <div><label for="satz">Persönlicher Grenzsteuersatz <span class="hint">(Schätzung)</span></label><div class="unit"><input id="satz" type="text" inputmode="decimal" value="30"><em>%</em></div></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Homeoffice-Pauschale</dt><dd id="r-ho">–</dd></div>
        <div><dt>Werbungskosten gesamt</dt><dd id="r-wk">–</dd></div>
        <div><dt>Über dem Pauschbetrag (1.230 €)</dt><dd id="r-ueber">–</dd></div>
        <div><dt>Geschätzte Steuerersparnis</dt><dd id="r-spar">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Entfernungspauschale = volle Kilometer der einfachen Strecke × Arbeitstage im Büro × 0,38 €. Seit dem 1. Januar 2026 gilt dieser Satz einheitlich ab dem ersten Kilometer. Beispiel: 25 km an 180 Tagen ergeben 25 × 180 × 0,38 € = 1.710 €.</p>
  <p>Für Tage, an denen Sie überwiegend zu Hause arbeiten und nicht ins Büro fahren, gibt es stattdessen die Homeoffice-Pauschale von 6 € pro Tag, höchstens 1.260 € im Jahr. Beide Pauschalen zählen zu den Werbungskosten. Das Finanzamt zieht automatisch einen Arbeitnehmer-Pauschbetrag von 1.230 € ab; nur was Ihre Werbungskosten darüber hinaus ausmachen, senkt Ihre Steuer zusätzlich.</p>

  <h2>Was sich 2026 geändert hat</h2>
  <table>
    <thead><tr><th>Steuerjahr</th><th>Kilometer 1 bis 20</th><th>ab Kilometer 21</th></tr></thead>
    <tbody>
      <tr><td>2022 bis 2025</td><td>0,30 €</td><td>0,38 €</td></tr>
      <tr><td>ab 2026</td><td>0,38 €</td><td>0,38 €</td></tr>
    </tbody>
  </table>
  <p>Die Erhöhung gilt dauerhaft. Wer weniger als 21 Kilometer pendelt, profitiert am stärksten: Bei 20 km und 220 Arbeitstagen steigt die Pauschale von 1.320 € auf 1.672 €. Für die Steuererklärung 2025 gilt noch die alte Staffelung.</p>

  <h2>Die wichtigsten Regeln</h2>
  <ul>
    <li><strong>Einfache Strecke:</strong> Es zählt nur der Hinweg, nicht Hin- und Rückfahrt. Angefangene Kilometer werden nicht berücksichtigt.</li>
    <li><strong>Kürzeste Straßenverbindung:</strong> Maßgeblich ist grundsätzlich die kürzeste Straßenverbindung. Eine längere Strecke wird nur anerkannt, wenn sie offensichtlich verkehrsgünstiger ist und regelmäßig genutzt wird.</li>
    <li><strong>Unabhängig vom Verkehrsmittel:</strong> Die Pauschale gibt es auch für Radfahrer, Fußgänger und Bahnfahrer. Ohne eigenes oder überlassenes Auto ist sie auf 4.500 € im Jahr begrenzt. Höhere tatsächliche Kosten für öffentliche Verkehrsmittel können Sie stattdessen ansetzen.</li>
    <li><strong>Nur Tage im Büro:</strong> Urlaubs-, Krankheits- und Homeoffice-Tage zählen nicht. Viele Vollzeitbeschäftigte kommen auf 210 bis 230 Arbeitstage im Jahr.</li>
    <li><strong>Ein Tag, eine Pauschale:</strong> Für denselben Tag gibt es grundsätzlich nicht Homeoffice- und Entfernungspauschale zusammen. Ausnahmen gelten unter anderem, wenn im Büro kein anderer Arbeitsplatz zur Verfügung steht.</li>
  </ul>

  <h2>Büro oder Homeoffice – was bringt mehr?</h2>
  <p>Ein Bürotag bringt 0,38 € je Kilometer, ein Homeoffice-Tag pauschal 6 €. Ab 16 Kilometern einfacher Strecke ist ein Bürotag steuerlich also mehr wert (16 × 0,38 € = 6,08 €). Bei kürzeren Wegen ist die Homeoffice-Pauschale höher. Entscheidend ist aber immer, ob Ihre Werbungskosten insgesamt über 1.230 € liegen.</p>

  <h2>Wie die Steuerersparnis geschätzt wird</h2>
  <p>Der Rechner multipliziert den Teil Ihrer Werbungskosten, der über dem Pauschbetrag liegt, mit dem eingegebenen Grenzsteuersatz. Der Grenzsteuersatz ist der Steuersatz auf den letzten verdienten Euro; bei mittleren Einkommen liegt er häufig zwischen 25 und 35 %. Solidaritätszuschlag und Kirchensteuer sind nicht eingerechnet. Das Ergebnis ist eine grobe Orientierung – die genaue Erstattung ergibt sich erst aus dem Steuerbescheid.</p>
  <p class="note">Der Rechner ersetzt keine Steuerberatung. Sonderfälle wie Familienheimfahrten, Behinderung, Dienstwagen oder Fahrten zu wechselnden Einsatzorten sind nicht abgebildet.</p>

  """ + faq([
        ("Wie hoch ist die Pendlerpauschale 2026?", "Seit dem 1. Januar 2026 beträgt sie 0,38 € für jeden vollen Kilometer der einfachen Strecke, und zwar schon ab dem ersten Kilometer. Vorher gab es für die ersten 20 Kilometer nur 0,30 €."),
        ("Zählt bei der Pendlerpauschale Hin- und Rückweg?", "Nein. Es zählt nur die einfache Entfernung zwischen Wohnung und erster Tätigkeitsstätte – auch wenn Sie die Strecke zweimal am Tag fahren."),
        ("Bekomme ich die Pendlerpauschale auch mit dem Deutschlandticket?", "Ja. Die Pauschale hängt nicht vom Verkehrsmittel ab. Ohne Auto ist sie auf 4.500 € im Jahr gedeckelt; liegen die tatsächlichen Ticketkosten höher, können Sie diese ansetzen."),
        ("Lohnt sich die Pendlerpauschale bei kurzer Strecke?", "Nur wenn Ihre Werbungskosten insgesamt den Arbeitnehmer-Pauschbetrag von 1.230 € übersteigen. Bei 10 km und 200 Bürotagen kommen Sie zum Beispiel auf 760 € – ohne weitere Werbungskosten bringt das keine zusätzliche Ersparnis."),
        ("Wie viele Arbeitstage kann ich ansetzen?", "Nur die Tage, an denen Sie tatsächlich zur Arbeit gefahren sind. Bei einer Fünftagewoche sind 210 bis 230 Tage üblich; das Finanzamt kann bei auffällig hohen Angaben Nachweise verlangen."),
    ])
    script = """(function(){
  const SATZ = 0.38, HO = 6, HO_MAX = 1260, CAP = 4500, PB = 1230;
  function calc(){
    const km = Math.floor(FR.num(FR.$('km').value)), tage = Math.round(FR.num(FR.$('tage').value) || 0);
    const ho = Math.round(FR.num(FR.$('ho').value) || 0), wk = FR.num(FR.$('wk').value) || 0, satz = FR.num(FR.$('satz').value);
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-ho','r-wk','r-ueber','r-spar'];
    if (!(km >= 1) || tage < 0 || ho < 0) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte die Entfernung (mindestens 1 km) und die Tage eingeben.'; return; }
    let ep = km * tage * SATZ, gedeckelt = false;
    if (FR.$('vm').value === 'andere' && ep > CAP) { ep = CAP; gedeckelt = true; }
    const hop = Math.min(ho * HO, HO_MAX);
    const gesamt = ep + hop + Math.max(0, wk), ueber = Math.max(0, gesamt - PB);
    FR.$('r-main').innerHTML = FR.eur(ep) + ' <small>Entfernungspauschale</small>';
    FR.$('r-ho').textContent = FR.eur(hop) + (ho * HO > HO_MAX ? ' (Höchstbetrag)' : '');
    FR.$('r-wk').textContent = FR.eur(gesamt);
    FR.$('r-ueber').textContent = ueber > 0 ? FR.eur(ueber) : 'nicht überschritten';
    FR.$('r-spar').textContent = ueber > 0 && satz > 0 ? 'ca. ' + FR.eur(ueber * Math.min(satz, 45) / 100) : '–';
    const h = [];
    if (gedeckelt) h.push('Ohne Auto ist die Entfernungspauschale auf 4.500 € im Jahr begrenzt.');
    if (tage + ho > 260) h.push('Büro- und Homeoffice-Tage zusammen sind ungewöhnlich hoch – üblich sind etwa 210 bis 230 Arbeitstage.');
    if (satz > 45) h.push('Der Spitzensteuersatz liegt bei 45 %; der Rechner rechnet mit höchstens 45 %.');
    if (h.length) err.textContent = 'Hinweis: ' + h.join(' ');
  }
  FR.live(['km','tage','ho','vm','wk','satz'], calc);
})();"""
    write("pendlerpauschale-rechner",
          "Pendlerpauschale-Rechner 2026: 0,38 € ab km 1 – flottrechner.de",
          "Pendlerpauschale 2026 berechnen: 0,38 € ab dem ersten Kilometer, mit Homeoffice-Pauschale, Arbeitnehmer-Pauschbetrag und geschätzter Steuerersparnis.",
          body, script)

# ---------- Überstundenrechner ----------
@page("ueberstundenrechner")
def ueberstunden():
    body = """  <h1>Überstundenrechner</h1>
  <p class="lead">Berechnen Sie Ihre Überstunden aus Soll- und Ist-Arbeitszeit – und was sie als Geld mit oder ohne Zuschlag oder als Freizeitausgleich wert sind.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="soll">Vertragliche Wochenstunden</label><div class="unit"><input id="soll" type="text" inputmode="decimal" value="40"><em>Std.</em></div></div>
      <div><label for="ist">Tatsächlich gearbeitet pro Woche</label><div class="unit"><input id="ist" type="text" inputmode="decimal" value="43,5"><em>Std.</em></div></div>
      <div><label for="wochen">Zeitraum</label><div class="unit"><input id="wochen" type="text" inputmode="numeric" value="4"><em>Wochen</em></div></div>
      <div><label for="gehalt">Monatsgehalt (brutto)</label><div class="unit"><input id="gehalt" type="text" inputmode="decimal" value="3500"><em>€</em></div></div>
      <div><label for="zuschlag">Überstundenzuschlag <span class="hint">(laut Vertrag oder Tarif)</span></label><div class="unit"><input id="zuschlag" type="text" inputmode="decimal" value="25"><em>%</em></div></div>
      <div><label for="tage">Arbeitstage pro Woche</label><input id="tage" type="number" min="1" max="7" step="1" value="5"></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Stundenlohn (brutto)</dt><dd id="r-lohn">–</dd></div>
        <div><dt>Vergütung ohne Zuschlag</dt><dd id="r-ohne">–</dd></div>
        <div><dt>Vergütung mit Zuschlag</dt><dd id="r-mit">–</dd></div>
        <div><dt>Als Freizeitausgleich</dt><dd id="r-frei">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2>So wird gerechnet</h2>
  <p>Überstunden = (tatsächliche Wochenstunden − vertragliche Wochenstunden) × Anzahl der Wochen. Der Stundenlohn ergibt sich aus Monatsgehalt ÷ (Wochenstunden × 4,33), denn ein Monat hat im Durchschnitt 52 ÷ 12 ≈ 4,33 Wochen. Vergütung = Überstunden × Stundenlohn × (1 + Zuschlag ÷ 100).</p>
  <p>Beispiel: Bei 40 Soll- und 43,5 Ist-Stunden fallen pro Woche 3,5 Überstunden an, in vier Wochen also 14 Stunden. Bei 3.500 € brutto beträgt der Stundenlohn rund 20,19 €. Ohne Zuschlag sind die Überstunden 282,69 € wert, mit 25 % Zuschlag 353,37 €. Als Freizeit entsprechen 14 Stunden bei acht Stunden pro Tag 1,75 freien Tagen.</p>

  <h2>Gibt es einen Anspruch auf Bezahlung?</h2>
  <p>Ein Gesetz, das allgemein einen Überstundenzuschlag vorschreibt, gibt es in Deutschland nicht. Ob und wie Überstunden bezahlt oder ausgeglichen werden, regeln Arbeitsvertrag, Tarifvertrag oder Betriebsvereinbarung. Fehlt eine Regelung, gilt eine Vergütung nach § 612 BGB als stillschweigend vereinbart, wenn die Mehrarbeit den Umständen nach nur gegen Bezahlung zu erwarten ist. Bei Führungskräften und sehr hohen Gehältern kann das anders sein.</p>
  <p>Wichtig ist außerdem, dass der Arbeitgeber die Überstunden angeordnet, gebilligt oder zumindest geduldet hat. Wer Überstunden einklagen will, muss sie in der Regel nachweisen können. Notieren Sie deshalb Beginn, Ende und Pausen jedes Arbeitstags.</p>

  <h2>Klauseln, Fristen und Mindestlohn</h2>
  <ul>
    <li><strong>„Mit dem Gehalt abgegolten“:</strong> Pauschale Klauseln, nach denen alle Überstunden ohne Grenze mit dem Gehalt abgegolten sind, sind nach der Rechtsprechung des Bundesarbeitsgerichts oft unwirksam, weil nicht erkennbar ist, wie viele Stunden gemeint sind. Eine klar begrenzte Zahl kann dagegen wirksam sein.</li>
    <li><strong>Ausschlussfristen:</strong> Viele Arbeits- und Tarifverträge verlangen, dass Ansprüche innerhalb von drei Monaten schriftlich geltend gemacht werden. Sonst verfallen sie – auch vor Ablauf der allgemeinen Verjährung von drei Jahren.</li>
    <li><strong>Mindestlohn:</strong> Jede geleistete Arbeitsstunde muss mindestens mit dem gesetzlichen Mindestlohn bezahlt werden – 13,90 € im Jahr 2026 und 14,60 € ab 2027. Das gilt auch für Überstunden.</li>
    <li><strong>Arbeitszeitgesetz:</strong> Auch mit Überstunden dürfen werktäglich höchstens zehn Stunden gearbeitet werden, und im Durchschnitt von sechs Monaten nicht mehr als acht Stunden pro Werktag.</li>
  </ul>

  <h2>Werden Überstundenzuschläge versteuert?</h2>
  <p>Ja. Überstundenvergütungen und -zuschläge sind normaler Arbeitslohn und unterliegen Lohnsteuer und Sozialabgaben. Eine allgemeine Steuerbefreiung für Überstundenzuschläge war politisch angekündigt, ist aber bis Dezember 2026 nicht in Kraft getreten. Steuerfrei sind unter bestimmten Grenzen nur Zuschläge für Sonntags-, Feiertags- und Nachtarbeit nach § 3b EStG.</p>
  <p class="note">Der Rechner zeigt Bruttowerte und ersetzt keine Rechtsberatung. Ob Ihnen eine Vergütung zusteht, hängt von Ihrem Vertrag und Ihrer Situation ab.</p>

  """ + faq([
        ("Wie berechne ich meine Überstunden?", "Ziehen Sie Ihre vertragliche Arbeitszeit von der tatsächlich gearbeiteten Zeit ab. Bei 40 Stunden Soll und 43,5 Stunden Ist sind das 3,5 Überstunden pro Woche."),
        ("Wie viel Zuschlag gibt es für Überstunden?", "Einen gesetzlichen Zuschlag gibt es nicht. Häufig sehen Tarifverträge 25 % vor, teils mehr. Was für Sie gilt, steht im Arbeits- oder Tarifvertrag."),
        ("Muss mein Arbeitgeber Überstunden bezahlen?", "Wenn sie angeordnet oder geduldet wurden und keine wirksame Abgeltungsklausel besteht, in der Regel ja – entweder als Geld oder als Freizeitausgleich, je nach Vereinbarung."),
        ("Verfallen Überstunden?", "Ansprüche verjähren nach drei Jahren. Viele Verträge enthalten aber kürzere Ausschlussfristen von oft drei Monaten. Prüfen Sie Ihren Vertrag und machen Sie Ansprüche rechtzeitig schriftlich geltend."),
        ("Sind Überstundenzuschläge 2026 steuerfrei?", "Nein. Eine allgemeine Steuerbefreiung wurde angekündigt, gilt aber bis Dezember 2026 nicht. Steuerfrei können nur Zuschläge für Sonntags-, Feiertags- und Nachtarbeit sein."),
    ])
    script = """(function(){
  const W = 52/12, ML = 13.90;
  const hm = x => { const v = Math.round(Math.abs(x) * 60); return (x < 0 ? '−' : '') + Math.floor(v/60) + ' Std. ' + String(v%60).padStart(2,'0') + ' Min.'; };
  function calc(){
    const soll = FR.num(FR.$('soll').value), ist = FR.num(FR.$('ist').value), wo = FR.num(FR.$('wochen').value);
    const g = FR.num(FR.$('gehalt').value), z = FR.num(FR.$('zuschlag').value) || 0;
    const tage = Math.min(7, Math.max(1, Math.round(FR.num(FR.$('tage').value) || 5)));
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-lohn','r-ohne','r-mit','r-frei'];
    if (!(soll > 0) || !(ist >= 0) || !(wo > 0)) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte Soll- und Ist-Stunden sowie den Zeitraum eingeben.'; return; }
    const ue = (ist - soll) * wo;
    FR.$('r-main').innerHTML = hm(ue) + ' <small>' + (ue >= 0 ? 'Überstunden' : 'Minusstunden') + '</small>';
    const lohn = g > 0 ? g / (soll * W) : NaN;
    FR.$('r-lohn').textContent = g > 0 ? FR.eur(lohn) : '–';
    const pos = Math.max(0, ue);
    FR.$('r-ohne').textContent = g > 0 ? FR.eur(pos * lohn) : '–';
    FR.$('r-mit').textContent = g > 0 ? FR.eur(pos * lohn * (1 + z/100)) + ' (' + FR.fmt(z, z % 1 ? 1 : 0) + ' %)' : '–';
    FR.$('r-frei').textContent = FR.fmt(pos / (soll / tage), 2) + ' freie Tage';
    if (ue < 0) err.textContent = 'Sie haben weniger als vereinbart gearbeitet. Ob Minusstunden nachgearbeitet oder verrechnet werden, regelt Ihr Vertrag.';
    else if (g > 0 && lohn < ML) err.textContent = 'Hinweis: Der Stundenlohn liegt unter dem Mindestlohn von 13,90 € (2026).';
    else if (ist / tage > 10) err.textContent = 'Hinweis: Mehr als 10 Stunden pro Arbeitstag sind nach dem Arbeitszeitgesetz in der Regel nicht erlaubt.';
  }
  FR.live(['soll','ist','wochen','gehalt','zuschlag','tage'], calc);
})();"""
    write("ueberstundenrechner",
          "Überstundenrechner: Überstunden & Vergütung berechnen – flottrechner.de",
          "Überstunden berechnen: Soll- und Ist-Stunden eingeben und sehen, was die Mehrarbeit mit oder ohne Zuschlag oder als Freizeitausgleich wert ist.",
          body, script)

# ---------- Zinseszinsrechner ----------
@page("zinseszinsrechner")
def zinseszins():
    body = """  <h1>Zinseszinsrechner</h1>
  <p class="lead">Berechnen Sie, wie Ihr Geld mit Zins und Zinseszins wächst – mit Startkapital, monatlicher Sparrate, jährlicher oder monatlicher Verzinsung und optional der Inflation.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="k0">Startkapital</label><div class="unit"><input id="k0" type="text" inputmode="decimal" value="10000"><em>€</em></div></div>
      <div><label for="rate">Monatliche Sparrate <span class="hint">(optional)</span></label><div class="unit"><input id="rate" type="text" inputmode="decimal" value="100"><em>€</em></div></div>
      <div><label for="zins">Zinssatz pro Jahr</label><div class="unit"><input id="zins" type="text" inputmode="decimal" value="5"><em>%</em></div></div>
      <div><label for="jahre">Laufzeit</label><div class="unit"><input id="jahre" type="text" inputmode="numeric" value="20"><em>Jahre</em></div></div>
      <div>
        <label for="intervall">Zinsgutschrift</label>
        <select id="intervall"><option value="j">jährlich</option><option value="m">monatlich</option></select>
      </div>
      <div><label for="infl">Inflation pro Jahr <span class="hint">(optional)</span></label><div class="unit"><input id="infl" type="text" inputmode="decimal" placeholder="z. B. 2"><em>%</em></div></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Eingezahlt</dt><dd id="r-ein">–</dd></div>
        <div><dt>Zinsen insgesamt</dt><dd id="r-zins">–</dd></div>
        <div><dt>davon Zinseszins</dt><dd id="r-zz">–</dd></div>
        <div><dt>Kaufkraft heute</dt><dd id="r-real">–</dd></div>
      </dl>
    </div>
    <details class="splits"><summary>Entwicklung Jahr für Jahr</summary>
      <table><thead><tr><th>Jahr</th><th>Eingezahlt</th><th>Zinsen im Jahr</th><th>Kapital</th></tr></thead><tbody id="plan"></tbody></table>
    </details>
    <div class="err" id="err"></div>
  </section>

  <h2 id="rechenweg">So wird gerechnet</h2>
  <p>Ohne Sparrate gilt die klassische Zinseszinsformel: Endkapital = Startkapital × (1 + Zinssatz)<sup>Jahre</sup>. 10.000 € wachsen bei 5 % in 10 Jahren auf 16.288,95 € und in 20 Jahren auf 26.532,98 €. Mit einfachen Zinsen ohne Zinseszins wären es nach 20 Jahren nur 20.000 €. Die Differenz von 6.532,98 € entsteht allein dadurch, dass auch die Zinsen wieder Zinsen bringen.</p>
  <p>Mit Sparrate rechnet der Rechner Monat für Monat: Die Rate wird jeweils zu Monatsbeginn eingezahlt und ab dann verzinst. Bei jährlicher Zinsgutschrift werden die Zinsen innerhalb des Jahres linear berechnet und am Jahresende gutgeschrieben – so machen es die meisten Banken bei Sparkonten. Bei monatlicher Gutschrift werden sie jeden Monat dem Kapital zugeschlagen und sofort mitverzinst. Beispiel: 10.000 € Startkapital, 100 € im Monat, 5 % Zinsen, 20 Jahre. Eingezahlt werden 34.000 €, das Endkapital beträgt 67.286,77 € bei jährlicher und 68.401,03 € bei monatlicher Gutschrift.</p>

  <h2>Warum der Zinseszins so stark wirkt</h2>
  <p>Beim Zinseszins wächst das Kapital nicht gleichmäßig, sondern immer schneller. In den ersten Jahren ist der Effekt kaum zu sehen, später überholen die Zinsen die eigenen Einzahlungen. Deshalb sind zwei Stellschrauben entscheidend: die Zeit und der Zinssatz. Wer zehn Jahre früher anfängt, hat oft mehr am Ende als jemand, der später doppelt so viel spart. Öffnen Sie unter dem Ergebnis die Tabelle „Entwicklung Jahr für Jahr“, um zu sehen, wie die jährlichen Zinsen wachsen.</p>

  <h2>Die 72er-Regel</h2>
  <p>Wie lange dauert es, bis sich ein Betrag verdoppelt? Eine bewährte Faustregel: 72 geteilt durch den Zinssatz ergibt ungefähr die Zahl der Jahre. Bei 5 % verdoppelt sich das Geld in rund 14,4 Jahren, bei 7 % in etwa 10 Jahren, bei 2 % erst nach 36 Jahren. Die Regel ist für Zinssätze zwischen etwa 2 und 10 % recht genau.</p>
  <table>
    <thead><tr><th>Zinssatz</th><th>Verdopplung nach etwa</th></tr></thead>
    <tbody>
      <tr><td>2 %</td><td>36 Jahren</td></tr>
      <tr><td>4 %</td><td>18 Jahren</td></tr>
      <tr><td>6 %</td><td>12 Jahren</td></tr>
      <tr><td>8 %</td><td>9 Jahren</td></tr>
    </tbody>
  </table>

  <h2>Inflation: Was ist das Geld später wert?</h2>
  <p>Ein hohes Endkapital sagt wenig, wenn die Preise in der Zwischenzeit ebenfalls steigen. Tragen Sie eine erwartete Inflationsrate ein, zeigt der Rechner unter „Kaufkraft heute“, was das Endkapital in heutigem Geld wert wäre. Bei 2 % Inflation entsprechen 67.286,77 € in 20 Jahren einer heutigen Kaufkraft von rund 45.300 €. Liegt der Zins unter der Inflation, verliert das Ersparte real an Wert, obwohl der Kontostand wächst.</p>

  <h2>Zinsen und Steuern</h2>
  <p>Zinsen und andere Kapitalerträge unterliegen in Deutschland der Abgeltungsteuer von 25 % zuzüglich Solidaritätszuschlag und gegebenenfalls Kirchensteuer. Steuerfrei bleiben Kapitalerträge bis zum Sparer-Pauschbetrag von 1.000 € im Jahr, bei Zusammenveranlagung 2.000 €. Damit der Betrag automatisch berücksichtigt wird, erteilen Sie Ihrer Bank einen Freistellungsauftrag. Der Rechner zeigt Werte vor Steuern.</p>

  <h2>Sparkonto, Festgeld oder ETF?</h2>
  <p>Bei Tagesgeld und Festgeld steht der Zinssatz fest oder ändert sich nur, wenn die Bank ihn anpasst; die Einlagen sind in der EU bis 100.000 € pro Kunde und Bank gesetzlich gesichert. Bei Aktien und ETFs gibt es keinen festen Zins: Die Rendite schwankt von Jahr zu Jahr und kann auch negativ sein. Wer einen ETF-Sparplan mit einer erwarteten Durchschnittsrendite durchrechnet, sollte das Ergebnis deshalb als mögliches Szenario verstehen, nicht als Zusage.</p>
  <p class="note">Der Rechner dient der Orientierung und ist keine Anlageberatung. Vergangene Renditen sind kein verlässlicher Hinweis auf künftige Erträge.</p>

  """ + faq([
        ("Wie berechne ich den Zinseszins?", "Endkapital = Startkapital × (1 + Zinssatz)^Jahre. 5.000 € bei 3 % über 10 Jahre ergeben 5.000 × 1,03^10 = 6.719,58 €. Mit monatlicher Sparrate rechnet der Rechner jeden Monat einzeln."),
        ("Was ist der Unterschied zwischen Zins und Zinseszins?", "Einfache Zinsen werden nur auf das ursprüngliche Kapital gezahlt. Beim Zinseszins werden auch die bereits gutgeschriebenen Zinsen verzinst, dadurch wächst das Kapital immer schneller."),
        ("Ist monatliche oder jährliche Verzinsung besser?", "Bei gleichem Zinssatz bringt die monatliche Gutschrift etwas mehr, weil die Zinsen früher mitverzinst werden. Bei 5 % entspricht sie einem effektiven Jahreszins von rund 5,12 %."),
        ("Wie lange dauert es, bis sich mein Geld verdoppelt?", "Faustregel: 72 geteilt durch den Zinssatz. Bei 4 % sind es etwa 18 Jahre, bei 6 % etwa 12 Jahre."),
        ("Muss ich Zinsen versteuern?", "Ja, oberhalb des Sparer-Pauschbetrags von 1.000 € (Paare 2.000 €) im Jahr fällt die Abgeltungsteuer von 25 % plus Solidaritätszuschlag und gegebenenfalls Kirchensteuer an."),
    ])
    script = """(function(){
  function calc(){
    const k0 = FR.num(FR.$('k0').value) || 0, s = FR.num(FR.$('rate').value) || 0;
    const p = FR.num(FR.$('zins').value), n = Math.round(FR.num(FR.$('jahre').value)), inf = FR.num(FR.$('infl').value);
    const monat = FR.$('intervall').value === 'm';
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-ein','r-zins','r-zz','r-real'];
    if (k0 < 0 || s < 0 || !(k0 + s > 0) || !Number.isFinite(p) || p < -10 || p > 50 || !(n >= 1 && n <= 100)) {
      ids.forEach(i => FR.$(i).textContent = '–'); FR.$('plan').innerHTML = '';
      err.textContent = 'Bitte Startkapital oder Sparrate, einen Zinssatz und eine Laufzeit von 1 bis 100 Jahren eingeben.'; return;
    }
    const r = p / 100; let b = k0, pend = 0, ein = k0, einfach = 0, zinsJahr = 0; const rows = [];
    for (let m = 1; m <= n * 12; m++) {
      b += s; ein += s;
      const z = b * r / 12; zinsJahr += z;
      einfach += k0 * r / 12 + (ein - k0) * r / 12;
      if (monat) b += z; else { pend += z; if (m % 12 === 0) { b += pend; pend = 0; } }
      if (m % 12 === 0) { rows.push([m / 12, ein, zinsJahr, b]); zinsJahr = 0; }
    }
    const zinsen = b - ein;
    FR.$('r-main').innerHTML = FR.eur(b) + ' <small>Endkapital</small>';
    FR.$('r-ein').textContent = FR.eur(ein);
    FR.$('r-zins').textContent = FR.eur(zinsen);
    FR.$('r-zz').textContent = FR.eur(Math.max(0, zinsen - einfach));
    FR.$('r-real').textContent = inf > 0 ? FR.eur(b / Math.pow(1 + inf / 100, n)) + ' bei ' + FR.fmt(inf, inf % 1 ? 1 : 0) + ' % Inflation' : '–';
    FR.$('plan').innerHTML = rows.map(([j, e, z, k]) => `<tr><td>${j}</td><td>${FR.eur(e)}</td><td>${FR.eur(z)}</td><td>${FR.eur(k)}</td></tr>`).join('');
    if (p > 12) err.textContent = 'Hinweis: Ein dauerhaft so hoher Zinssatz ist unrealistisch. Rechnen Sie lieber mehrere Szenarien.';
  }
  FR.live(['k0','rate','zins','jahre','intervall','infl'], calc);
})();"""
    write("zinseszinsrechner",
          "Zinseszinsrechner mit Sparrate & Inflation – flottrechner.de",
          "Zinseszins berechnen: Startkapital, monatliche Sparrate, Zinssatz und Laufzeit eingeben – mit jährlicher oder monatlicher Verzinsung, Inflation und Tabelle.",
          body, script)

# ---------- Kreditrechner ----------
@page("kreditrechner")
def kredit():
    body = """  <h1>Kreditrechner</h1>
  <p class="lead">Berechnen Sie die Monatsrate, die Gesamtkosten und den Tilgungsplan Ihres Ratenkredits – oder wie lange die Rückzahlung bei einer bestimmten Rate dauert.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Was möchten Sie berechnen?">
      <button type="button" id="m-rate" aria-pressed="true">Monatsrate</button>
      <button type="button" id="m-dauer" aria-pressed="false">Laufzeit</button>
    </div>
    <div class="grid">
      <div><label for="betrag">Kreditbetrag</label><div class="unit"><input id="betrag" type="text" inputmode="decimal" value="10000"><em>€</em></div></div>
      <div><label for="zins">Sollzins pro Jahr</label><div class="unit"><input id="zins" type="text" inputmode="decimal" value="6,5"><em>%</em></div></div>
      <div id="f-lz"><label for="lz">Laufzeit</label><div class="unit"><input id="lz" type="text" inputmode="numeric" value="60"><em>Monate</em></div></div>
      <div id="f-mr" hidden><label for="mr">Monatsrate</label><div class="unit"><input id="mr" type="text" inputmode="decimal" value="250"><em>€</em></div></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt id="d-x">Laufzeit</dt><dd id="r-x">–</dd></div>
        <div><dt>Zinskosten gesamt</dt><dd id="r-zins">–</dd></div>
        <div><dt>Rückzahlung gesamt</dt><dd id="r-ges">–</dd></div>
        <div><dt>Effektiver Jahreszins <span class="hint">(ohne Gebühren)</span></dt><dd id="r-eff">–</dd></div>
      </dl>
    </div>
    <details class="splits"><summary>Tilgungsplan nach Jahren</summary>
      <table><thead><tr><th>Jahr</th><th>Zinsen</th><th>Tilgung</th><th>Restschuld</th></tr></thead><tbody id="plan"></tbody></table>
    </details>
    <div class="err" id="err"></div>
  </section>

  <h2 id="rechenweg">So wird gerechnet</h2>
  <p>Ratenkredite werden fast immer als Annuitätendarlehen vergeben: Die Monatsrate bleibt über die ganze Laufzeit gleich. Sie berechnet sich als Rate = Kreditbetrag × i ÷ (1 − (1 + i)<sup>−n</sup>), wobei i der monatliche Zinssatz (Sollzins ÷ 12) und n die Zahl der Monate ist. Jede Rate besteht aus einem Zinsanteil und einem Tilgungsanteil. Am Anfang sind die Zinsen hoch, weil noch viel Schuld offen ist; mit jeder Rate sinkt die Restschuld, der Zinsanteil wird kleiner und die Tilgung größer.</p>
  <p>Beispiel: 10.000 € zu 6,5 % Sollzins über 60 Monate ergeben eine Monatsrate von 195,66 €. Insgesamt zahlen Sie 11.739,69 € zurück, die Zinskosten betragen also 1.739,69 €. Im Modus „Laufzeit“ geben Sie stattdessen die gewünschte Monatsrate ein und sehen, wie viele Monate die Rückzahlung dauert.</p>

  <h2>Sollzins und effektiver Jahreszins</h2>
  <p>Der Sollzins ist der vereinbarte Zinssatz, mit dem die Zinsen auf die Restschuld berechnet werden. Der effektive Jahreszins berücksichtigt zusätzlich, dass die Zinsen monatlich anfallen, und je nach Kredit weitere Kosten wie Bearbeitungsgebühren. Er ist deshalb die richtige Zahl für den Vergleich verschiedener Angebote. Anbieter müssen ihn gegenüber Verbrauchern angeben (§ 6 Preisangabenverordnung). Ohne Gebühren liegt er nur wenig über dem Sollzins: 6,5 % Sollzins entsprechen bei monatlicher Zahlung einem effektiven Jahreszins von rund 6,70 %.</p>

  <h2>Was eine längere Laufzeit kostet</h2>
  <p>Eine längere Laufzeit senkt die Monatsrate, erhöht aber die Zinskosten. Die folgende Tabelle zeigt das für 10.000 € bei 6,5 % Sollzins:</p>
  <table>
    <thead><tr><th>Laufzeit</th><th>Monatsrate</th><th>Zinskosten</th></tr></thead>
    <tbody id="tabelle"></tbody>
  </table>
  <p>Wählen Sie die Rate so, dass sie auch bei unerwarteten Ausgaben noch bezahlbar bleibt. Eine Faustregel vieler Verbraucherberater: Alle Kreditraten zusammen sollten nur einen kleinen Teil des frei verfügbaren Einkommens ausmachen, nachdem Miete und Lebenshaltung bezahlt sind.</p>

  <h2>Ihre Rechte als Kreditnehmer</h2>
  <ul>
    <li><strong>Widerruf:</strong> Einen Verbraucherkredit können Sie in der Regel innerhalb von 14 Tagen ohne Angabe von Gründen widerrufen (§ 495 BGB).</li>
    <li><strong>Vorzeitige Rückzahlung:</strong> Sie dürfen einen Verbraucherkredit jederzeit ganz oder teilweise vorzeitig zurückzahlen (§ 500 BGB). Die Bank darf dafür eine Vorfälligkeitsentschädigung verlangen, die bei Ratenkrediten auf 1 % des vorzeitig zurückgezahlten Betrags begrenzt ist, bei weniger als einem Jahr Restlaufzeit auf 0,5 % (§ 502 BGB).</li>
    <li><strong>Restschuldversicherung:</strong> Sie ist freiwillig und verteuert den Kredit oft deutlich. Prüfen Sie, ob Sie sie wirklich brauchen.</li>
  </ul>

  <h2>Tipps für einen günstigen Kredit</h2>
  <p>Vergleichen Sie mehrere Angebote anhand des effektiven Jahreszinses. Achten Sie darauf, ob der beworbene Zins für alle gilt oder nur bei bester Bonität – viele Anzeigen nennen einen „Ab“-Zins oder ein repräsentatives Beispiel. Fragen Sie bei Banken ausdrücklich nach einer Konditionsanfrage; sie wird bei der SCHUFA anders behandelt als eine Kreditanfrage und beeinflusst die Bonität nicht. Ein kürzerer Kredit mit höherer Rate spart Zinsen, wenn die Rate sicher bezahlbar ist.</p>
  <p class="note">Der Rechner zeigt eine vereinfachte Berechnung ohne Gebühren und Versicherungen und ersetzt kein verbindliches Angebot. Maßgeblich sind die Angaben im Kreditvertrag.</p>

  """ + faq([
        ("Wie berechne ich die monatliche Rate eines Kredits?", "Mit der Annuitätenformel: Rate = Kreditbetrag × i ÷ (1 − (1 + i)^−n), i = Sollzins ÷ 12, n = Monate. Für 10.000 € bei 6,5 % über 60 Monate sind das 195,66 €."),
        ("Was kostet ein Kredit über 20.000 €?", "Bei 5,9 % Sollzins und 84 Monaten Laufzeit beträgt die Rate 291,21 €, die Zinskosten liegen bei 4.461,91 €. Mit Ihren Werten rechnet der Rechner oben."),
        ("Was ist der Unterschied zwischen Sollzins und Effektivzins?", "Der Sollzins ist der vereinbarte Zinssatz. Der effektive Jahreszins berücksichtigt zusätzlich die monatliche Zahlungsweise und Kosten wie Gebühren und ist deshalb besser für Vergleiche geeignet."),
        ("Kann ich einen Kredit vorzeitig zurückzahlen?", "Ja, Verbraucherkredite dürfen jederzeit vorzeitig zurückgezahlt werden. Die Bank kann eine Vorfälligkeitsentschädigung von höchstens 1 % (bei unter einem Jahr Restlaufzeit 0,5 %) verlangen."),
        ("Wie lange dauert die Rückzahlung bei einer festen Rate?", "Wählen Sie den Modus „Laufzeit“ und tragen Sie Ihre Wunschrate ein. Liegt die Rate unter den monatlichen Zinsen, wird der Kredit nie getilgt – der Rechner weist dann darauf hin."),
    ])
    script = """(function(){
  let modus = 'rate';
  const annu = (P, i, n) => i === 0 ? P / n : P * i / (1 - Math.pow(1 + i, -n));
  function setModus(m){
    modus = m;
    FR.$('m-rate').setAttribute('aria-pressed', m === 'rate');
    FR.$('m-dauer').setAttribute('aria-pressed', m === 'dauer');
    FR.$('f-lz').hidden = m !== 'rate'; FR.$('f-mr').hidden = m !== 'dauer';
    FR.$('d-x').textContent = m === 'rate' ? 'Laufzeit' : 'Monatsrate';
    calc();
  }
  const dauer = n => { const j = Math.floor(n / 12), m = n % 12; return (j ? j + (j === 1 ? ' Jahr' : ' Jahre') : '') + (j && m ? ' ' : '') + (m ? m + (m === 1 ? ' Monat' : ' Monate') : ''); };
  function calc(){
    const P = FR.num(FR.$('betrag').value), p = FR.num(FR.$('zins').value), i = p / 1200;
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-x','r-zins','r-ges','r-eff'];
    const stop = t => { ids.forEach(x => FR.$(x).textContent = '–'); FR.$('plan').innerHTML = ''; err.textContent = t; };
    if (!(P > 0) || !(p >= 0) || p > 30) return stop('Bitte einen Kreditbetrag und einen Sollzins zwischen 0 und 30 % eingeben.');
    let rate, n;
    if (modus === 'rate') {
      n = Math.round(FR.num(FR.$('lz').value));
      if (!(n >= 1 && n <= 480)) return stop('Bitte eine Laufzeit von 1 bis 480 Monaten eingeben.');
      rate = annu(P, i, n);
    } else {
      rate = FR.num(FR.$('mr').value);
      if (!(rate > 0)) return stop('Bitte eine Monatsrate eingeben.');
      if (rate <= P * i) return stop('Die Rate deckt nicht einmal die monatlichen Zinsen von ' + FR.eur(P * i) + ' – der Kredit würde nie getilgt.');
    }
    let rest = P, zinsen = 0, m = 0, jz = 0, jt = 0; const rows = [];
    while (rest > 0.005 && m < 1200) {
      m++; const z = rest * i; let t = rate - z;
      if (t > rest) t = rest;
      rest -= t; zinsen += z; jz += z; jt += t;
      if (m % 12 === 0 || rest <= 0.005) { rows.push([Math.ceil(m / 12), jz, jt, Math.max(0, rest)]); jz = 0; jt = 0; }
    }
    if (modus === 'dauer') n = m;
    const letzte = P + zinsen - rate * (n - 1);
    FR.$('r-main').innerHTML = modus === 'rate' ? FR.eur(rate) + ' <small>pro Monat</small>' : dauer(n) + ' <small>Laufzeit</small>';
    FR.$('r-x').textContent = modus === 'rate' ? dauer(n) + ' (' + n + ' Raten)' : FR.eur(rate) + (Math.abs(letzte - rate) > 0.01 ? ' · letzte Rate ' + FR.eur(letzte) : '');
    FR.$('r-zins').textContent = FR.eur(zinsen);
    FR.$('r-ges').textContent = FR.eur(P + zinsen);
    FR.$('r-eff').textContent = FR.fmt((Math.pow(1 + i, 12) - 1) * 100) + ' %';
    FR.$('plan').innerHTML = rows.map(([j, z, t, r]) => `<tr><td>${j}</td><td>${FR.eur(z)}</td><td>${FR.eur(t)}</td><td>${FR.eur(r)}</td></tr>`).join('');
  }
  FR.$('m-rate').onclick = () => setModus('rate');
  FR.$('m-dauer').onclick = () => setModus('dauer');
  FR.live(['betrag','zins','lz','mr'], calc);
  FR.$('tabelle').innerHTML = [24,36,48,60,72,84,120].map(n => { const r = annu(10000, 0.065/12, n); return `<tr><td>${n} Monate</td><td>${FR.eur(r)}</td><td>${FR.eur(r*n - 10000)}</td></tr>`; }).join('');
})();"""
    write("kreditrechner",
          "Kreditrechner: Monatsrate, Zinsen & Tilgungsplan – flottrechner.de",
          "Kredit berechnen: Monatsrate, Zinskosten, effektiven Jahreszins und Tilgungsplan für Ihren Ratenkredit ermitteln – oder die Laufzeit bei fester Rate.",
          body, script)

# ---------- ETF-Sparplan-Rechner ----------
@page("etf-sparplan-rechner")
def etf():
    body = """  <h1>ETF-Sparplan-Rechner</h1>
  <p class="lead">Berechnen Sie, was aus einem ETF-Sparplan werden kann – mit Sparrate, erwarteter Rendite, Fondskosten (TER), jährlicher Erhöhung und einer Schätzung der Steuer beim Verkauf.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="rate">Monatliche Sparrate</label><div class="unit"><input id="rate" type="text" inputmode="decimal" value="200"><em>€</em></div></div>
      <div><label for="k0">Einmalbetrag zu Beginn <span class="hint">(optional)</span></label><div class="unit"><input id="k0" type="text" inputmode="decimal" value="0"><em>€</em></div></div>
      <div><label for="rendite">Erwartete Rendite pro Jahr</label><div class="unit"><input id="rendite" type="text" inputmode="decimal" value="7"><em>%</em></div></div>
      <div><label for="jahre">Laufzeit</label><div class="unit"><input id="jahre" type="text" inputmode="numeric" value="25"><em>Jahre</em></div></div>
      <div><label for="ter">Laufende Kosten (TER)</label><div class="unit"><input id="ter" type="text" inputmode="decimal" value="0,2"><em>%</em></div></div>
      <div><label for="dyn">Sparrate jährlich erhöhen <span class="hint">(optional)</span></label><div class="unit"><input id="dyn" type="text" inputmode="decimal" value="0"><em>%</em></div></div>
    </div>
    <label class="check"><input id="steuer" type="checkbox" checked> Steuer beim Verkauf schätzen (Aktien-ETF, ohne Kirchensteuer)</label>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Eingezahlt</dt><dd id="r-ein">–</dd></div>
        <div><dt>Wertzuwachs</dt><dd id="r-gew">–</dd></div>
        <div><dt>Steuer beim Verkauf (geschätzt)</dt><dd id="r-st">–</dd></div>
        <div><dt>Nach Steuern</dt><dd id="r-netto">–</dd></div>
        <div><dt>Kosten der TER über die Laufzeit</dt><dd id="r-ter">–</dd></div>
      </dl>
    </div>
    <details class="splits"><summary>Entwicklung Jahr für Jahr</summary>
      <table><thead><tr><th>Jahr</th><th>Sparrate</th><th>Eingezahlt</th><th>Depotwert</th></tr></thead><tbody id="plan"></tbody></table>
    </details>
    <div class="err" id="err"></div>
  </section>

  <h2 id="rechenweg">So wird gerechnet</h2>
  <p>Der Rechner geht Monat für Monat vor: Die Sparrate wird zu Monatsbeginn angelegt, danach wächst das ganze Depot um die monatliche Rendite. Die Jahresrendite wird dafür in einen gleichwertigen Monatswert umgerechnet, nachdem die laufenden Kosten (TER) abgezogen wurden. Eine jährliche Erhöhung der Sparrate wird jeweils zum Beginn eines neuen Jahres wirksam.</p>
  <p>Beispiel: 200 € im Monat über 25 Jahre, 7 % Rendite und 0,2 % TER. Eingezahlt werden 60.000 €, der Depotwert vor Steuern liegt bei rund 152.888 €. Würden Sie alles auf einmal verkaufen, fielen nach dieser Schätzung etwa 16.886 € Steuern an; übrig blieben rund 136.002 €.</p>

  <h2>Rendite ist eine Annahme, kein Versprechen</h2>
  <p>Anders als beim Sparbuch gibt es beim ETF keinen festen Zins. Die Kurse schwanken, einzelne Jahre können deutlich im Minus liegen, und niemand kennt die Rendite der nächsten Jahrzehnte. Viele Rechnungen verwenden für breit gestreute Aktien-ETFs Annahmen zwischen 5 und 7 % pro Jahr. Rechnen Sie am besten mehrere Szenarien durch, zum Beispiel mit 4 %, 6 % und 8 %, und planen Sie mit dem vorsichtigen Wert. Je länger der Anlagezeitraum, desto eher gleichen sich schwache und starke Jahre aus – eine Garantie ist das nicht.</p>

  <h2>Was die Kosten ausmachen</h2>
  <p>Die TER (Total Expense Ratio) sind die laufenden Kosten eines Fonds pro Jahr. Sie werden laufend aus dem Fondsvermögen entnommen und wirken deshalb wie eine geringere Rendite. Über lange Zeit summiert sich das: Im Beispiel oben kosten 0,2 % TER rund 4.600 € Endvermögen, ein Fonds mit 1,0 % Kosten schon über 21.000 €. Der Rechner zeigt diesen Unterschied unter „Kosten der TER über die Laufzeit“. Hinzu kommen je nach Depot Gebühren für die Sparplanausführung, die hier nicht berücksichtigt sind.</p>

  <h2>Wie ETF-Gewinne besteuert werden</h2>
  <ul>
    <li><strong>Abgeltungsteuer:</strong> Auf Kapitalerträge fallen 25 % Steuer plus 5,5 % Solidaritätszuschlag darauf an, zusammen 26,375 %, gegebenenfalls zuzüglich Kirchensteuer.</li>
    <li><strong>Teilfreistellung:</strong> Bei Aktien-ETFs, die überwiegend in Aktien investieren, bleiben 30 % der Erträge steuerfrei (§ 20 Investmentsteuergesetz). Der Rechner setzt diese 30 % an.</li>
    <li><strong>Sparer-Pauschbetrag:</strong> Kapitalerträge bis 1.000 € im Jahr (Paare 2.000 €) sind steuerfrei. Der Rechner zieht den Betrag einmal im Verkaufsjahr ab.</li>
    <li><strong>Vorabpauschale:</strong> Bei thesaurierenden ETFs wird jedes Jahr ein Teil der Wertsteigerung vorab besteuert. Grundlage ist der Basiszins, der für 2026 bei 3,20 % liegt. Diese Steuer wird beim Verkauf angerechnet, sodass sich die Gesamtsteuer kaum ändert – sie wird nur früher fällig. Der Rechner fasst alles vereinfacht zum Verkaufszeitpunkt zusammen.</li>
  </ul>
  <p>Wer nicht alles auf einmal verkauft, sondern über mehrere Jahre entnimmt, kann den Sparer-Pauschbetrag mehrmals nutzen und zahlt dadurch oft weniger Steuern als hier geschätzt.</p>

  <h2>Tipps für den Sparplan</h2>
  <p>Wichtiger als der perfekte Startzeitpunkt ist, überhaupt anzufangen und dabeizubleiben. Wer regelmäßig den gleichen Betrag investiert, kauft bei niedrigen Kursen automatisch mehr Anteile (Durchschnittskosteneffekt). Eine jährliche Erhöhung der Sparrate – etwa mit jeder Gehaltserhöhung – wirkt über Jahrzehnte erstaunlich stark: Probieren Sie im Rechner einmal 3 % Dynamik aus. Behalten Sie außerdem einen Notgroschen auf dem Tagesgeldkonto, damit Sie in einem Kurstief nicht verkaufen müssen. Was Zinsen auf einem Sparkonto bringen, zeigt der <a href="../zinseszinsrechner/">Zinseszinsrechner</a>.</p>
  <p class="note">Der Rechner ist eine vereinfachte Modellrechnung und keine Anlageberatung. Wertentwicklungen der Vergangenheit sind kein verlässlicher Indikator für die Zukunft. Steuerliche Details hängen von Ihrer persönlichen Situation ab.</p>

  """ + faq([
        ("Wie viel bringt ein ETF-Sparplan mit 100 € im Monat?", "Bei 6 % Rendite und 0,2 % TER werden aus 100 € monatlich nach 20 Jahren rund 44.550 € vor Steuern, eingezahlt sind 24.000 €. Das Ergebnis hängt stark von der tatsächlichen Rendite ab."),
        ("Welche Rendite sollte ich ansetzen?", "Eine sichere Zahl gibt es nicht. Viele rechnen für breit gestreute Aktien-ETFs mit 5 bis 7 % pro Jahr. Planen Sie mit einem vorsichtigen Wert und rechnen Sie mehrere Szenarien."),
        ("Was ist die TER?", "Die Total Expense Ratio sind die laufenden Kosten eines Fonds in Prozent pro Jahr. Sie mindern die Rendite direkt. Viele große Index-ETFs kosten zwischen 0,1 und 0,3 %."),
        ("Wie werden ETF-Gewinne versteuert?", "Mit der Abgeltungsteuer von 25 % plus Solidaritätszuschlag. Bei Aktien-ETFs sind 30 % der Erträge durch die Teilfreistellung steuerfrei, und Erträge bis 1.000 € im Jahr bleiben durch den Sparer-Pauschbetrag steuerfrei."),
        ("Was ist die Vorabpauschale?", "Eine jährliche Mindestbesteuerung für thesaurierende Fonds auf Basis des Basiszinses (2026: 3,20 %). Sie wird beim späteren Verkauf angerechnet, sodass Sie nicht doppelt zahlen."),
    ])
    script = """(function(){
  const ST = 0.26375, TF = 0.30, PB = 1000;
  function run(k0, s, r, ter, n, dyn){
    const rm = Math.pow(1 + r - ter, 1/12) - 1; let b = k0, ein = k0, rate = s; const rows = [];
    for (let y = 1; y <= n; y++) {
      for (let m = 0; m < 12; m++) { b += rate; ein += rate; b *= 1 + rm; }
      rows.push([y, rate, ein, b]); rate *= 1 + dyn;
    }
    return {b, ein, rows};
  }
  function calc(){
    const s = FR.num(FR.$('rate').value) || 0, k0 = FR.num(FR.$('k0').value) || 0;
    const r = FR.num(FR.$('rendite').value), n = Math.round(FR.num(FR.$('jahre').value));
    const ter = FR.num(FR.$('ter').value) || 0, dyn = FR.num(FR.$('dyn').value) || 0;
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-ein','r-gew','r-st','r-netto','r-ter'];
    if (s < 0 || k0 < 0 || !(s + k0 > 0) || !Number.isFinite(r) || r < -20 || r > 30 || !(n >= 1 && n <= 70) || ter < 0 || ter > 5 || dyn < 0 || dyn > 20) {
      ids.forEach(i => FR.$(i).textContent = '–'); FR.$('plan').innerHTML = '';
      err.textContent = 'Bitte Sparrate oder Einmalbetrag, eine Rendite, eine Laufzeit von 1 bis 70 Jahren und Kosten von 0 bis 5 % eingeben.'; return;
    }
    const A = run(k0, s, r/100, ter/100, n, dyn/100), B = run(k0, s, r/100, 0, n, dyn/100);
    const gew = A.b - A.ein;
    const st = FR.$('steuer').checked ? Math.max(0, gew * (1 - TF) - PB) * ST : 0;
    FR.$('r-main').innerHTML = FR.eur(A.b) + ' <small>Depotwert vor Steuern</small>';
    FR.$('r-ein').textContent = FR.eur(A.ein);
    FR.$('r-gew').textContent = FR.eur(gew);
    FR.$('r-st').textContent = FR.$('steuer').checked ? FR.eur(st) : '–';
    FR.$('r-netto').textContent = FR.eur(A.b - st);
    FR.$('r-ter').textContent = FR.eur(Math.max(0, B.b - A.b));
    FR.$('plan').innerHTML = A.rows.map(([y, ra, e, w]) => `<tr><td>${y}</td><td>${FR.eur(ra)}</td><td>${FR.eur(e)}</td><td>${FR.eur(w)}</td></tr>`).join('');
    if (r > 10) err.textContent = 'Hinweis: Eine dauerhafte Rendite über 10 % pro Jahr ist sehr optimistisch. Rechnen Sie zusätzlich mit einem vorsichtigeren Wert.';
    else if (gew < 0) err.textContent = 'Bei dieser Annahme liegt der Depotwert unter den Einzahlungen.';
  }
  FR.live(['rate','k0','rendite','jahre','ter','dyn','steuer'], calc);
})();"""
    write("etf-sparplan-rechner",
          "ETF-Sparplan-Rechner mit Kosten & Steuern – flottrechner.de",
          "ETF-Sparplan berechnen: Sparrate, Rendite, Laufzeit und TER eingeben – mit jährlicher Erhöhung, Tabelle und geschätzter Steuer inklusive Teilfreistellung.",
          body, script)

# ---------- Zinsrechner ----------
@page("zinsrechner")
def zinsrechner():
    body = """  <h1>Zinsrechner: Zinsen berechnen</h1>
  <p class="lead">Berechnen Sie die Zinsen für einen Betrag, einen Zinssatz und eine Laufzeit in Tagen, Monaten oder Jahren – mit deutscher Zinsmethode oder taggenau.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="k">Kapital</label><div class="unit"><input id="k" type="text" inputmode="decimal" value="5000"><em>€</em></div></div>
      <div><label for="p">Zinssatz pro Jahr</label><div class="unit"><input id="p" type="text" inputmode="decimal" value="3"><em>%</em></div></div>
      <div><label for="t">Laufzeit</label><input id="t" type="text" inputmode="decimal" value="90"></div>
      <div>
        <label for="einheit">Einheit</label>
        <select id="einheit"><option value="tage">Tage</option><option value="monate">Monate</option><option value="jahre">Jahre</option></select>
      </div>
      <div id="f-methode">
        <label for="methode">Zinstage</label>
        <select id="methode"><option value="360">Deutsche Methode (30/360)</option><option value="365">Taggenau (act/365)</option></select>
      </div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Endbetrag</dt><dd id="r-end">–</dd></div>
        <div><dt>Zinsen pro Monat (Durchschnitt)</dt><dd id="r-monat">–</dd></div>
        <div><dt>Zum Vergleich mit Zinseszins</dt><dd id="r-zz">–</dd></div>
      </dl>
    </div>
    <div class="err" id="err"></div>
  </section>

  <h2 id="rechenweg">So wird gerechnet</h2>
  <p>Die Zinsformel lautet: Zinsen = Kapital × Zinssatz × Zeit. Der Zinssatz gilt immer für ein Jahr, deshalb wird die Zeit als Anteil eines Jahres eingesetzt. Für Tage heißt die Formel Zinsen = Kapital × Zinssatz × Tage ÷ (100 × 360), die sogenannte kaufmännische Zinsformel. Beispiel: 5.000 € zu 3 % für 90 Tage ergeben 5.000 × 3 × 90 ÷ 36.000 = 37,50 € Zinsen. Für ein ganzes Jahr wären es 150 €.</p>
  <p>Diese einfachen Zinsen werden nur auf das ursprüngliche Kapital berechnet. Werden die Zinsen dagegen gutgeschrieben und anschließend mitverzinst, entsteht der Zinseszins. Bei Laufzeiten bis zu einem Jahr ist der Unterschied klein, über viele Jahre wird er groß. Für langfristiges Sparen ist deshalb der <a href="../zinseszinsrechner/">Zinseszinsrechner</a> die bessere Wahl.</p>

  <h2>Welche Zinstage gelten?</h2>
  <p>Bei der deutschen oder kaufmännischen Methode (30/360) hat jeder Monat 30 Tage und das Jahr 360 Tage. Sie ist einfach im Kopf zu rechnen und wird bei vielen Sparprodukten und in der Schule verwendet. Die taggenaue Methode zählt die tatsächlichen Kalendertage und teilt durch 365. Für dieselben 90 Tage ergibt sie etwas weniger Zinsen: 5.000 € zu 3 % sind dann 36,99 €. Welche Methode gilt, steht in den Bedingungen Ihrer Bank. Bei Laufzeiten in Monaten oder Jahren spielt die Methode für diesen Rechner keine Rolle.</p>

  <h2>Die Formel umstellen</h2>
  <table>
    <thead><tr><th>Gesucht</th><th>Formel (Zeit in Jahren)</th><th>Beispiel</th></tr></thead>
    <tbody>
      <tr><td>Zinsen</td><td>K × p × t ÷ 100</td><td>5.000 € × 3 × 1 ÷ 100 = 150 €</td></tr>
      <tr><td>Kapital</td><td>Zinsen × 100 ÷ (p × t)</td><td>150 € × 100 ÷ 3 = 5.000 €</td></tr>
      <tr><td>Zinssatz</td><td>Zinsen × 100 ÷ (K × t)</td><td>150 € × 100 ÷ 5.000 € = 3 %</td></tr>
      <tr><td>Zeit</td><td>Zinsen × 100 ÷ (K × p)</td><td>150 € × 100 ÷ (5.000 € × 3) = 1 Jahr</td></tr>
    </tbody>
  </table>

  <h2>Beispiele aus dem Alltag</h2>
  <ul>
    <li><strong>Tagesgeld:</strong> 10.000 € zu 2,5 % für sechs Monate bringen 10.000 × 2,5 × 0,5 ÷ 100 = 125 € Zinsen vor Steuern.</li>
    <li><strong>Dispokredit:</strong> Wer sein Konto 30 Tage lang mit 1.000 € bei 12 % Dispozins überzieht, zahlt nach der 30/360-Methode 10 € Zinsen. Bei längerer Überziehung ist ein Ratenkredit meist günstiger, wie der <a href="../kreditrechner/">Kreditrechner</a> zeigt.</li>
    <li><strong>Festgeld:</strong> 20.000 € für zwei Jahre zu 3 % ergeben mit einfachen Zinsen 1.200 €. Werden die Zinsen nach dem ersten Jahr mitverzinst, sind es 1.218 €.</li>
  </ul>

  <h2>Verzugszinsen</h2>
  <p>Zahlt jemand eine fällige Rechnung nicht, können Verzugszinsen verlangt werden. Sie betragen für Verbraucher fünf Prozentpunkte über dem Basiszinssatz, bei Geschäften zwischen Unternehmen neun Prozentpunkte (§ 288 BGB). Der Basiszinssatz wird von der Deutschen Bundesbank jeweils zum 1. Januar und 1. Juli bekannt gegeben. Tragen Sie die Summe als Zinssatz ein und die Tage seit Verzugsbeginn als Laufzeit, dann zeigt der Rechner die Verzugszinsen.</p>
  <p class="note">Zinsen auf Guthaben sind oberhalb des Sparer-Pauschbetrags von 1.000 € (Paare 2.000 €) im Jahr steuerpflichtig. Der Rechner zeigt Werte vor Steuern.</p>

  """ + faq([
        ("Wie berechne ich Zinsen?", "Zinsen = Kapital × Zinssatz × Zeit ÷ 100, mit der Zeit in Jahren. 5.000 € zu 3 % für ein Jahr ergeben 150 €, für ein halbes Jahr 75 €."),
        ("Wie berechne ich Zinsen für Tage?", "Mit der kaufmännischen Formel: Kapital × Zinssatz × Tage ÷ 36.000. Für 90 Tage auf 5.000 € zu 3 % sind das 37,50 €."),
        ("Was ist der Unterschied zwischen Zins und Zinseszins?", "Einfache Zinsen werden nur auf das Anfangskapital gezahlt. Beim Zinseszins werden auch bereits gutgeschriebene Zinsen verzinst. Über mehrere Jahre bringt das deutlich mehr."),
        ("Wie hoch sind Verzugszinsen?", "Für Verbraucher fünf Prozentpunkte über dem Basiszinssatz, zwischen Unternehmen neun Prozentpunkte. Der Basiszinssatz wird halbjährlich von der Bundesbank veröffentlicht."),
        ("Warum hat das Zinsjahr 360 Tage?", "Die deutsche kaufmännische Methode rechnet jeden Monat mit 30 Tagen, das vereinfacht die Rechnung. Viele Banken rechnen inzwischen taggenau mit den tatsächlichen Kalendertagen."),
    ])
    script = """(function(){
  function calc(){
    const k = FR.num(FR.$('k').value), p = FR.num(FR.$('p').value), t = FR.num(FR.$('t').value), e = FR.$('einheit').value;
    FR.$('f-methode').hidden = e !== 'tage';
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-end','r-monat','r-zz'];
    if (!(k > 0) || !Number.isFinite(p) || p < 0 || p > 100 || !(t > 0)) { ids.forEach(i => FR.$(i).textContent = '–'); err.textContent = 'Bitte Kapital, Zinssatz und Laufzeit als positive Zahlen eingeben.'; return; }
    const jahre = e === 'jahre' ? t : e === 'monate' ? t / 12 : t / Number(FR.$('methode').value);
    if (jahre > 100) { ids.forEach(i => FR.$(i).textContent = '–'); err.textContent = 'Bitte eine Laufzeit bis 100 Jahre eingeben.'; return; }
    const z = k * p / 100 * jahre;
    FR.$('r-main').innerHTML = FR.eur(z) + ' <small>Zinsen</small>';
    FR.$('r-end').textContent = FR.eur(k + z);
    FR.$('r-monat').textContent = FR.eur(z / (jahre * 12));
    const zz = k * Math.pow(1 + p / 100, jahre) - k;
    FR.$('r-zz').textContent = FR.eur(zz) + (jahre > 1 ? ' (' + FR.eur(zz - z) + ' mehr)' : '');
  }
  FR.live(['k','p','t','einheit','methode'], calc);
})();"""
    write("zinsrechner",
          "Zinsrechner: Zinsen berechnen für Tage, Monate & Jahre – flottrechner.de",
          "Zinsen berechnen: Kapital, Zinssatz und Laufzeit eingeben – für Tage, Monate oder Jahre, mit 30/360 oder taggenau. Mit Formeln, Beispielen und Verzugszinsen.",
          body, script)

# ---------- Startseite, Sitemap, robots ----------
def home():
    tiles = "\n".join(f'    <a class="tool" href="{s}/"><b>{n}</b><span>{d}</span></a>' for s, n, d in TOOLS)
    html = open("index.html").read()
    html = re.sub(r'<div class="tools">.*?</div>\n</div></main>',
                  '<div class="tools">\n' + tiles + '\n  </div>\n</div></main>', html, flags=re.S)
    open("index.html", "w").write(html)

def fix_related(slug):
    p = f"{slug}/index.html"
    html = open(p).read()
    html = re.sub(r'<div class="related">.*?</div>', related_html(slug), html, flags=re.S)
    open(p, "w").write(html)

def sitemap():
    urls = [f"{SITE}/"] + [f"{SITE}/{s}/" for s, _, _ in TOOLS]
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>2026-12-25</lastmod></url>" for u in urls)
    open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n")
    open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

if __name__ == "__main__":
    for fn in PAGES.values():
        fn()
    for s in ("spritkostenrechner", "pace-rechner"):
        fix_related(s)
    home()
    sitemap()
    print("ok")
