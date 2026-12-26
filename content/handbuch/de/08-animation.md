# Animation

Bewegung ist bei Refill sparsam und schaltbar. Alle Effekte stehen an einer Stelle: **Theme-Einstellungen → „Animation“**. Dazu kommen die Section **„Scroll-Story“** und einzelne Effekte, die zu einem Bereich gehören (Kopfzeile, Produktkarten, Datentafel).

Drei Regeln gelten für alles:

- **Keine Ladezeit-Einbußen.** Der Code für Effekte lädt nur, wenn mindestens ein Effekt eingeschaltet ist, und erst nach dem Seitenaufbau. Inhalte im ersten sichtbaren Bereich werden nie ausgeblendet oder verzögert.
- **Ohne JavaScript ist alles sofort sichtbar.**
- **„Bewegung reduzieren“ hat Vorrang.** Wer das im Betriebssystem einstellt, sieht keine Animationen – auch nicht nachträglich während des Besuchs. Das gilt ebenso für Karussell, Galerie, Vollbild, rollende Zahlen und die Panels der Kopfzeile.

Im Theme-Editor blenden die Effekte nichts aus, damit Sie alle Inhalte sehen und bearbeiten können.

## Theme-Einstellungen → Animation

| Einstellung | Wirkung | Standard |
|---|---|---|
| „Animationen aktivieren“ | Hauptschalter für alle Effekte, die Scroll-Story und Seitenübergänge. Aus: alle anderen Einstellungen verschwinden. Kurze Rückmeldungen beim Öffnen und Schließen (Warenkorb, Filter, Größenwahl, Vergleichsleiste samt der Abdunklung dahinter) bleiben. | an |
| „Handschrift“ | Charakter aller Bewegungen beim Scrollen: „Standard (wie bisher)“, „Schnitt – hart und schnell“, „Ruhig“ oder „Weich“. Siehe [Handschrift](#handschrift). | Standard |
| „Intensität“ | Weg, Dauer und Staffelung aller Effekte: „Dezent“, „Normal“, „Ausdrucksstark“. Mit einer Handschrift: Weg und Tempo der Handschrift (× 0,85 / 1 / 1,15). | Dezent |
| „Animationstempo“ | Dauer aller Auftritte beim Scrollen und des Seitenübergangs: „Langsam“, „Mittel“ oder „Schnell“. „Schnell“ braucht etwa halb so lange wie „Mittel“, „Langsam“ etwa anderthalbmal so lange. Rückmeldungen auf eine Eingabe bleiben immer schnell, und keine Animation dauert länger als 4 Sekunden. Siehe [Animationstempo](#animationstempo). | Mittel |
| **Beim Scrollen** | | |
| „Abschnitte einblenden“ | Inhalte von „Abschnitt“-Sections erscheinen beim Hineinscrollen. **„Art“**: „Aufsteigen“ oder „Nur einblenden“ (nur bei der Handschrift „Standard“; sonst bestimmt die Handschrift, wie jeder Teil erscheint, und die Fußzeile baut sich mit auf). | an, Aufsteigen |
| „Produktreihen einfliegen lassen“ | Produktkarten in Rastern kommen gestaffelt von der Seite – beim Scrollen nach unten von rechts, nach oben von links. Mit einer Handschrift steigen sie reihenweise mit kurzer Staffel auf, ohne Seitenweg. | aus |
| „Text-Animation“ | Texte bauen sich beim ersten Sichtbarwerden auf. „Nur Überschriften“: Überschriften Wort für Wort bzw. Zeile für Zeile, die kleine Überschrift (Label) darüber blendet mit ein. „Überschriften + Akzent“: auch Profil-Skalen, Zeitleisten, Kennzahlen, Schritte, Vorteile und Text-Hervorhebungen (der Marker folgt dem Scrollen). „Alle Texte“: auch Fließtext und Zitate – jeder Absatz erscheint, sobald er selbst ins Bild kommt. Welche Überschriften dazugehören, steht unter [Was sich aufbaut](#was-sich-aufbaut). | Aus |
| „Geschwindigkeit der Text-Animation“ | „Langsam“, „Normal“ oder „Schnell“ – Dauer und Abstand aller Text-Animationen, überall gleich (Überschriften, Akzente, Fließtext, Marker; auch im Blogbeitrag). Wirkt zusätzlich zur „Intensität“; „Normal“ entspricht dem bisherigen Tempo. Erscheint, sobald eine Text-Animation gewählt ist. | Normal |
| „Überschriften aufbauen“ (ältere Einstellung) | Ersetzt durch „Text-Animation“; wirkt nur, solange dort „Aus“ gewählt ist, und erscheint im Editor nur, solange es an ist. Große Überschriften erscheinen **„Wortweise“** oder **„Zeilenweise“** (Einstellung „Aufbau“). Der Text bleibt für Suchmaschinen und Screenreader vollständig. | aus |
| „Parallax für Bilder“ | Bilder im Block „Bild mit Text“ und im Block „Bild“ (Einpassen „Fläche füllen“) bewegen sich etwas langsamer als die Seite. Im Block „Bild mit Text“ lässt sich Parallax je Block an- oder abschalten; „An“ wirkt dort auch ohne diese Einstellung und ohne den Hauptschalter. | aus |
| **Rückmeldung und Übergänge** | | |
| „Hover und Buttons“ | Beim Überfahren läuft die Hover-Farbe von Primär- und Sekundär-Buttons von der Seite ein, statt umzuschalten, und die Schrift wechselt an derselben Kante ihre Farbe; Buttons geben beim Drücken leicht nach, Links in der Fußzeile bekommen eine wachsende Unterstreichung. Nur mit Maus. Ohne die Einstellung wechseln Buttons beim Überfahren nur die Farbe. Mit einer Handschrift antworten auch Produkt-, Kollektions- und Beitragskarten als Ganzes („Schnitt“ springt in den Versatz, „Ruhig“ und „Weich“ heben sich leicht), die Hover-Fläche läuft je Handschrift ein („Weich“ öffnet sich aus der Mitte), und die Pfeile des Karussells geben beim Drücken nach. Steht „Badges am Foto“ auf „Papieranhänger“, schwingt der Anhänger dabei einmal kurz an seinem Loch. | aus |
| „Seitenübergang“ | „Überblenden“, „Aufsteigen“, „Seitlich schieben“ oder „Kein Übergang“ beim Wechsel zwischen Seiten. Mit einer Handschrift bestimmt sie den Übergang („Schnitt“: harter Schnitt, nur das Produktbild wandert; „Ruhig“ und „Weich“: erst geht die alte Seite, dann hebt sich die neue an, die Kopfzeile steht), dann zählt hier nur „Kein Übergang“. | Überblenden |

Einstellungen wie „Art“ oder „Aufbau“ erscheinen erst, wenn der zugehörige Effekt eingeschaltet ist, und nur bei der Handschrift „Standard“.

**Intensität im Detail:** „Dezent“ bewegt Inhalte um 12 px in einer halben Sekunde – kaum bemerkbar, gut für jeden Shop. „Normal“ ist die Obergrenze für Produktreihen und Überschriften. „Ausdrucksstark“ ist für Kampagnen- und Landingpages gedacht.

### Handschrift

Die Handschrift gibt der Bewegung den Charakter des Stils. Sie ändert nicht, **was** sich bewegt (das bestimmen die Schalter oben), sondern **wie**: Kurve, Tempo, ob Bewegung fließt oder in Stufen springt, und wie ein Element erscheint. Jeder Stil bringt seine Handschrift mit.

| Handschrift | Stil | Wie sie wirkt | Bis ein Abschnitt steht |
|---|---|---|---|
| „Standard (wie bisher)“ | – | Abschnitte blenden als Ganzes ein bzw. steigen auf, Produktkarten fliegen seitlich ein. „Art“ und „Aufbau“ gelten. | wie bisher |
| „Schnitt – hart und schnell“ | Etikett | Nichts wird durchsichtig. Flächen und Bilder stehen mit hartem Schnitt da, der Inhalt einer Fläche wird von unten hineingestellt, ein Bild in einem Zug von unten aufgedeckt; Überschriften schieben Zeile für Zeile aus der Kante, Texte und Buttons stehen mit einem Schnitt da und rücken kurz nach. Karten: Rahmen mit Schnitt, das Bild wird in einem Zug von unten aufgedeckt (ohne Nachfedern), Name und Preis schieben nach, zuletzt wächst der Reichweiten-Strich. Markierungen ziehen in Stufen auf. | etwa 1,8 s |
| „Ruhig“ | Kontor | Derselbe Aufbau mit mehr Zeit und weicherer Kurve; Flächen und Karten heben sich kurz an. | etwa 2,4 s |
| „Weich“ | Flakon | Bilder kommen zuerst und blenden leicht vergrößert ein, Überschriften folgen aus einer kurzen Maske, Texte blenden zeilenweise weich ein, Flächen mit Fotos und Texten blenden als Ganzes ein und heben sich kurz. | etwa 2,2 s |

Mit jeder Handschrift außer „Standard“ gilt in jedem Abschnitt dieselbe Reihenfolge: zuerst die kleine Überschrift (Label) und die Überschrift, dann der Hauptbaustein (Tafel, Karten, Tabelle), zuletzt Fließtext und Button. Überschriften bauen sich Zeile für Zeile auf (auch in Versalien), Text wird nie halb durchsichtig gezeigt (außer bei „Weich“, dort blenden ganze Zeilen weich ein). In der Vergleichstabelle steht der Inhalt sofort; die Markierung der eigenen Spalte läuft in einem Zug von oben nach unten durch, wie eine Karte, die aufgelegt wird (eine dunkle Spalte samt ihrem Text). Ein Marker (`[[…]]`) in einer Überschrift streicht erst über die Wörter, wenn sie stehen. Auch die Fußzeile baut sich auf. Bewegung beginnt kurz bevor ein Abschnitt ins Bild kommt.

**Leit-Bausteine:** Mit einer Handschrift bauen sich auch Regal, Etikett-Tafel, Füllbalken, Sterne und Skalen auf. Beim **Regal** zieht zuerst das Brett, dann kommen die Packungen nacheinander („Schnitt“: fallen und setzen kurz auf, „Ruhig“: heben sich, „Weich“: blenden ein), danach die Preisschilder (klappen herunter, rollen ab, öffnen sich als Pille), die Lücke zuletzt. Die **Etikett-Tafel** wird aufgezogen, ihre Zeilen kommen nacheinander, der Hauptwert zählt hoch. Der **Füllbalken** wächst beim ersten Sichtbarwerden; sein Text steht dabei still. Wechseln Plan, Größe oder Menge, fährt er auf den neuen Stand, die Marken wandern mit. **Sterne** erscheinen zusammen mit der Zahl daneben und füllen sich gleich danach gleichmäßig in einem Zug, **Profil-Skalen** wie der Füllbalken. Kennzahlen, Zeitleisten, Routine-Schritte und Vorteile erscheinen Eintrag für Eintrag. Das gilt in „Abschnitt“-Sections mit „Abschnitte einblenden“ und auf Produkt-, Warenkorb- und Blogseiten, sobald „Abschnitte einblenden“ oder „Überschriften + Akzent“ an ist. Das Regal im Aufmacher steht wie alles im ersten sichtbaren Bereich sofort da (und grüßt danach einmal, siehe „Bedienelemente und Aufmacher“). Screenreader lesen Zahlen und Werte unverändert, auch während sie zählen.

**Kaufweg:** Mit einer Handschrift antwortet der Shop beim Kaufen. Nach „In den Warenkorb“ auf der Produktkarte, auf der Produktseite und in der Kaufleiste wechselt die Beschriftung zu einem Haken und „Hinzugefügt“, die Fläche färbt sich in der Leitfarbe („Schnitt“: in drei harten Stufen, „Ruhig“: blendet auf, „Weich“: öffnet sich aus der Mitte), nach knapp zwei Sekunden steht der Knopf wieder wie vorher. Der Haken kommt erst, wenn der Shop den Artikel wirklich angenommen hat; scheitert es (z. B. ausverkauft), erscheint die Meldung wie bisher und kein Haken. Der Knopf behält seine Größe. Im **Warenkorb-Zähler** rollen die geänderten Ziffern, dazu ein kurzer Impuls. Solange der Shop den Artikel annimmt, füllt sich der Knopf von unten in der Leitfarbe; er wird dabei nicht grau. **„Zur Kasse“** antwortet genauso, bis die Kasse lädt. In der **Warenkorb-Seitenleiste** trägt die neue Zeile das Schild „Gerade hinzugefügt“ (nur der zuletzt hinzugefügte Artikel; es bleibt, solange die Seitenleiste offen ist, auch wenn Sie die Menge ändern), die Zwischensumme rollt sofort auf den neuen Betrag. **Kontaktformular und Newsletter** zeigen Fehler deutlicher (dickerer Rand, bei „Schnitt“ ein kurzer Ruck, bei „Weich“ ein Ring in der Leitfarbe) und den Erfolg wie den Kaufknopf: Haken und Text auf der Leitfarbe. Bei „Bewegung reduzieren“ und im Theme-Editor wechseln Bestätigung, Schild und Fehlerzustand ohne Bewegung; Screenreader hören wie bisher genau eine Ansage. Mit „Standard (wie bisher)“ entfallen Haken, Füllung und rollende Ziffern; „Zur Kasse“ wird beim Warten blasser.

**Zahlen:** Mit einer Handschrift rollen Zahlen, wenn sich ihr Wert ändert. Wählt die Kundin eine andere Größe oder Kaufart, rollen Preis, Grundpreis, Preis im Kaufknopf, Reichweite und Preis pro Tag auf den neuen Wert: Nur die geänderten Ziffern bewegen sich, nach oben, wenn der Wert steigt, nach unten, wenn er sinkt. Lieferdatum, Abholung und Bestand wechseln dabei als ganze Zeile („Weich“: blenden über). Beim Wechsel zwischen Einmalkauf und Plan klappen Füllbalken und Hinweis zur Reichweite direkt nach dem Klick auf bzw. zu, statt zu springen; steht der Kaufknopf am unteren Rand, rollt die Seite mit, damit er im Bild bleibt. In der **Mengenstaffel** rastet die gewählte Stufe kurz ein, Summen und Stückpreise der Stufen rollen beim Wechsel der Kaufart. Im **Warenkorb** rollen Zwischensumme, Zeilenpreise, Rabatte und der Rest bis zum Gratisversand auch, wenn Sie dort die Menge ändern. **Jeder andere Preis, der sich während des Besuchs ändert, rollt ebenso:** Summe und Zeilenpreise bei „Häufig zusammen gekauft“, in der Routine und im Bundle, Preise in Schnellansicht, Schnellbestellung, auf Produktkarten mit Größenwahl und in den Rechnern. Preise, die neu erscheinen (eine neue Zeile im Warenkorb, andere Treffer in der Suche, eine nachgeladene Liste), stehen sofort da. Der **Countdown** zählt mit rollenden Ziffern herunter. Im **Mengenfeld** rollt die Zahl nach „+“ und „−“; Tippen rollt nie. Alle Zahlen eines Wechsels rollen gleichzeitig in einer gleichmäßigen Bewegung, beginnen, sobald die neue Angabe gezeichnet ist, und stehen nach spätestens einer knappen halben Sekunde (unabhängig vom Animationstempo); beim Wechsel der Kaufart rollen auch Preis im Kaufknopf und in der Kaufleiste sofort nach dem Klick; Zahlen außerhalb des sichtbaren Bereichs (z. B. in der ausgeblendeten Kaufleiste) stehen sofort auf dem neuen Wert. Breite, Höhe und Schriftgröße bleiben dabei gleich, nichts springt – auch nicht die Zeile im Warenkorb, wenn ab zwei Stück der Preis „je Stück“ dazukommt (er steht rechts neben „Entfernen“). Screenreader lesen die echte Zahl, ohne zusätzliche Ansage.

**Grenzen des Mengenfelds** (gilt in jeder Handschrift, auch „Standard“ und bei „Bewegung reduzieren“): Steht die Menge auf der kleinsten erlaubten Menge, ist „−“ gesperrt, steht sie auf der größten (Bestand oder Mengenregel), ist „+“ gesperrt. Gesperrte Zellen zeigen ihr Zeichen blasser und bleiben mit der Tastatur erreichbar; „+“ an der Obergrenze sagt die Höchstmenge weiter an. Im Warenkorb bleibt „−“ immer frei, denn bei der kleinsten Menge entfernt es den Artikel.

**In jeder Handschrift, auch „Standard“:**

- **Warenkorb-Seitenleiste:** Der Artikel steht mit dem Klick darin, mit Foto, Name und Größe und dem Hinweis „Wird in den Warenkorb gelegt …“. Preise und Summe folgen, sobald der Shop geantwortet hat; geraten wird nichts. Bei Sets, Routinen, Schnellbestellung und Geschenkgutscheinen steht stattdessen nur die Meldung da.
- **Zeilen im Warenkorb** klappen beim Entfernen zu und beim Hinzufügen auf, alles darunter rückt nach. Der **Fortschrittsbalken** läuft auf seinen neuen Stand; eine erreichte Stufe färbt sich, wenn er bei ihr ankommt.
- **Produktkarten:** Nach dem Klick auf ein Produkt gibt sein Foto nach und füllt sich in der Leitfarbe, bis die Produktseite da ist.
- **Galerie:** Ein Vorschaubild führt direkt zu seinem Bild, die Bilder dazwischen rollen nicht mehr vorbei.
- **Handy-Menü:** Es rollt herunter, Ankündigungsleiste und Kopfzeile gleiten mit. Tippt jemand im „Regal“-Menü auf einen Bereich, fallen dessen Kacheln kurz nacheinander hinein. Steht „Animation“ im Abschnitt „Kopfzeile“ auf „Keine“, öffnet das Menü ohne Bewegung.

Bei „Bewegung reduzieren“ steht jeder dieser Zustände sofort da.

**Zustände:** Mit einer Handschrift zeigen auch Wechsel und Ladezustände die Handschrift. **Laden:** Filtern, Sortieren, Blättern, „Mehr laden“, die Schnellansicht, der Produktfinder, Empfehlungen und der Warenkorb zeigen beim Laden einen Balken am oberen Rand des Bereichs („Schnitt“: gelber Balken in Stufen, „Ruhig“: ruhiger Strich, „Weich“: Linie atmet aus der Mitte); der Bereich bleibt voll lesbar statt blasser zu werden. Nach dem **Filtern und Sortieren** gleiten die Karten, die bleiben, an ihren neuen Platz, neue blenden ein. **Bilder** weiter unten auf der Seite erscheinen beim Laden je Handschrift („Schnitt“: in einem Zug von unten aufgedeckt, „Ruhig“: blendet ruhig ein, „Weich“: lange Überblendung) – nur, wenn das Bild beim Laden im sichtbaren Bereich liegt; lädt es vorher, steht es einfach da. Bilder im ersten sichtbaren Bereich nie. **Fenster** (Newsletter-Popup, Altersabfrage, Info-Popup, Schnellansicht) öffnen mit einer gemeinsamen Geste: „Schnitt“ fällt von oben und setzt auf, „Ruhig“ hebt sich an, „Weich“ öffnet sich aus der Mitte. Was Kundinnen selbst öffnen (Info-Popup, Schnellansicht), steht nach rund 0,3 Sekunden; was von allein kommt (Newsletter-Popup, Altersabfrage), nimmt sich mehr Zeit. Beim Schließen klappt das Fenster in sein Kreuz zusammen; die Altersabfrage hat keins und geht, wie sie kam. Die Liste mit **Land und Sprache** klappt am Computer an ihrem Knopf auf und zu, am Handy gleitet sie von unten herein. Die Abdunklung dahinter kommt und geht mit, ebenso bei Warenkorb, Filter, Sortierung und der Größenwahl am Handy. Tastatur und Fokus verhalten sich wie bisher. **Videos** gehen vom Standbild ins Video über, statt hart zu wechseln. Die **Kaufleiste** und der Knopf **„Nach oben“** erscheinen und verschwinden je Handschrift (am Handy erscheint „Nach oben“ weiter nur beim Hochscrollen). In der **Ankündigungsleiste** mit Wechsel „Vertikal“ wechseln die Meldungen als ganze Zeile. Mit „Standard (wie bisher)“, bei „Bewegung reduzieren“ und im Theme-Editor bleibt alles wie bisher.

**Bedienelemente und Aufmacher:** Bei der Wahl der **Kaufart** wandert die gewählte Fläche von „Abo“ zu „Einmalkauf“ und von Intervall zu Intervall. Bei **Reitern** wandert die Linie vom alten zum neuen Reiter, der neue Inhalt kommt wie Text im Abschnitt („Weich“: blendet als Ganzes ein). Haben zwei Reiter unterschiedlich viel Inhalt, gleitet die Kante darunter an ihren neuen Platz, statt dass die Seite springt. In den **Rechnern** (Vorrat, Ersparnis) rollen geänderte Ergebnisse, der Name des Plans wechselt als Zeile. Im **Karussell** rollt die Seitenzahl; mit „Schnitt“ springt das Blättern per Pfeil oder automatisch hart auf die neue Seite, und die Folien werden hineingestellt, „Ruhig“ und „Weich“ gleiten wie bisher. Das **Regal im Aufmacher** grüßt einmal je Besuch: Kurz nach dem Laden werden die Packungen nacheinander angehoben und wieder abgestellt („Weich“: sie atmen kurz). Das geschieht nur oben auf der Seite, solange noch niemand gescrollt oder getippt hat, und nur in den ersten drei Sekunden; versteckt wird dabei nichts, die Überschrift steht sofort. Mit „Standard (wie bisher)“, bei „Bewegung reduzieren“ und im Theme-Editor bleibt alles wie bisher.

„Intensität“ skaliert Weg und Tempo der Handschrift, „Animationstempo“ die Dauer aller Auftritte, „Geschwindigkeit der Text-Animation“ das Tempo der Zeilen. Die Zeiten in der Tabelle oben gelten für „Mittel“. Die Regeln oben gelten unverändert: nichts im ersten sichtbaren Bereich wird ausgeblendet, ohne JavaScript und bei „Bewegung reduzieren“ steht alles sofort fertig da, im Theme-Editor zeigen Abschnitte ihren Endzustand. Bestehende Shops bleiben nach dem Update auf „Standard“, bis Sie eine Handschrift wählen.

### Animationstempo

„Animationstempo“ bestimmt, wie lange alles braucht, was beim Scrollen erscheint: Abschnitte, Überschriften und Texte, Bilder, Regal, Etikett-Tafel, Füllbalken, Sterne und Skalen, Karten in Rastern und der Seitenübergang. Bei „Schnell“ steht ein Abschnitt etwa doppelt so schnell wie bei „Mittel“ (mit „Schnitt“ nach knapp 0,9 s statt 1,7 s), bei „Langsam“ nach etwa anderthalbmal so langer Zeit. Das gilt mit jeder Handschrift und auch mit „Standard (wie bisher)“.

**Immer schnell, unabhängig vom Animationstempo** ist alles, was direkt auf eine Eingabe antwortet: Hover und Klick, der Kaufknopf mit seiner Bestätigung, die Warenkorb-Seitenleiste nach „In den Warenkorb“ (der Artikel steht mit dem Klick da, die Zwischensumme folgt mit der Antwort des Shops), Mengenfeld und Mengenstaffel, Preise und Lieferangaben beim Wechsel von Plan oder Größe, der Füllbalken beim Wechsel, Kaufbereich, Reiter, Karussell und Rechner, Fehler und Erfolg in Formularen, das Schließen von Dialogen, Ladebalken, Kaufleiste und „Nach oben“. Solange der Kaufknopf auf den Shop wartet, füllt er sich in der Leitfarbe statt grau zu werden.

**Höchstens 4 Sekunden:** Vom Moment, in dem ein Abschnitt ins Bild kommt, bis alles fertig steht, vergehen nie mehr als 4 Sekunden – auch nicht bei „Langsam“ mit „Ausdrucksstark“ und vielen Einträgen. Würde es länger dauern, läuft der ganze Abschnitt etwas schneller, die Reihenfolge bleibt.

### Was sich aufbaut

Die Text-Animation folgt einer Regel: **Alles, was beim Laden der Seite schon im Bild ist, bleibt ruhig; was später ins Bild scrollt, baut sich auf** – einmal, beim ersten Erscheinen.

- **Überschriften:** jede Überschrift im Hauptinhalt, in jedem Abschnitt – auch auf Produkt- und Kollektionsseiten, in „Passt dazu“-Empfehlungen und im Blogbeitrag, auch als „H3“. Dazu gehört die kleine Überschrift (Label) des Blocks „Überschrift“.
- **Nicht:** Titel von Produkt-, Beitrags- und Kollektionskarten, Einträge von Listen (Schritte, Zutaten, Antworten), Aufklapp-Zeilen, Überschriften in Karussells und Tab-Leisten (sie scrollen seitlich) sowie Kopf- und Fußzeile.
- **Ganz oben:** Aufmacher, Kollektionskopf und Produkttitel stehen meist im ersten sichtbaren Bereich und erscheinen deshalb sofort – das hält die Ladezeit (größtes Element) kurz und verhindert Flackern. Steht dieselbe Überschrift weiter unten, baut sie sich auf. Im Block „Bild mit Text“ schaltet „Sofort zeigen“ die Animation für die Textfläche bewusst ab.
- **Ganz unten:** Inhalte, die die Seite nicht mehr weit genug hochscrollen kann, stehen sofort fertig da.

**Empfehlung:** Schalten Sie Effekte einzeln ein und prüfen Sie die Wirkung am Handy. Mehr als zwei, drei Effekte gleichzeitig lenken vom Produkt ab. Jeder Stil bringt eine dezente Auswahl mit (siehe [Stile](02-presets.md)).

**Browser:** Die flüssige Scroll-Story läuft in Chrome, Edge und Safari ab Version 26; in anderen Browsern blendet sie stattdessen weich über. Parallax läuft in allen Browsern: Chrome, Edge und Safari ab 26 rechnen ihn selbst, in Firefox und älterem Safari übernimmt ein kleines Skript, das erst lädt, wenn Parallax eingeschaltet ist. Seitenübergänge zeigen Chrome, Edge und Safari ab 18.2; andere Browser wechseln die Seite ohne Übergang.

## Section „Scroll-Story“

Folien, die beim Scrollen ineinander übergehen: Die aktuelle Folie bleibt stehen, die nächste blendet darüber ein, der Text wechselt. Gut für Herkunft, Herstellung oder „So funktioniert das Abo“.

1. **„Abschnitt hinzufügen“** → Kategorie **„Medien“** → **„Scroll-Story“**.
2. Je **„Folie“**: **„Bild“**, **„Dachzeile“**, **„Überschrift“**, **„Text“**, optional ein **„Button“** (erst **„Beschriftung des Buttons“**, dann erscheinen **„Link“** und – mit Link – **„Button-Stil“**) und unter **„Gestaltung“** ein **„Farbschema“**. Eine Folie ohne Bild wird zur Textfolie über die ganze Breite.
3. Abschnitt-Einstellungen:

| Gruppe | Einstellung | Wirkung |
|---|---|---|
| „Animation“ | „Übergang“ | „Überblenden“, „Überblenden mit Bild-Zoom“ (Standard) oder „Bild gleitet herein“. |
| | „Scrollweg je Folie“ | „Kurz“, „Mittel“ (Standard), „Lang“ – wie weit gescrollt wird, bis die nächste Folie vollständig da ist. |
| „Gestaltung“ | „Position der Medien“ | Bild „Vorne“ (Standard), „Hinten“ oder „Abwechselnd“ neben dem Text. |
| | „Folien nummerieren (01, 02 …)“ | Nummer groß in der Ecke des Fotos, ohne Foto klein über dem Text (Standard an). Beim Wechsel der Folie rollt sie weiter wie bei einem Zählwerk. |

Die Gruppe „Animation“ erscheint nur, wenn unter Theme-Einstellungen → „Animation“ **„Animationen aktivieren“** eingeschaltet ist; sonst steht dort der Hinweis, dass die Folien untereinander stehen.

Tipps:

- Höchstens sechs Folien und kurze Texte – eine Aussage pro Folie. Jede Folie füllt den Bildschirm; am Handy steht der Text unter dem Bild.
- Steht die Scroll-Story ganz oben auf der Seite, schalten Sie bei der ersten Folie **„Sofort laden (Bild ganz oben auf der Seite)“** ein (erscheint, sobald ein Bild gewählt ist).
- Ist „Animationen aktivieren“ aus oder „Bewegung reduzieren“ eingestellt, stehen die Folien untereinander wie normale Abschnitte.
- Im Theme-Editor springt die Vorschau beim Auswählen einer Folie an die Stelle, an der sie vollständig zu sehen ist.

## Akzente

Jeder **„Abschnitt“** hat eine Gruppe **„Akzent“**: ein ruhiges geometrisches Muster hinter dem Inhalt. Es gibt fünf Formen, und wenige Einstellungen genügen, damit es zu jedem Abschnitt passt. Standard ist **„Keine“** – dann ändert sich am Abschnitt nichts.

| Einstellung | Wirkung |
|---|---|
| **„Form“** | **„Wellen“**, **„Kreise“**, **„Linien“**, **„Topografie“** (Höhenlinien) oder **„Dreiecke“**. |
| **„Stil“** | Nur bei Kreisen und Dreiecken: **„Linie“** (Standard) oder **„Gefüllt“** – die Formen sind dann Flächen in der Farbe. Gefüllte Formen wirken kräftiger; die „Stärke“ eher niedriger wählen. |
| **„Position“** | **„Hintergrund“** (ganze Fläche), **„Rechts“** oder **„Links“** (Streifen am Rand, der zur Mitte hin ausblendet). Am Handy werden „Rechts“ und „Links“ zu einem leiseren Hintergrund mit halber Deckkraft. In Rechts-nach-links-Sprachen tauschen die Seiten. |
| **„Farbe“** | Freie Farbe. Leer: gedämpfte Textfarbe des Farbschemas. Die Elemente erscheinen in drei Abwandlungen dieser Farbe – Grundfarbe, etwas heller, etwas dunkler. |
| **„Einfarbig“** | Alle Elemente in genau der gewählten Farbe. |
| **„Stärke“** | Menge der Elemente, Größe und Deckkraft in einem Schritt: **„Dezent“**, **„Mittel“** (Standard) oder **„Kräftig“** (mehr und größere Elemente, deckender). Hinter Text eher „Dezent“ oder „Mittel“. Das Muster ist fest – es sieht bei jedem Besuch und im Editor gleich aus. |
| **„Animation“** | **„Keine“** (Standard): Das Muster steht still. **„Einblenden“** (erscheint beim Hereinscrollen), **„Parallax“** (die Ebenen gleiten verschieden schnell) oder **„Bewegung der Elemente“** (treiben leicht quer und drehen sich). |
| **„Am Handy zeigen“** | Aus: Der Akzent entfällt unter 750 px Fensterbreite. |

- **Alle Bewegung hängt am Scrollen**, nichts läuft von selbst. Bei „Bewegung reduzieren“ (Betriebssystem) steht das Muster still. Browser ohne Scroll-Animationen (Firefox, Safari vor Version 26) zeigen es ebenfalls still.
- Der Akzent verschiebt nichts, fängt keine Klicks ab und wird von Screenreadern übersprungen. Bei „Hoher Kontrast“ und in erzwungenen Farben entfällt er.
- Mit einem Hintergrundvideo liegt der Akzent über dem Video, beide hinter dem Inhalt.
- Blöcke mit Kacheln (z. B. Zähler-Leiste, Zeitleiste) haben die Einstellung **„Kachel-Hintergrund“** für alle ihre Kacheln, damit Text über dem Muster gut lesbar bleibt (siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#das-prinzip)).
- Die Einstellungen unter „Theme-Einstellungen → Animation“ gelten hier nicht: Wer unter „Animation“ eine Bewegung wählt, hat sie bewusst gewählt.

Tipp: Ein Akzent je Bildschirmhöhe genügt. Ruhige Formen (Topografie, Wellen) passen hinter Text, Kreise und Dreiecke eher an den Rand.

## Section „Durchblick“

Ein Abschnitt wie ein Fenster in der Seite: Dahinter liegt ein Bild, ein Video, eine Farbe oder ein Muster. Beim Scrollen bleibt der Hintergrund stehen (oder läuft langsamer mit), die Seite gleitet darüber. Gut als ruhiger Brecher zwischen Produktabschnitten, z. B. für ein Stimmungsbild mit einem Satz und einem Button.

1. **„Abschnitt hinzufügen“** → Kategorie **„Medien“** → **„Durchblick: Bild“** oder **„Durchblick: Muster“**.
2. Inhalte fügen Sie als **„Platzierter Inhalt“** hinzu; darin wie in einer Gruppe **„Überschrift“**, **„Text“**, **„Button“**, **„Bild“** usw. Mehrere „Platzierte Inhalte“ stehen an verschiedenen Stellen im Fenster.
3. Abschnitt-Einstellungen:

| Gruppe | Einstellung | Wirkung |
|---|---|---|
| – | „Farbschema (Text und Überlagerung)“ | Schrift- und Überlagerungsfarbe. Helles Bild → helles Schema, dunkles Bild → dunkles Schema (Standard „Tinte“). |
| | „Überlagerung“ | Grundfarbe des Schemas über dem Hintergrund, 0–90 % (Standard 40 %). |
| „Hintergrund“ | „Art“ | „Bild“ (Standard), „Video“, „Farbe“ oder „Muster“. |
| | „Bild“, „Bildausrichtung“ | Querformat ab 1600 px. Ein Fokuspunkt aus Shopify (Inhalte › Dateien) hat Vorrang vor der Bildausrichtung. Beim Video ist das Bild das Standbild. |
| | „Bild am Handy“ | Eigenes Bild für Bildschirme unter 750 px Breite, z. B. ein Hochformat (1080 × 1920 px). Leer: das Bild oben. Beim Video ist es das Standbild am Handy. Am Handy lädt nur dieses Bild, am Desktop nur das obere. |
| | „Sofort laden (Abschnitt ganz oben)“ | Nur für einen Durchblick im ersten Bildschirm: Bild lädt mit hoher Priorität, die Inhalte erscheinen ohne Animation. |
| | „Muster“, „Größe des Musters“, „Farbe des Musters“, „Farbschema des Hintergrunds“ | Punkte, Raster, Linien oder Schraffur in den Farben eines Schemas; „Farbe“ nimmt dessen Hintergrund (auch Verlauf). |
| „Bewegung“ | „Beim Scrollen“ | „Fest (Seite gleitet darüber)“ (Standard), „Parallax: läuft langsam mit“, „Parallax: läuft schneller mit“, „Ohne (scrollt mit)“. |
| „Fenster“ | „Höhe“ | „Klein“, „Mittel“ (Standard), „Groß“, „Bildschirmhöhe“ oder „Nach Inhalt“. Längerer Inhalt macht das Fenster immer höher, nichts wird abgeschnitten. |
| | „Breite“ | „Volle Breite (randlos)“, „Mit Rand“ (Standard: rundum Abstand zum Seitenrand, das Fenster sitzt in der Seite) oder „Seitenbreite“. |
| | „Form“ | „Rechteckig“, „Abgerundet“ oder „Bogen“ (oben gewölbt). |
| | „Innenabstand“, „Darstellung am Handy“ | „Untereinander“ (Standard: alle Inhalte in der Reihenfolge der Seitenleiste, volle Breite) oder „Frei platziert“ (Position wie am Desktop mit „Breite am Handy“). |

**„Platzierter Inhalt“:** **„Position“** „Am Raster (9 Punkte)“ mit **„Stelle im Fenster“** (oben links … unten rechts) oder „Frei (x/y)“ mit **„Waagerecht“** und **„Senkrecht“** in Prozent (0 % = links bzw. oben, 100 % = rechts bzw. unten; der Inhalt bleibt ganz im Fenster). **„Breite“** in Prozent der Fensterfläche, **„Breite am Handy“** (nur mit „Darstellung am Handy: Frei platziert“), **„Horizontale Ausrichtung“**, **„Abstand zwischen Blöcken“** und **„Fläche hinter dem Text“**: „Deckend“ (Standard seit 30.11.2026: Text steht nie frei auf dem Bild), „Durchscheinend“ oder „Keine“, jeweils mit **„Farbschema der Fläche“**. In Rechts-nach-links-Sprachen tauschen links und rechts die Seiten.

Tipps:

- **Lesbarkeit:** Text steht direkt auf dem Bild nur mit genug Überlagerung (Kontrast mindestens 4,5 : 1). Bei unruhigen Bildern „Fläche hinter dem Text: Deckend“ wählen.
- **Reihenfolge:** Screenreader und Tastatur folgen der Reihenfolge in der Seitenleiste, nicht der Position im Fenster. Stellen Sie die Inhalte in Lesereihenfolge an.
- **Bewegung reduzieren** (Betriebssystem): Der Hintergrund liegt still im Fenster. Browser ohne Parallax-Unterstützung (Firefox, Safari vor Version 26) zeigen Parallax wie „Fest“. Bei „Kontrast erhöhen“ (Betriebssystem) und erzwungenen Farben entfällt der Hintergrund.
- Der Effekt braucht kein JavaScript und funktioniert auch auf dem iPhone. Er hängt nicht am Schalter „Animationen aktivieren“; nur das Einblenden der Inhalte folgt den Theme-Einstellungen.
- Im Theme-Editor umrahmt die Auswahl bei „Frei (x/y)“ die ganze Fensterfläche – der Inhalt selbst steht an seiner Position.

## Weitere Bewegung im Theme

Diese Effekte stellen Sie dort ein, wo sie wirken. Auch für sie gilt „Bewegung reduzieren“.

| Effekt | Wo |
|---|---|
| Aufklappen der Untermenüs, Suche, Land/Sprache | Kopfzeile → „Aufklappende Bereiche“ → „Animation“, siehe [Kopfzeile](04-header.md) |
| Zoom und Zweitbild beim Überfahren von Produktkarten | Theme-Einstellungen → „Produktdaten“ → „Produktkarten“, siehe [Kollektionen](05-collections.md#bildbewegung-beim-überfahren) |
| Vollbild-Galerie | Block „Produktbilder“ → „Vollbild beim Klick auf ein Bild“, siehe [Produktseite](06-product-page.md#vollbild) |
| Rollende Zahlen in der Datentafel | Block „Datentafel“ → „Zahlen beim ersten Sichtbarwerden einrollen“ |
| Einträge der Zeitleiste nacheinander | Block „Zeitleiste“ → „Animationsgeschwindigkeit der Einträge“: „Schnell“, „Wie Theme-Einstellung“ (Standard, folgt „Geschwindigkeit der Text-Animation“), „Langsam“, „Sehr langsam“ – Dauer und Abstand, mit denen Linie, Punkt und Text jedes Eintrags erscheinen. Erscheint mit Text-Animation „Überschriften + Akzent“ oder „Alle Texte“ |
| Laufband | Block „Laufband“ (mit Pause-Button). Den Knopf zeigen Laufband und durchlaufende Logo-Leiste als Symbol (Standard) oder Text: Theme-Einstellungen → „Animation“ → „Laufband“ → „Button zum Anhalten“ |
| Muster beim Scrollen | Abschnitt → „Akzent“ → „Animation“, siehe [Akzente](#akzente) |
| Hintergrundvideo (mit Pause-Knopf) | Abschnitt → „Hintergrund“ und Block „Bild mit Text“ → „Video statt Bild“, siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#das-prinzip) |

Die Seitenübergänge haben eine Besonderheit: Klickt jemand auf eine Produktkarte, wandert das Produktbild in die Galerie der Produktseite, und die Kopfzeile bleibt stehen. Auf dem Rückweg, auch mit dem Zurück-Knopf des Browsers, wandert es wieder in seine Karte, sofern sie gerade im Bild ist. Das gehört zum „Seitenübergang“ und entfällt mit „Kein Übergang“.
