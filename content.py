# Idempotent: fügt den bestehenden Rechnerseiten vertiefende Abschnitte und weitere FAQs hinzu.
# Reihenfolge: build.py -> content.py -> seo.py -> embed.py -> quality.py
import re

MORE = {}
FAQ = {}

MORE["spritkostenrechner"] = """
  <h2>Verbrauch richtig ermitteln</h2>
  <p>Das Ergebnis ist nur so genau wie der eingegebene Verbrauch. Am zuverlässigsten ist die Tankmethode: Tanken Sie voll, setzen Sie den Tageskilometerzähler auf null und fahren Sie wie gewohnt. Beim nächsten Volltanken teilen Sie die getankten Liter durch die gefahrenen Kilometer und multiplizieren mit 100. Wer das zwei- oder dreimal wiederholt, erhält einen realistischen Durchschnitt. Die Anzeige des Bordcomputers ist oft etwas zu optimistisch, und die Herstellerangabe nach WLTP wird im Alltag meist überschritten.</p>
  <p>Bei Elektroautos gilt dasselbe Prinzip mit Kilowattstunden. Beachten Sie, dass beim Laden Energie verloren geht: Der Verbrauch, den Sie an der Wallbox oder Ladesäule bezahlen, liegt in der Regel etwas über dem Wert, den das Auto anzeigt.</p>

  <h2>Was den Verbrauch erhöht</h2>
  <ul>
    <li><strong>Hohes Tempo:</strong> Der Luftwiderstand wächst mit dem Quadrat der Geschwindigkeit. Wer auf der Autobahn 130 statt 160 km/h fährt, spart deutlich Kraftstoff.</li>
    <li><strong>Kurzstrecken:</strong> Ein kalter Motor braucht mehr Kraftstoff. Auf Fahrten unter fünf Kilometern liegt der Verbrauch oft weit über dem Durchschnitt.</li>
    <li><strong>Zusatzlast:</strong> Dachbox, Fahrradträger und schweres Gepäck erhöhen Gewicht und Luftwiderstand.</li>
    <li><strong>Zu wenig Reifendruck:</strong> Der Rollwiderstand steigt. Prüfen Sie den Druck regelmäßig, vor allem vor langen Fahrten.</li>
    <li><strong>Klimaanlage und Heizung:</strong> Sie kosten Energie – bei Elektroautos im Winter spürbar mehr als bei Verbrennern.</li>
  </ul>

  <h2>Benzin, Diesel oder Strom im Vergleich</h2>
  <p>Die folgende Rechnung zeigt Beispielwerte für 100 km. Die Preise sind gerundete Annahmen, keine aktuellen Marktpreise; setzen Sie oben Ihre eigenen Werte ein.</p>
  <table>
    <thead><tr><th>Antrieb</th><th>Verbrauch</th><th>Preis (Beispiel)</th><th>Kosten pro 100 km</th></tr></thead>
    <tbody>
      <tr><td>Benziner</td><td>7,0 l</td><td>1,75 €/l</td><td>12,25 €</td></tr>
      <tr><td>Diesel</td><td>5,5 l</td><td>1,65 €/l</td><td>9,08 €</td></tr>
      <tr><td>Elektroauto, zu Hause geladen</td><td>17 kWh</td><td>0,39 €/kWh</td><td>6,63 €</td></tr>
      <tr><td>Elektroauto, Schnelllader</td><td>17 kWh</td><td>0,59 €/kWh</td><td>10,03 €</td></tr>
    </tbody>
  </table>
  <p>Aktuelle Kraftstoffpreise melden die Tankstellen an die Markttransparenzstelle für Kraftstoffe beim Bundeskartellamt. Zugelassene Apps und Websites zeigen diese Preise kostenlos an. Die Preise schwanken im Tagesverlauf oft um mehrere Cent.</p>

  <h2>Fahrtkosten und Steuer</h2>
  <p>Für den Weg zur Arbeit zählen nicht die tatsächlichen Spritkosten, sondern die Entfernungspauschale von 0,38 € je Kilometer der einfachen Strecke. Was sie Ihnen bringt, berechnet der <a href="../pendlerpauschale-rechner/">Pendlerpauschale-Rechner</a>. Für beruflich veranlasste Fahrten mit dem eigenen Auto außerhalb des Arbeitswegs, etwa Dienstreisen, können Arbeitnehmer pauschal 0,30 € pro gefahrenem Kilometer ansetzen.</p>
"""
FAQ["spritkostenrechner"] = [
    ("Was kostet eine Fahrt von 100 km?", "Das hängt von Verbrauch und Preis ab. Bei 7 Litern Benzin und 1,75 € pro Liter sind es 12,25 €, bei 5,5 Litern Diesel und 1,65 € rund 9,08 €. Für Ihr Auto tragen Sie die Werte oben ein."),
    ("Was kostet ein Kilometer Autofahren?", "Nur der Kraftstoff kostet bei einem durchschnittlichen Auto etwa 10 bis 15 Cent pro Kilometer. Rechnet man Wertverlust, Versicherung, Steuer und Werkstatt hinzu, sind die Gesamtkosten deutlich höher."),
]

MORE["pace-rechner"] = """
  <h2>Pace in km/h umrechnen – und zurück</h2>
  <p>Pace und Geschwindigkeit beschreiben dasselbe Tempo auf zwei Arten. Pace = 60 ÷ Geschwindigkeit in km/h, Geschwindigkeit = 60 ÷ Pace in Minuten. Das ist praktisch auf dem Laufband, das meist km/h anzeigt:</p>
  <table>
    <thead><tr><th>Laufband</th><th>Pace</th><th>Laufband</th><th>Pace</th></tr></thead>
    <tbody>
      <tr><td>8 km/h</td><td>7:30 min/km</td><td>12 km/h</td><td>5:00 min/km</td></tr>
      <tr><td>10 km/h</td><td>6:00 min/km</td><td>14 km/h</td><td>4:17 min/km</td></tr>
    </tbody>
  </table>
  <p>Wer mit Meilen rechnet, etwa für Trainingspläne aus den USA, stellt oben die Einheit auf „Meilen“. Eine Meile sind 1,609344 km; eine Pace von 5:00 min/km entspricht rund 8:03 min pro Meile.</p>

  <h2>Zwischenzeiten und Renneinteilung</h2>
  <p>Unter dem Ergebnis zeigt der Rechner Zwischenzeiten für jeden Kilometer, bei langen Strecken alle fünf Kilometer. Damit können Sie im Wettkampf an jeder Markierung prüfen, ob Sie im Plan liegen. Die Tabelle geht von einem gleichmäßigen Tempo aus, dem sogenannten Even Split.</p>
  <p>Viele erfahrene Läufer planen einen negativen Split: Die zweite Hälfte wird etwas schneller gelaufen als die erste. Wer zu schnell startet, zahlt dafür häufig auf den letzten Kilometern. Planen Sie die ersten Kilometer deshalb lieber ein paar Sekunden langsamer als Ihre Zielpace.</p>

  <h2>Zielzeit für eine längere Strecke schätzen</h2>
  <p>Aus einer Bestzeit auf kurzer Strecke lässt sich die Zeit für eine längere Distanz grob schätzen. Verbreitet ist die Formel des Ingenieurs Peter Riegel: Zeit₂ = Zeit₁ × (Strecke₂ ÷ Strecke₁)<sup>1,06</sup>. Der Exponent berücksichtigt, dass das Tempo auf längeren Strecken nachlässt. Beispiel: Wer 10 km in 50:00 Minuten läuft, kommt nach dieser Formel auf etwa 1:50:19 im Halbmarathon und 3:50:01 im Marathon.</p>
  <p>Solche Prognosen setzen voraus, dass Sie für die längere Strecke ausreichend trainiert haben. Gerade beim Marathon liegen viele Läufer ohne lange Trainingsläufe deutlich über der berechneten Zeit.</p>

  <h2>Welches Tempo im Training?</h2>
  <p>Die meisten Trainingskilometer laufen Freizeitsportler in einem lockeren Tempo, bei dem sie sich noch unterhalten können. Eine verbreitete Faustregel: Der lockere Dauerlauf liegt etwa eine bis eineinhalb Minuten pro Kilometer langsamer als das 10-km-Wettkampftempo. Für Intervalle auf der Bahn hilft die Spalte „Zeit pro 400 m“ – das ist eine Stadionrunde.</p>
"""
FAQ["pace-rechner"] = [
    ("Wie rechne ich Pace in Meilen um?", "Multiplizieren Sie die Pace pro Kilometer mit 1,609. Aus 5:00 min/km werden rund 8:03 min pro Meile. Im Rechner stellen Sie dafür einfach die Einheit auf „Meilen“."),
    ("Was ist ein negativer Split?", "Ein Rennen, bei dem die zweite Hälfte schneller gelaufen wird als die erste. Viele Bestzeiten entstehen so, weil der Läufer am Anfang Kraft spart."),
    ("Welche Pace brauche ich für einen Marathon unter 4 Stunden?", "Eine Pace von etwa 5:41 min/km. Damit kommen Sie nach 3:59:48 ins Ziel – ohne Puffer. Die meisten planen deshalb etwas schneller."),
]

MORE["mehrwertsteuerrechner"] = """
  <h2>Netto und Brutto aus dem Steuerbetrag</h2>
  <p>Manchmal ist nur die Mehrwertsteuer bekannt, etwa aus einer Buchung oder einem Beleg. Dann gilt: Netto = Steuerbetrag ÷ Steuersatz × 100. Brutto = Netto + Steuerbetrag. Beispiel: 38 € Mehrwertsteuer bei 19 % gehören zu 38 ÷ 19 × 100 = 200 € netto und 238 € brutto. Wählen Sie dafür oben „MwSt-Betrag → Netto“.</p>

  <h2>Mehrwertsteuer in Excel berechnen</h2>
  <ul>
    <li>Netto in Brutto: <code>=A1*1,19</code> (bei 7 %: <code>=A1*1,07</code>)</li>
    <li>Brutto in Netto: <code>=A1/1,19</code></li>
    <li>Enthaltene Steuer aus Brutto: <code>=A1-A1/1,19</code></li>
    <li>Steuer auf Netto: <code>=A1*0,19</code></li>
  </ul>
  <p>Runden Sie das Ergebnis mit <code>=RUNDEN(…;2)</code> auf Cent. Auf Rechnungen wird der Steuerbetrag kaufmännisch auf volle Cent gerundet.</p>

  <h2>Was muss auf einer Rechnung stehen?</h2>
  <p>Unternehmer müssen auf Rechnungen unter anderem das Nettoentgelt, den Steuersatz und den Steuerbetrag getrennt ausweisen. Für Kleinbetragsrechnungen bis 250 € brutto genügt es, den Bruttobetrag und den Steuersatz anzugeben (§ 33 UStDV). Der Kunde kann die enthaltene Steuer dann selbst herausrechnen – genau dafür ist der Modus „Brutto → Netto“ gedacht.</p>

  <h2>Kleinunternehmer: keine Mehrwertsteuer</h2>
  <p>Wer als Kleinunternehmer nach § 19 UStG gilt, stellt Rechnungen ohne Mehrwertsteuer aus und darf keine Vorsteuer abziehen. Seit 2025 gilt das, wenn der Umsatz im Vorjahr höchstens 25.000 € betragen hat und im laufenden Jahr 100.000 € nicht übersteigt. Auf der Rechnung steht dann ein Hinweis auf die Steuerbefreiung statt eines Steuerbetrags.</p>

  <h2>Umsatzsteuer und Vorsteuer</h2>
  <p>Unternehmen schlagen die Mehrwertsteuer auf ihre Preise auf und führen sie an das Finanzamt ab. Die Steuer, die sie selbst beim Einkauf bezahlt haben, ziehen sie als Vorsteuer wieder ab. Wirtschaftlich trägt so am Ende der Verbraucher die Steuer. Für Privatkunden ist deshalb vor allem der Bruttopreis entscheidend, für Geschäftskunden der Nettopreis.</p>
"""
FAQ["mehrwertsteuerrechner"] = [
    ("Wie berechne ich den Nettobetrag aus der Mehrwertsteuer?", "Teilen Sie den Steuerbetrag durch den Steuersatz und multiplizieren Sie mit 100. 19 € Steuer bei 19 % gehören zu 100 € netto und 119 € brutto."),
    ("Was gilt für Kleinunternehmer?", "Kleinunternehmer nach § 19 UStG weisen keine Mehrwertsteuer aus. Seit 2025 gilt das bei höchstens 25.000 € Umsatz im Vorjahr und höchstens 100.000 € im laufenden Jahr."),
]

MORE["prozentrechner"] = """
  <h2>Prozentrechnung im Alltag</h2>
  <ul>
    <li><strong>Gehaltserhöhung:</strong> 3 % mehr auf 3.000 € sind 90 €, das neue Gehalt beträgt 3.090 €. Modus „x % von y“.</li>
    <li><strong>Preissteigerung:</strong> Kostet ein Produkt statt 2,49 € nun 2,99 €, ist es um rund 20 % teurer geworden. Modus „Veränderung in %“.</li>
    <li><strong>Anteil berechnen:</strong> 18 von 24 Fragen richtig sind 75 %. Modus „x ist wie viel % von y“.</li>
    <li><strong>Rabatt:</strong> Für Preisnachlässe, auch zwei hintereinander, gibt es den <a href="../rabattrechner/">Rabattrechner</a>.</li>
    <li><strong>Mehrwertsteuer:</strong> Netto, Brutto und Steuer berechnet der <a href="../mehrwertsteuerrechner/">Mehrwertsteuerrechner</a>.</li>
  </ul>

  <h2>Vermehrter und verminderter Grundwert</h2>
  <p>Oft ist nicht der Grundwert gegeben, sondern ein Wert, der bereits einen Aufschlag oder Abschlag enthält. Ein Preis von 119 € enthält 19 % Mehrwertsteuer; der Grundwert ist 119 ÷ 1,19 = 100 €, nicht 119 − 19 % = 96,39 €. Ebenso gilt: Ein Artikel kostet nach 20 % Rabatt 80 €, also lag der ursprüngliche Preis bei 80 ÷ 0,8 = 100 €. Wer hier einfach den Prozentsatz abzieht oder addiert, rechnet falsch.</p>

  <h2>Prozent, Promille und Basispunkte</h2>
  <p>Ein Prozent ist ein Hundertstel, ein Promille (‰) ein Tausendstel. 0,5 ‰ sind also 0,05 %. Im Finanzwesen werden kleine Zinsänderungen in Basispunkten angegeben: Ein Basispunkt ist ein Hundertstel Prozentpunkt. Senkt eine Notenbank den Leitzins um 25 Basispunkte, sinkt er um 0,25 Prozentpunkte.</p>

  <h2>Typische Denkfehler</h2>
  <p><strong>Prozente lassen sich nicht einfach addieren.</strong> Steigt ein Preis erst um 10 % und dann noch einmal um 10 %, ist er insgesamt um 21 % gestiegen, weil sich die zweite Erhöhung auf den bereits höheren Preis bezieht.</p>
  <p><strong>Ein Durchschnitt von Prozenten ist nicht der Durchschnitt der Werte.</strong> Wer in einer Klasse von 10 Schülern 90 % und in einer Klasse von 30 Schülern 50 % Erfolg hat, kommt insgesamt nicht auf 70 %, sondern auf (9 + 15) ÷ 40 = 60 %.</p>
  <p><strong>Relative und absolute Zahlen unterscheiden.</strong> „Das Risiko verdoppelt sich“ klingt dramatisch, kann aber bedeuten, dass es von 1 auf 2 von 10.000 steigt. Achten Sie bei Prozentangaben immer darauf, worauf sie sich beziehen.</p>
"""
FAQ["prozentrechner"] = [
    ("Wie berechne ich den Grundwert aus einem Wert mit Aufschlag?", "Teilen Sie den Wert durch (1 + Aufschlag ÷ 100). 119 € mit 19 % Aufschlag ergeben 119 ÷ 1,19 = 100 € Grundwert."),
    ("Wie viel Prozent sind 10 % plus 10 %?", "Hintereinander angewendet ergeben zwei Erhöhungen um je 10 % insgesamt 21 %, weil sich die zweite Erhöhung auf den bereits erhöhten Wert bezieht."),
]

MORE["arbeitszeitrechner"] = """
  <h2>Arbeitszeit für die ganze Woche berechnen</h2>
  <p>Im Modus „Ganze Woche“ tragen Sie für jeden Tag Beginn, Ende und Pause ein. Freie Tage lassen Sie leer. Der Rechner addiert die Arbeitszeit aller Tage, zeigt den Tagesdurchschnitt und vergleicht die Summe mit Ihren vertraglichen Wochenstunden. Liegt sie darüber, sehen Sie die Überstunden, liegt sie darunter, die Minusstunden. Für jeden Tag prüft er außerdem, ob die eingetragene Pause zur Arbeitszeit passt. Was Überstunden in Euro wert sind, berechnet der <a href="../ueberstundenrechner/">Überstundenrechner</a>.</p>

  <h2>Wie viele Stunden pro Woche sind erlaubt?</h2>
  <p>Das Arbeitszeitgesetz begrenzt die tägliche Arbeitszeit auf acht Stunden an Werktagen. Werktage sind Montag bis Samstag, daraus ergeben sich regulär bis zu 48 Stunden pro Woche. Vorübergehend sind bis zu zehn Stunden am Tag erlaubt, wenn innerhalb von sechs Kalendermonaten oder 24 Wochen im Durchschnitt acht Stunden pro Werktag nicht überschritten werden. Tarifverträge können abweichende Regeln enthalten. Sonn- und Feiertagsarbeit ist grundsätzlich verboten, für viele Branchen gibt es aber Ausnahmen (§§ 9 und 10 ArbZG).</p>

  <h2>Nachtarbeit und Schichtdienst</h2>
  <p>Als Nachtzeit gilt nach dem Arbeitszeitgesetz die Zeit von 23 bis 6 Uhr. Endet Ihre Schicht nach Mitternacht, geben Sie einfach die Uhrzeiten ein – der Rechner erkennt den Tageswechsel und rechnet richtig. Für Nachtarbeitnehmer gelten besondere Schutzregeln, etwa ein Anspruch auf arbeitsmedizinische Untersuchungen und einen angemessenen Ausgleich durch freie Tage oder einen Zuschlag.</p>

  <h2>Arbeitszeit richtig dokumentieren</h2>
  <p>Seit einem Beschluss des Bundesarbeitsgerichts vom 13. September 2022 müssen Arbeitgeber ein System zur Erfassung der Arbeitszeit einführen. Für Beschäftigte lohnt sich eine eigene Aufzeichnung trotzdem: Notieren Sie Beginn, Ende und Pausen jedes Tages. Bei Streit über Überstunden ist eine lückenlose Dokumentation das wichtigste Beweismittel. Für Stundenzettel, die Dezimalstunden verlangen, hilft der Rechner <a href="../minuten-in-dezimal/">Minuten in Dezimal</a>.</p>
"""
FAQ["arbeitszeitrechner"] = [
    ("Wie viele Stunden darf ich pro Woche arbeiten?", "Regulär bis zu 48 Stunden, verteilt auf sechs Werktage mit je acht Stunden. Vorübergehend sind bis zu 60 Stunden möglich, wenn der Durchschnitt von acht Stunden pro Werktag über sechs Monate eingehalten wird."),
    ("Wie berechne ich meine Wochenarbeitszeit?", "Wählen Sie den Modus „Ganze Woche“ und tragen Sie für jeden Arbeitstag Beginn, Ende und Pause ein. Der Rechner zeigt die Summe und die Differenz zu Ihren vertraglichen Stunden."),
]

MORE["stundenlohnrechner"] = """
  <h2>Monatsgehalt bei verschiedenen Stundenlöhnen</h2>
  <p>Bei einer 40-Stunden-Woche ergeben sich im Durchschnitt 173,33 bezahlte Stunden pro Monat. Daraus folgen diese Bruttogehälter:</p>
  <table>
    <thead><tr><th>Stundenlohn</th><th>Monatsgehalt bei 40 Std./Woche</th></tr></thead>
    <tbody>
      <tr><td>13,90 € (Mindestlohn 2026)</td><td>2.409,33 €</td></tr>
      <tr><td>14,60 € (Mindestlohn 2027)</td><td>2.530,67 €</td></tr>
      <tr><td>15,00 €</td><td>2.600,00 €</td></tr>
      <tr><td>17,50 €</td><td>3.033,33 €</td></tr>
      <tr><td>20,00 €</td><td>3.466,67 €</td></tr>
      <tr><td>25,00 €</td><td>4.333,33 €</td></tr>
      <tr><td>30,00 €</td><td>5.200,00 €</td></tr>
    </tbody>
  </table>

  <h2>Teilzeit richtig vergleichen</h2>
  <p>Gehälter in Teilzeit lassen sich nur über den Stundenlohn fair vergleichen. Wer bei 20 Wochenstunden 1.600 € brutto verdient, kommt auf rund 18,46 € pro Stunde – mehr als jemand mit 3.000 € bei 40 Stunden (17,31 €). Tragen Sie einfach Ihre vertraglichen Wochenstunden ein. Teilzeitbeschäftigte haben nach dem Teilzeit- und Befristungsgesetz Anspruch auf mindestens den anteiligen Lohn vergleichbarer Vollzeitkräfte.</p>

  <h2>Bezahlte und tatsächlich gearbeitete Stunden</h2>
  <p>Der Rechner rechnet mit den bezahlten Stunden. Urlaub, Feiertage und Krankheitstage werden fortgezahlt, obwohl Sie an diesen Tagen nicht arbeiten. Teilen Sie Ihr Jahresgehalt durch die tatsächlich gearbeiteten Stunden, liegt der effektive Stundenlohn deshalb höher. Bei 30 Urlaubstagen und rund zehn Feiertagen arbeiten Vollzeitkräfte etwa 1.700 bis 1.750 Stunden im Jahr statt 2.080.</p>

  <h2>Stundensatz für Selbstständige</h2>
  <p>Selbstständige dürfen ihren Stundensatz nicht direkt mit einem Angestelltenlohn vergleichen. Sie zahlen Kranken- und Rentenversicherung selbst, haben keinen bezahlten Urlaub und können nicht jede Arbeitsstunde abrechnen, weil Akquise, Buchhaltung und Weiterbildung Zeit kosten. Wer als Freiberufler auf das gleiche Netto kommen möchte wie ein Angestellter, braucht deshalb meist einen deutlich höheren Stundensatz als dessen Bruttostundenlohn.</p>
"""
FAQ["stundenlohnrechner"] = [
    ("Wie viel ist 15 € Stundenlohn im Monat?", "Bei 40 Wochenstunden sind das 15 € × 173,33 Stunden = 2.600 € brutto im Monat, bei 20 Wochenstunden 1.300 €."),
    ("Wie viele Arbeitsstunden hat ein Monat?", "Im Durchschnitt Wochenstunden × 4,33: bei 40 Stunden 173,33, bei 38,5 Stunden 166,83 und bei 35 Stunden 151,67 Stunden."),
]

MORE["altersrechner"] = """
  <h2>Altersunterschied berechnen</h2>
  <p>Im Modus „Altersunterschied“ geben Sie zwei Geburtsdaten ein. Der Rechner zeigt den Abstand in Jahren, Monaten und Tagen, insgesamt in Tagen, Wochen und Monaten und nennt die ältere Person. Die Reihenfolge der Eingabe spielt keine Rolle. So lässt sich zum Beispiel der Altersabstand zwischen Geschwistern oder Partnern genau bestimmen.</p>

  <h2>Alter in Wochen und Monaten</h2>
  <p>Bei Babys und Kleinkindern wird das Alter meist in Wochen oder Monaten angegeben, etwa bei Vorsorgeuntersuchungen, Impfterminen oder in Entwicklungstabellen. Der Rechner zeigt beides: die vollen Monate und die Wochen mit den restlichen Tagen. Ein Kind, das 100 Tage alt ist, ist 14 Wochen und 2 Tage alt.</p>

  <h2>Wann wird man rechtlich ein Jahr älter?</h2>
  <p>Im Alltag wird man am Geburtstag ein Jahr älter. Rechtlich zählt der Geburtstag bei der Berechnung des Lebensalters mit (§ 187 Abs. 2 BGB). Ein Lebensjahr ist deshalb schon mit Ablauf des Tages vor dem Geburtstag vollendet (§ 188 Abs. 2 BGB). Wer am 15. Mai 18 wird, ist rechtlich also bereits ab Beginn des 15. Mai volljährig. Bei Fristen, Altersgrenzen und Stichtagen kann dieser Unterschied eine Rolle spielen.</p>

  <h2>Wichtige Altersgrenzen in Deutschland</h2>
  <table>
    <thead><tr><th>Alter</th><th>Was gilt</th></tr></thead>
    <tbody>
      <tr><td>14 Jahre</td><td>Religionsmündigkeit: freie Entscheidung über die eigene Religion</td></tr>
      <tr><td>17 Jahre</td><td>Begleitetes Fahren mit Führerschein der Klasse B möglich</td></tr>
      <tr><td>18 Jahre</td><td>Volljährigkeit (§ 2 BGB), Wahlrecht bei der Bundestagswahl</td></tr>
      <tr><td>67 Jahre</td><td>Regelaltersgrenze der Rente für alle ab Jahrgang 1964</td></tr>
    </tbody>
  </table>

  <h2>Auf welchen Wochentag fiel meine Geburt?</h2>
  <p>Unter „Geboren an einem“ zeigt der Rechner den Wochentag Ihres Geburtsdatums. Dafür nutzt er den gregorianischen Kalender, der in Deutschland seit Jahrhunderten gilt. Auch für Jubiläen und historische Daten funktioniert das zuverlässig.</p>
"""
FAQ["altersrechner"] = [
    ("Wie alt bin ich in Monaten?", "Der Rechner zeigt unter „Alter in Monaten“ die Zahl Ihrer vollen Lebensmonate. Wer 30 Jahre und 4 Monate alt ist, hat 364 volle Monate hinter sich."),
    ("Wie berechne ich den Altersunterschied zwischen zwei Personen?", "Wählen Sie oben „Altersunterschied“ und geben Sie beide Geburtsdaten ein. Der Rechner zeigt den Abstand in Jahren, Monaten und Tagen sowie in Tagen insgesamt."),
]

MORE["abfindungsrechner"] = """
  <h2>Wann gilt das Kündigungsschutzgesetz?</h2>
  <p>Ob Sie gut verhandeln können, hängt stark davon ab, ob das Kündigungsschutzgesetz gilt. Das ist der Fall, wenn Ihr Arbeitsverhältnis länger als sechs Monate besteht und der Betrieb in der Regel mehr als zehn Arbeitnehmer beschäftigt (§§ 1 und 23 KSchG). Dann braucht der Arbeitgeber einen betriebs-, personen- oder verhaltensbedingten Grund. Gegen eine Kündigung können Sie nur innerhalb von drei Wochen nach Zugang Kündigungsschutzklage erheben (§ 4 KSchG). Verpassen Sie diese Frist, gilt die Kündigung in aller Regel als wirksam – und Ihre Verhandlungsposition ist dahin.</p>

  <h2>Abfindung versteuern: die Fünftelregelung</h2>
  <p>Eine Abfindung ist zu versteuern, auf eine echte Abfindung fallen aber in der Regel keine Sozialversicherungsbeiträge an. Damit die einmalige Zahlung nicht zu einem sprunghaft höheren Steuersatz führt, gibt es die Fünftelregelung (§ 34 EStG): Das Finanzamt rechnet so, als hätten Sie nur ein Fünftel der Abfindung zusätzlich verdient, und multipliziert die darauf entfallende Mehrsteuer mit fünf. Das senkt die Steuer vor allem bei mittleren Einkommen. Seit 2025 wird die Fünftelregelung nicht mehr beim Lohnsteuerabzug berücksichtigt, sondern erst in der Einkommensteuererklärung – vom Arbeitgeber wird also zunächst mehr Lohnsteuer einbehalten.</p>

  <h2>Abfindung und Arbeitslosengeld</h2>
  <p>Eine Abfindung wird nicht auf das Arbeitslosengeld angerechnet. Zwei Punkte sollten Sie aber kennen. Endet das Arbeitsverhältnis vor Ablauf der ordentlichen Kündigungsfrist, kann der Anspruch auf Arbeitslosengeld für eine gewisse Zeit ruhen (§ 158 SGB III). Wer selbst einen Aufhebungsvertrag unterschreibt, riskiert eine Sperrzeit von in der Regel zwölf Wochen (§ 159 SGB III), wenn kein wichtiger Grund vorliegt. Lassen Sie sich vor der Unterschrift deshalb beraten.</p>

  <h2>Was die Verhandlung beeinflusst</h2>
  <ul>
    <li><strong>Erfolgsaussichten einer Klage:</strong> Je wahrscheinlicher die Kündigung vor Gericht scheitern würde, desto höher die Abfindung.</li>
    <li><strong>Betriebszugehörigkeit und Alter:</strong> Lange Beschäftigung und höheres Alter erschweren die Jobsuche und erhöhen oft den Faktor.</li>
    <li><strong>Sonderkündigungsschutz:</strong> Etwa für Schwangere, schwerbehinderte Menschen oder Betriebsratsmitglieder.</li>
    <li><strong>Sozialplan:</strong> Bei Betriebsänderungen regelt ein Sozialplan oft feste Formeln für alle Betroffenen.</li>
  </ul>
"""
FAQ["abfindungsrechner"] = [
    ("Bekomme ich Arbeitslosengeld trotz Abfindung?", "Ja. Die Abfindung wird nicht angerechnet. Der Anspruch kann aber ruhen, wenn die Kündigungsfrist nicht eingehalten wurde, und bei einem Aufhebungsvertrag droht eine Sperrzeit."),
    ("Wann gilt das Kündigungsschutzgesetz?", "Wenn das Arbeitsverhältnis länger als sechs Monate besteht und der Betrieb in der Regel mehr als zehn Arbeitnehmer hat. Eine Klage muss innerhalb von drei Wochen nach Zugang der Kündigung erhoben werden."),
]


EXTRA = {}
EXTRA["altersrechner"] = """
  <h2>Beispiel: Alter Schritt für Schritt berechnen</h2>
  <p>Angenommen, jemand ist am 15. Mai 1990 geboren und der Stichtag ist der 10. März 2026. Zuerst zählt der Rechner die vollen Jahre: Vom 15. Mai 1990 bis zum 15. Mai 2025 sind es 35 Jahre. Danach folgen die vollen Monate: vom 15. Mai 2025 bis zum 15. Februar 2026 sind es 9 Monate. Zuletzt die restlichen Tage vom 15. Februar bis zum 10. März 2026: 23 Tage, weil der Februar 2026 nur 28 Tage hat. Das Ergebnis lautet 35 Jahre, 9 Monate und 23 Tage.</p>
  <p>Von Hand passieren dabei leicht Fehler, weil Monate unterschiedlich lang sind und Schaltjahre dazwischenliegen. Der Rechner berücksichtigt beides automatisch. Insgesamt zählt er für dieses Beispiel 13.083 Tage.</p>

  <h2>Wofür man das genaue Alter braucht</h2>
  <p>Das Alter auf den Tag genau ist oft wichtiger, als man denkt: bei Bewerbungen um Stipendien oder Programme mit Altersgrenze, bei Versicherungen, deren Beitrag vom Eintrittsalter abhängt, bei der Frage, ab wann ein Kind in die Schule kommt, oder bei Wettkämpfen mit Altersklassen. Mit dem Stichtag können Sie das Alter zu jedem beliebigen Datum in Vergangenheit oder Zukunft berechnen.</p>
"""
EXTRA["stundenlohnrechner"] = """
  <h2>Beispiel: vom Jahresgehalt zum Stundenlohn</h2>
  <p>Viele Stellenanzeigen nennen ein Jahresgehalt. Teilen Sie es durch 12 und geben Sie das Ergebnis oben ein. Bei 48.000 € im Jahr und 40 Wochenstunden sind das 4.000 € im Monat und damit 4.000 ÷ 173,33 = 23,08 € pro Stunde. Wird das Gehalt in 13 Monatsgehältern gezahlt, teilen Sie das Jahresgehalt trotzdem durch 12 – nur so stimmt der Vergleich.</p>
  <p>Umgekehrt hilft der Modus „Stundenlohn → Monatsgehalt“, wenn Sie ein Stellenangebot mit Stundenlohn einschätzen möchten. 19,50 € bei 38,5 Wochenstunden ergeben 19,50 × 166,83 = 3.253,25 € brutto im Monat.</p>

  <h2>Brutto ist nicht netto</h2>
  <p>Vom Bruttolohn gehen Lohnsteuer, gegebenenfalls Solidaritätszuschlag und Kirchensteuer sowie die Beiträge zur Renten-, Kranken-, Pflege- und Arbeitslosenversicherung ab. Wie viel übrig bleibt, hängt von Steuerklasse, Kinderzahl und Krankenkasse ab. Als grobe Orientierung bleiben bei Alleinstehenden mit mittlerem Einkommen etwa 60 bis 70 % des Bruttos übrig. Für Ihren genauen Nettolohn ist die Gehaltsabrechnung maßgeblich.</p>
"""
EXTRA["rabattrechner"] = """
  <h2>Beispiel: Lohnt sich das Angebot?</h2>
  <p>Ein Shop bietet eine Jacke für 129 € an, im Sale mit 30 % Rabatt, und an der Kasse gibt es mit einem Gutscheincode weitere 10 %. Der Rechner zeigt: 129 € × 0,7 = 90,30 €, davon noch einmal 10 % weniger ergibt 81,27 €. Sie sparen 47,73 €, das sind insgesamt 37 % – nicht 40 %.</p>
  <p>Vergleichen Sie zusätzlich den Endpreis mit anderen Händlern. Ein hoher Prozentsatz bedeutet nicht automatisch einen niedrigen Preis, wenn der Ausgangspreis vorher hoch angesetzt war. Genau deshalb müssen Händler bei Preisermäßigungen den niedrigsten Preis der letzten 30 Tage nennen.</p>

  <h2>Rabatt für Händler: Marge im Blick behalten</h2>
  <p>Wer selbst verkauft, sollte bedenken, wie stark ein Rabatt den Gewinn schmälert. Kostet eine Ware im Einkauf 60 € und wird für 100 € verkauft, bleiben 40 € Rohertrag. Bei 20 % Rabatt sinkt der Verkaufspreis auf 80 € und der Rohertrag auf 20 € – er halbiert sich also. Um das auszugleichen, müsste doppelt so viel verkauft werden. Mit dem <a href="../prozentrechner/">Prozentrechner</a> lassen sich solche Veränderungen schnell nachrechnen.</p>
"""
EXTRA["prozentrechner"] = """
  <h2>Prozentuale Veränderung richtig deuten</h2>
  <p>Eine prozentuale Veränderung bezieht sich immer auf den alten Wert. Steigt eine Miete von 800 € auf 880 €, sind das +10 %. Sinkt sie anschließend wieder auf 800 €, sind das aber nur −9,09 %, weil jetzt 880 € die Basis sind. Für eine Halbierung braucht es −50 %, für die anschließende Verdopplung zurück auf den Ausgangswert dagegen +100 %.</p>
  <p>Der Rechner zeigt im Modus „Veränderung in %“ immer den Rechenweg. So sehen Sie, welcher Wert als Basis verwendet wurde, und können das Ergebnis leicht überprüfen.</p>
"""
EXTRA["ueberstundenrechner"] = """
  <h2>Freizeitausgleich oder Auszahlung?</h2>
  <p>Viele Betriebe führen ein Arbeitszeitkonto, auf dem Überstunden gesammelt und später durch freie Tage ausgeglichen werden. Ob Sie stattdessen eine Auszahlung verlangen können, hängt von der Vereinbarung ab. Freizeitausgleich hat den Vorteil, dass keine Steuern und Abgaben anfallen und die Erholung im Vordergrund steht. Eine Auszahlung lohnt sich dagegen, wenn ein Zuschlag vereinbart ist. Endet das Arbeitsverhältnis, müssen noch offene Überstunden auf dem Konto in der Regel ausgezahlt werden, wenn sie nicht mehr in Freizeit ausgeglichen werden können.</p>
  <p>Für die tägliche Erfassung Ihrer Stunden eignet sich der <a href="../arbeitszeitrechner/">Arbeitszeitrechner</a> im Modus „Ganze Woche“.</p>
"""
EXTRA["minuten-in-dezimal"] = """
  <h2>Beispiel: Stundenzettel für eine Woche</h2>
  <p>Angenommen, Sie haben in einer Woche 7:45, 8:10, 6:50, 8:00 und 7:35 Stunden gearbeitet. Addieren Sie zuerst die Minuten: 45 + 10 + 50 + 0 + 35 = 140 Minuten, also 2 Stunden und 20 Minuten. Zusammen mit den 36 vollen Stunden ergibt das 38:20 Stunden. Als Dezimalzahl sind das 38 + 20 ÷ 60 = 38,33 Stunden. Bei einem Stundenlohn von 16,50 € entspricht das 632,50 €.</p>
  <p>Hätten Sie jede Zeile einzeln gerundet umgerechnet (7,75 + 8,17 + 6,83 + 8,00 + 7,58 = 38,33), käme hier zufällig dasselbe heraus. Bei längeren Listen weichen die Summen durch Rundung aber leicht voneinander ab. Rechnen Sie im Zweifel mit Minuten und wandeln Sie erst das Endergebnis um.</p>
"""
EXTRA["mehrwertsteuerrechner"] = """
  <h2>Beispiel: Handwerkerrechnung prüfen</h2>
  <p>Eine Rechnung weist 1.250 € netto für Arbeitszeit und Material aus, dazu 19 % Mehrwertsteuer. Der Rechner zeigt 237,50 € Steuer und 1.487,50 € brutto. Privatkunden können bei Handwerkerleistungen 20 % der Arbeitskosten, höchstens 1.200 € im Jahr, direkt von der Steuer abziehen (§ 35a EStG). Dafür muss die Rechnung den Lohnanteil gesondert ausweisen, und Sie müssen per Überweisung bezahlen, nicht bar.</p>
"""

EXTRA2 = {
"zinsrechner": """
  <h2>Beispiel: Privatdarlehen unter Freunden</h2>
  <p>Sie leihen einer Freundin 3.000 € für acht Monate und vereinbaren 2 % Zinsen pro Jahr. Wählen Sie als Einheit „Monate“ und tragen Sie 8 ein: Der Rechner zeigt 3.000 × 2 × 8 ÷ 1.200 = 40 € Zinsen, zurückzuzahlen sind also 3.040 €. Halten Sie Betrag, Zinssatz und Rückzahlungstermin schriftlich fest, damit es später keine Missverständnisse gibt. Zinsen aus Privatdarlehen sind für den Empfänger Kapitalerträge und gehören in die Steuererklärung.</p>
""",
"kreditrechner": """
  <h2>Beispiel: Autokredit über 15.000 €</h2>
  <p>Für ein Auto werden 15.000 € zu 5,5 % Sollzins finanziert. Über 48 Monate beträgt die Rate 348,85 € und die Zinskosten liegen bei 1.744,66 €. Über 72 Monate sinkt die Rate auf 245,07 €, dafür steigen die Zinsen auf 2.644,92 €. Die zwei Jahre längere Laufzeit kostet also rund 900 € mehr. Prüfen Sie bei Autokrediten außerdem, ob eine Schlussrate (Ballonfinanzierung) vereinbart ist: Dann ist die Monatsrate niedriger, am Ende ist aber ein großer Restbetrag auf einmal fällig.</p>
""",
"abfindungsrechner": """
  <h2>Beispielrechnung</h2>
  <p>Eine Arbeitnehmerin verdient 4.200 € brutto im Monat und ist seit 12 Jahren im Betrieb. Nach der Faustformel ergeben sich 4.200 € × 12 × 0,5 = 25.200 € brutto. Ist die Kündigung angreifbar, kann ein Faktor von 1,0 realistisch sein, also 50.400 €. In einer schwachen Position sind eher 0,25 bis 0,5 zu erwarten, also 12.600 bis 25.200 €. Der Rechner zeigt diese Spanne direkt unter dem Ergebnis.</p>
""",
"altersrechner": """
  <h2>Tage bis zum nächsten Geburtstag</h2>
  <p>Unter „Nächster Geburtstag“ sehen Sie, in wie vielen Tagen Sie wieder Geburtstag haben und auf welchen Wochentag er fällt. Das hilft bei der Planung einer Feier – etwa wenn der runde Geburtstag auf einen Samstag fällt. Ist heute Ihr Geburtstag, gratuliert der Rechner.</p>
""",
"arbeitszeitrechner": """
  <h2>Beispiel: Schicht über Mitternacht</h2>
  <p>Beginnt eine Nachtschicht um 22:00 Uhr und endet um 6:30 Uhr mit 30 Minuten Pause, ergibt sich eine Anwesenheit von 8:30 Stunden und eine Arbeitszeit von genau 8 Stunden. Der Rechner erkennt, dass das Ende vor dem Beginn liegt, und rechnet automatisch über den Tageswechsel.</p>
""",
"mehrwertsteuerrechner": """
  <h2>Beispiel: Restaurantrechnung mit zwei Steuersätzen</h2>
  <p>Seit 2026 gilt für Speisen im Restaurant 7 %, für Getränke weiterhin 19 %. Bei 40 € für Essen und 15 € für Getränke (jeweils brutto) stecken im Essen 2,62 € und in den Getränken 2,39 € Mehrwertsteuer. Rechnen Sie in solchen Fällen jeden Steuersatz einzeln.</p>
""",
"pace-rechner": """
  <h2>Beispiel: 10 km unter 50 Minuten</h2>
  <p>Wer 10 km in 50:00 Minuten laufen möchte, braucht eine Pace von 5:00 min/km, also 12 km/h. Nach fünf Kilometern sollte die Uhr 25:00 zeigen, eine Stadionrunde dauert 2:00 Minuten. Planen Sie einige Sekunden Puffer ein, denn GPS-Uhren messen im Wettkampf oft etwas mehr Strecke als die offizielle Distanz.</p>
""",
"pendlerpauschale-rechner": """
  <h2>Beispielrechnung</h2>
  <p>Wer 30 km einfache Strecke an 200 Tagen ins Büro fährt und an 20 Tagen zu Hause arbeitet, kommt auf 30 × 200 × 0,38 € = 2.280 € Entfernungspauschale und 120 € Homeoffice-Pauschale. Zusammen sind das 2.400 € Werbungskosten, 1.170 € mehr als der Pauschbetrag. Bei einem Grenzsteuersatz von 30 % bringt das rund 351 € Steuerersparnis.</p>
""",
"prozentrechner": """
  <h2>Zinsen mit Prozent berechnen</h2>
  <p>Auch einfache Zinsen sind Prozentrechnung: 2,5 % Zinsen auf 4.000 € ergeben 100 € im Jahr. Wird der Zins jedes Jahr mitverzinst, wächst das Guthaben stärker – das ist der Zinseszins. Nach zehn Jahren werden aus 4.000 € bei 2,5 % so rund 5.120 € statt 5.000 €.</p>
""",
"spritkostenrechner": """
  <h2>Beispiel: Urlaubsfahrt mit vier Personen</h2>
  <p>Eine Familie fährt 800 km in den Urlaub und wieder zurück, insgesamt 1.600 km. Das Auto braucht 6,5 l/100 km, der Liter kostet 1,75 €. Der Rechner ergibt 104 Liter und 182 € Spritkosten – pro Person bei vier Mitfahrenden 45,50 €. Aktivieren Sie dafür „Hin- und Rückfahrt“ und tragen Sie die Zahl der Personen ein.</p>
""",
"stundenlohnrechner": """
  <h2>Beispiel: Liegt mein Lohn über dem Mindestlohn?</h2>
  <p>Bei 2.300 € brutto und 40 Wochenstunden ergibt sich ein Stundenlohn von rund 13,27 € – das liegt unter dem Mindestlohn von 13,90 € im Jahr 2026. Für Minijobber gilt der Mindestlohn ebenso; bei 603 € im Monat sind 2026 höchstens rund 43 Stunden pro Monat zum Mindestlohn möglich.</p>
""",
"ueberstundenrechner": """
  <h2>Überstunden in Teilzeit</h2>
  <p>Auch Teilzeitbeschäftigte können Überstunden machen, sobald sie mehr als ihre vertragliche Arbeitszeit arbeiten. Das Bundesarbeitsgericht hat Ende 2024 entschieden, dass Regeln Teilzeitkräfte benachteiligen können, wenn Zuschläge erst ab der Stundenzahl einer Vollzeitkraft gezahlt werden. Tragen Sie im Rechner einfach Ihre eigenen vertraglichen Wochenstunden ein.</p>
""",
}
for _k, _v in EXTRA2.items():
    EXTRA[_k] = EXTRA.get(_k, "") + _v

def faq_html(items):
    return "".join(f'\n    <details><summary>{q}</summary>\n      <p>{a}</p></details>' for q, a in items)

for slug in EXTRA:
    MORE[slug] = MORE.get(slug, "") + EXTRA[slug]
    FAQ.setdefault(slug, [])

for slug, more in MORE.items():
    p = f"{slug}/index.html"
    s = open(p).read()
    s = re.sub(r"\n  <!-- more -->.*?<!-- /more -->\n", "\n", s, flags=re.S)
    s = re.sub(r"<!-- morefaq -->.*?<!-- /morefaq -->", "", s, flags=re.S)
    s = s.replace("\n  <h2>Häufige Fragen</h2>", "\n  <!-- more -->" + more + "  <!-- /more -->\n\n  <h2>Häufige Fragen</h2>", 1)
    i = s.index('<div class="faq">'); j = s.index("\n  </div>", i)
    if FAQ[slug]:
        s = s[:j] + "<!-- morefaq -->" + faq_html(FAQ[slug]) + "<!-- /morefaq -->" + s[j:]
    open(p, "w").write(s)
print("ok")
