# Erzeugt die Rechner-Seiten aus einer gemeinsamen Vorlage.
import os, re

SITE = "https://flottrechner.de"
STAND = "Stand: Dezember 2026. Alle Angaben ohne Gewähr."

TOOLS = [  # slug, Name, Kurzbeschreibung
    ("spritkostenrechner", "Spritkostenrechner", "Fahrtkosten für Benzin oder Diesel, auch pro Person"),
    ("pace-rechner", "Pace-Rechner", "Pace, Tempo und Zielzeit für Läufer"),
    ("mehrwertsteuerrechner", "Mehrwertsteuerrechner", "Netto, Brutto und MwSt. mit 19 % oder 7 %"),
    ("prozentrechner", "Prozentrechner", "Prozentwert, Grundwert, Prozentsatz und Veränderung"),
    ("arbeitszeitrechner", "Arbeitszeitrechner", "Arbeitsstunden mit Pausen berechnen"),
    ("stundenlohnrechner", "Stundenlohnrechner", "Vom Monatsgehalt zum Stundenlohn und zurück"),
    ("altersrechner", "Altersrechner", "Alter auf den Tag genau und Tage bis zum Geburtstag"),
    ("abfindungsrechner", "Abfindungsrechner", "Abfindung nach der Faustformel berechnen"),
]
NAME = {s: n for s, n, _ in TOOLS}

RELATED = {
    "spritkostenrechner": ["pace-rechner", "prozentrechner"],
    "pace-rechner": ["spritkostenrechner", "altersrechner"],
    "mehrwertsteuerrechner": ["prozentrechner", "stundenlohnrechner"],
    "prozentrechner": ["mehrwertsteuerrechner", "spritkostenrechner"],
    "arbeitszeitrechner": ["stundenlohnrechner", "abfindungsrechner"],
    "stundenlohnrechner": ["arbeitszeitrechner", "abfindungsrechner"],
    "altersrechner": ["pace-rechner", "arbeitszeitrechner"],
    "abfindungsrechner": ["stundenlohnrechner", "arbeitszeitrechner"],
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
  <p class="lead">Rechnen Sie Netto in Brutto um oder ziehen Sie die Mehrwertsteuer aus einem Bruttobetrag heraus – mit 19 % oder 7 %.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="tabs" role="group" aria-label="Richtung">
      <button type="button" id="m-netto" aria-pressed="true">Netto → Brutto</button>
      <button type="button" id="m-brutto" aria-pressed="false">Brutto → Netto</button>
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
    FR.$('l-betrag').textContent = m === 'netto' ? 'Nettobetrag' : 'Bruttobetrag';
    calc();
  }
  function calc(){
    const b = FR.num(FR.$('betrag').value), s = satz();
    const err = FR.$('err'); err.textContent = '';
    if (!(b >= 0) || !(s >= 0)) {
      ['r-main','r-netto','r-mwst','r-brutto'].forEach(id => FR.$(id).textContent = '–');
      err.textContent = 'Bitte einen Betrag und einen Steuersatz eingeben.'; return;
    }
    const netto = modus === 'netto' ? b : b / (1 + s/100);
    const brutto = modus === 'netto' ? b * (1 + s/100) : b;
    const mwst = brutto - netto;
    FR.$('r-main').innerHTML = (modus === 'netto' ? FR.eur(brutto) + ' <small>brutto</small>' : FR.eur(netto) + ' <small>netto</small>');
    FR.$('r-netto').textContent = FR.eur(netto);
    FR.$('r-mwst').textContent = FR.eur(mwst) + ' (' + FR.fmt(s, s % 1 ? 1 : 0) + ' %)';
    FR.$('r-brutto').textContent = FR.eur(brutto);
  }
  FR.$('m-netto').onclick = () => setModus('netto');
  FR.$('m-brutto').onclick = () => setModus('brutto');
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
  <p class="lead">Berechnen Sie Ihre Arbeitszeit aus Beginn, Ende und Pause – mit Hinweis auf die gesetzlichen Pausen und optional Ihrem Verdienst.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="beginn">Arbeitsbeginn</label><input id="beginn" type="time" value="08:00"></div>
      <div><label for="ende">Arbeitsende</label><input id="ende" type="time" value="16:45"></div>
      <div><label for="pause">Pause</label><div class="unit"><input id="pause" type="text" inputmode="numeric" value="45"><em>Min.</em></div></div>
      <div><label for="lohn">Stundenlohn <span class="hint">(optional)</span></label><div class="unit"><input id="lohn" type="text" inputmode="decimal" placeholder="z. B. 15,50"><em>€</em></div></div>
      <div><label for="tage">Arbeitstage pro Woche</label><input id="tage" type="number" min="1" max="7" step="1" value="5"></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Als Dezimalzahl</dt><dd id="r-dez">–</dd></div>
        <div><dt>Anwesenheit inkl. Pause</dt><dd id="r-anw">–</dd></div>
        <div><dt>Pro Woche</dt><dd id="r-woche">–</dd></div>
        <div><dt>Verdienst pro Tag</dt><dd id="r-lohn">–</dd></div>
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
  function min(t){ const [h,m] = String(t).split(':').map(Number); return (Number.isFinite(h) && Number.isFinite(m)) ? h*60+m : NaN; }
  const hm = x => Math.floor(x/60) + ' Std. ' + String(Math.round(x%60)).padStart(2,'0') + ' Min.';
  function calc(){
    const b = min(FR.$('beginn').value), e = min(FR.$('ende').value);
    const p = FR.num(FR.$('pause').value) || 0, lohn = FR.num(FR.$('lohn').value);
    const tage = Math.min(7, Math.max(1, Math.round(FR.num(FR.$('tage').value) || 5)));
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-dez','r-anw','r-woche','r-lohn'];
    if (!Number.isFinite(b) || !Number.isFinite(e)) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte Beginn und Ende eingeben.'; return; }
    let anw = e - b; if (anw <= 0) anw += 1440;
    const arbeit = anw - p;
    if (arbeit <= 0) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Die Pause ist länger als die Anwesenheit.'; return; }
    FR.$('r-main').innerHTML = hm(arbeit) + ' <small>Arbeitszeit</small>';
    FR.$('r-dez').textContent = FR.fmt(arbeit/60) + ' Std.';
    FR.$('r-anw').textContent = hm(anw);
    FR.$('r-woche').textContent = FR.fmt(arbeit*tage/60) + ' Std.';
    FR.$('r-lohn').textContent = lohn > 0 ? FR.eur(arbeit/60*lohn) : '–';
    const pflicht = arbeit > 540 ? 45 : arbeit > 360 ? 30 : 0;
    if (p < pflicht) err.textContent = `Hinweis: Bei dieser Arbeitszeit schreibt das Arbeitszeitgesetz mindestens ${pflicht} Minuten Pause vor.`;
    else if (arbeit > 600) err.textContent = 'Hinweis: Mehr als 10 Stunden Arbeit am Tag sind nach dem Arbeitszeitgesetz in der Regel nicht erlaubt.';
  }
  FR.live(['beginn','ende','pause','lohn','tage'], calc);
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
  <p class="lead">Berechnen Sie Ihr genaues Alter in Jahren, Monaten und Tagen – und wie lange es noch bis zum nächsten Geburtstag dauert.</p>

  <section class="card calc" aria-label="Rechner">
    <div class="grid">
      <div><label for="geb">Geburtsdatum</label><input id="geb" type="date" value="1990-05-15"></div>
      <div><label for="stichtag">Stichtag <span class="hint">(Standard: heute)</span></label><input id="stichtag" type="date"></div>
    </div>
    <div class="result" aria-live="polite">
      <div class="main" id="r-main">–</div>
      <dl>
        <div><dt>Alter in Tagen</dt><dd id="r-tage">–</dd></div>
        <div><dt>Alter in Wochen</dt><dd id="r-wochen">–</dd></div>
        <div><dt>Nächster Geburtstag</dt><dd id="r-next">–</dd></div>
        <div><dt>Geboren an einem</dt><dd id="r-wtag">–</dd></div>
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
  FR.$('stichtag').value = iso(new Date());
  function bday(y, g){ // Geburtstag im Jahr y (29.2. -> 1.3.)
    const m = g.getUTCMonth(), d = g.getUTCDate();
    return (m === 1 && d === 29 && dim(y,1) === 28) ? new Date(Date.UTC(y, 2, 1)) : new Date(Date.UTC(y, m, d));
  }
  function calc(){
    const g = parse(FR.$('geb').value), s = parse(FR.$('stichtag').value);
    const err = FR.$('err'); err.textContent = '';
    const ids = ['r-main','r-tage','r-wochen','r-next','r-wtag'];
    if (!g || !s) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Bitte ein gültiges Datum eingeben.'; return; }
    if (s < g) { ids.forEach(i => FR.$(i).textContent='–'); err.textContent='Der Stichtag liegt vor dem Geburtsdatum.'; return; }
    let y = s.getUTCFullYear() - g.getUTCFullYear(), mo = s.getUTCMonth() - g.getUTCMonth(), d = s.getUTCDate() - g.getUTCDate();
    if (d < 0) { mo--; let pm = s.getUTCMonth() - 1, py = s.getUTCFullYear(); if (pm < 0) { pm = 11; py--; } d += dim(py, pm); }
    if (mo < 0) { y--; mo += 12; }
    const tage = Math.round((s - g) / 864e5);
    FR.$('r-main').innerHTML = `${y} <small>Jahre</small> ${mo} <small>Monate</small> ${d} <small>Tage</small>`;
    FR.$('r-tage').textContent = tage.toLocaleString('de-DE');
    FR.$('r-wochen').textContent = Math.floor(tage/7).toLocaleString('de-DE') + ' Wochen, ' + (tage%7) + ' Tage';
    let nb = bday(s.getUTCFullYear(), g); if (nb < s) nb = bday(s.getUTCFullYear()+1, g);
    const bis = Math.round((nb - s) / 864e5);
    FR.$('r-next').textContent = bis === 0 ? 'Heute – herzlichen Glückwunsch!' : bis === 1 ? `morgen (${WT[nb.getUTCDay()]})` : `in ${bis} Tagen (${WT[nb.getUTCDay()]})`;
    FR.$('r-wtag').textContent = WT[g.getUTCDay()];
  }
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
