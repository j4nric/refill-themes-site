# Abschnitte und Blöcke

Jede Seite in Refill besteht aus **Abschnitten**, jeder Abschnitt aus **Blöcken**. Der Abschnitt bestimmt Farbschema, Abstand und Breite; die Blöcke bestimmen den Inhalt. Fast jeder Block lässt sich in jeden Abschnitt setzen, auch ineinander.

## Das Prinzip

| Ebene | Beispiel | Einstellungen |
|---|---|---|
| Abschnitt | „Abschnitt“ | „Farbschema“, „Abstand oben und unten“, „Breite“ („Seitenbreite“ / „Volle Breite“ / „Schmal (Lesebreite)“), „Linie über dem Abschnitt“, „Sprungmarke“, Gruppen „Akzent“ und „Hintergrund“ |
| Layout-Block | „Gruppe“, „Spalten“, „Karussell“ | Anordnung der Blöcke darin |
| Inhalts-Block | „Überschrift“, „Bild“, „Kennzahlen“ | Inhalt und Darstellung |

**Schmal (Lesebreite):** Der Inhalt steht mittig in einer gut lesbaren Breite (etwa 75–80 Zeichen), z. B. für eine FAQ oder einen längeren Text. **Sprungmarke:** Ein Name wie `versand` (ohne # und Leerzeichen). Ein Button oder Link mit dem Ziel `#versand` springt dann zu diesem Abschnitt – auch von einer anderen Seite aus (`/pages/faq#versand`). Die Blöcke „FAQ“ und „Aufklappbare Inhalte“ haben dieselbe Einstellung, damit mehrere Fragengruppen in einem Abschnitt eigene Sprungmarken bekommen. Für eine FAQ mit Inhaltsverzeichnis gibt es den Block **„Themenliste“**: Er sammelt die Überschriften der FAQ-Blöcke darin und verlinkt sie von selbst, siehe [Aufklappen & Tabs](#aufklappen--tabs).

**Abstände zwischen gleichfarbigen Abschnitten:** Folgen zwei Abschnitte mit demselben Hintergrund aufeinander, zählt nur der größere der beiden Abstände statt beider; sonst stünde dort eine doppelt so große Lücke. Zwei kleine Abstände bleiben zusammen stehen. Wechselt die Farbe, gelten beide Abstände wie eingestellt, ebenso bei einer „Linie über dem Abschnitt“, einem Hintergrundvideo, einem Akzent und Abschnitten nur für ein Gerät. Abschalten: **Theme-Einstellungen → „Layout“ → „Einfacher Abstand zwischen Abschnitten mit gleichem Hintergrund“**.

Blöcke fügen Sie im Theme-Editor mit **„Block hinzufügen“** unter einem Abschnitt oder innerhalb einer Gruppe hinzu. Der Picker zeigt eine Vorschau und ordnet die Blöcke in Kategorien (siehe unten).

Dieselben vier Layout-Einstellungen haben auch **„Eigenes Liquid“** und **„Produktempfehlungen“**. Ausnahmen mit Absicht: „Scroll-Story“ (jede Folie füllt das Fenster und hat ein eigenes Farbschema), „Popup“ und „Altersabfrage“ (Overlays über der Seite) sowie Kopf- und Fußzeile mit eigenen Einstellungen.

**Sichtbarkeit je Gerät:** Jeder „Abschnitt“ hat die Einstellung **„Sichtbarkeit“**: „Überall“ (Standard), „Nur Desktop und Tablet (ab 750 px)“ oder „Nur Handy (unter 750 px)“. So zeigen Sie z. B. am Handy eine eigene Fassung eines Abschnitts. Der Inhalt wird nur ausgeblendet und lädt trotzdem, siehe [Performance und SEO](14-performance-and-seo.md). Im Theme-Editor bleibt er sichtbar; ein Hinweis steht in der Ansicht, in der er im Shop fehlt. Dieselbe Einstellung hat die **„Gruppe“**: Um einen einzelnen Block nur auf einem Gerät zu zeigen, legen Sie ihn in eine Gruppe.

**Akzent:** Jeder „Abschnitt“ kann ein geometrisches Muster hinter dem Inhalt tragen – **Wellen**, **Kreise**, **Linien**, **Topografie** oder **Dreiecke**. Unter **„Akzent“** wählen Sie die „Form“ (Standard „Keine“), die „Position“ („Hintergrund“, „Rechts“ oder „Links“), „Farbe“, „Stärke“ („Dezent“, „Mittel“ oder „Kräftig“: Menge der Elemente, Größe und Deckkraft in einem Schritt) und die „Animation“ beim Scrollen (Standard „Keine“). Es verschiebt nichts, fängt keine Klicks ab und ist für Screenreader unsichtbar. Alles Weitere unter [Akzente](08-animation.md#akzente).

**Kachel-Hintergrund:** Liegt ein Akzent hinter Kacheln, kann es die Schrift schwer lesbar machen. Die Blöcke „Video-Reels“, „Inhaltsstoffe: Im Fokus“, „Zeitleiste“, „Routine mit Produkten“, „Zähler-Leiste“ und „Vorteilsliste (USPs)“ haben deshalb die Einstellung **„Kachel-Hintergrund“**. Sie steht am Block selbst und gilt für alle seine Kacheln, auch für Einträge aus Metafeldern; „Icon mit Text“ hat sie je Block. Werte: „Keiner“ (Standard), „Wie Hintergrund des Farbschemas“ (Hintergrundfarbe des Farbschemas, in dem die Kachel steht) oder „Eigene Farbe“ mit **„Farbe der Kachel“**. Die Kachel bekommt dann eine Fläche mit Innenabstand und abgerundeten Ecken. Bei eigener Farbe wird die Schrift in der Kachel automatisch Schwarz oder Weiß, je nachdem, was besser lesbar ist. Folien der „Scroll-Story“ haben schon ein eigenes Farbschema mit Fläche.

**Hintergrundvideo:** Unter **„Hintergrund“** wählen Sie ein „Hintergrundvideo“ aus Ihren Shopify-Dateien (Standard leer = kein Video). Es läuft stumm in Schleife hinter dem Inhalt, startet erst, wenn der Abschnitt sichtbar ist, und hält außerhalb des Sichtbereichs an. Unten rechts erscheint ein kleiner Knopf zum Anhalten (für Besucherinnen und Besucher, die bewegte Inhalte stören). Er steht nur da, wenn er etwas bewirkt: solange das Video läuft oder angehalten wurde. Startet der Browser das Video nicht von selbst oder hält es an (z. B. iPhone im Stromsparmodus), wird er zum Abspielknopf – ein Tippen startet das Video. Lässt es sich auch dann nicht abspielen, verschwindet der Knopf. „Standbild“ ist das Bild vor dem Start; leer nimmt das Theme das Vorschaubild des Videos. Bei „Bewegung reduzieren“ (Einstellung des Betriebssystems) bleibt es beim Standbild, das Video wird gar nicht geladen. „Überlagerung“ legt die Hintergrundfarbe des Farbschemas über das Video – bei hellen Schemata hellt das auf, bei dunklen dunkelt es ab. Stellen Sie sie so hoch, dass der Text mindestens 4,5 : 1 Kontrast hat (Standard 50 %; ruhige, helle Videos brauchen weniger). „Bildausschnitt“ bestimmt, welcher Teil des Videos sichtbar bleibt, wenn es beschnitten wird (Mitte, oben, unten, links, rechts). Steht der Abschnitt ganz oben auf der Seite, schalten Sie **„Standbild sofort laden (Abschnitt ganz oben)“** ein – und nur dort; das Video selbst lädt nie vorab. Kurze, ruhige Videos ohne Ton und ohne Text im Bild eignen sich am besten (z. B. 10 s, 1920 × 1080).

Leere Abschnitte – etwa „Zuletzt angesehen“ ohne Verlauf – klappen im Shop ein. Im Editor bleiben sie sichtbar, damit Sie sie finden.

**Auswählen im Editor:** Klicken Sie in der Seitenleiste auf ein Popup, ein Info-Popup, den Block „Menü“ oder ein „Bild“ im Menü, öffnet die Vorschau es (Mega-Menü am Desktop, Menü am Handy). Gewählte Folien im Karussell und Ankündigungen in der Leiste rücken ins Bild. Effekte aus [Animation](08-animation.md) blenden im Editor keine Inhalte aus.

### Hinweise im Editor

Fehlt einem Block etwas (kein Produkt auf dieser Seite, leeres Metafeld, noch keine Bewertungen, Verlauf von „Zuletzt angesehen“), zeigt der Editor an seiner Stelle einen Hinweis mit orangem Balken und der Marke **„Nur im Editor sichtbar“**. Kundinnen und Kunden sehen ihn nie; im Shop entfällt der Block oder er bleibt leer. Stören die Hinweise beim Gestalten, schalten Sie sie unter **Theme-Einstellungen → „Layout“ → „Theme-Editor“ → „Hinweise „Nur im Editor sichtbar“ zeigen“** aus (Standard an); leere Blöcke bleiben in der Vorschau dann einfach leer.

### Text hervorheben

Setzen Sie Wörter in doppelte eckige Klammern, um sie wie mit einem Textmarker hervorzuheben: `Nachfüllen statt [[wegwerfen]]`. Das wirkt in allen Überschriften und Texten der Blöcke und Abschnitte – Überschrift, Text, Zitat (auch Autor und Rolle), Labels über Überschriften, Titel und Texte in Akkordeon, FAQ, Tabs, Produktfinder, Routine, Zeitleiste, Rechnern, Tabellen, Aufmachern, Werbekacheln, Fußzeile, Ankündigungsleiste, Laufband, Countdown, Altersabfrage und Produkt-Blöcken. Felder, die es können, nennen die Schreibweise im Hinweis darunter. In Alternativtexten von Bildern und in Namen für Screenreader (z. B. „Name des Karussells“) fallen die Klammern einfach weg. Nicht hervorgehoben werden Knöpfe, das Menü der Kopfzeile (dort gibt es die eigene „Hervorhebung im Untermenü“) und reine Datenfelder (Werte, Spaltenzeilen). Nur vollständige Paare werden markiert; in Rich-Text-Feldern je Absatz ein eigenes Paar setzen.

**Farbe des Markers:** Theme-Einstellungen → **„Typografie“** → **„Text-Hervorhebung“** → **„Farbe des Markers“**. Zur Wahl stehen „Schema: Akzent“ (Standard) und die Markenfarben „Hervorhebung“, „Akzent 1“ und „Akzent 2“. Ist die gewählte Markenfarbe leer, gilt der Akzent des Farbschemas. Das Theme mischt die Farbe mit dem Hintergrund des jeweiligen Farbschemas. Der Text darauf bleibt in der Textfarbe und erreicht immer mindestens 4,5 : 1 Kontrast. Dafür nimmt das Theme bei Bedarf weniger Farbe in die Mischung, der Marker wird also heller bzw. gedeckter; notfalls nimmt es die Hinterlegung des Farbschemas. Gleicht der Marker dem Hintergrund fast (z. B. Akzent 1 auf einem Schema mit Akzent-Hintergrund), mischt das Theme ihn etwas dunkler oder heller, damit die Hervorhebung sichtbar bleibt.

**Kursiv statt Marker:** Theme-Einstellungen → **„Typografie“** → **„Darstellung der Hervorhebung“** → **„Kursiv“** setzt das Wort kursiv in der Überschriften-Schrift, ohne Fläche und in der Farbe des umgebenden Textes (Stilvariante Mortar: „Never out of *tea* again.“). Es gilt an allen oben genannten Stellen. Ist die Überschrift fetter als normal (z. B. Fraunces 600), steht das Wort in der Kursiven im normalen Schnitt; hat die Schrift keine Kursive (z. B. Anton), neigt der Browser sie. Die Markerfarbe hat dann keine Wirkung. Standard bleibt „Marker“.

**Bewegung des Markers:** siehe [Animation](08-animation.md).

### Nummerierte Schritte

Eine nummerierte Liste im Block „Text“, im Text einer Seite oder eines Blogbeitrags erscheint als Folge von Schritten: große Ziffern in der Überschriften-Schrift, dazwischen feine Linien. Ihren Text müssen Sie dafür nicht ändern.

- **Mit Titel:** Beginnt jeder Punkt mit fettem Text („**Größe wählen:** Auf der Produktseite …“), wird dieser zum Titel des Schritts. Bei höchstens vier solchen Punkten stehen die Schritte am Computer nebeneinander, wenn genug Platz ist.
- **Ohne Titel, ab fünf Punkten und am Handy** stehen sie untereinander.
- **Unverändert** bleiben Listen in Listen, Listen mit Buchstaben, lange Klauseln (im Schnitt über 320 Zeichen je Punkt, z. B. AGB), die Seiten für Widerruf und Kündigung, Ihre Shopify-Richtlinien, Produktbeschreibungen und aufklappbare Inhalte.

## Einstellungen erscheinen, wenn sie relevant sind

Viele Einstellungen zeigt der Editor erst, wenn sie etwas bewirken. So bleibt die Seitenleiste übersichtlich, ohne dass Möglichkeiten fehlen. Beispiele:

| Sie wählen … | … dann erscheint |
|---|---|
| Block „Produktbilder“ → „Anordnung“ „Slider“ | „Vorschaubilder“, bei „Keine“ zusätzlich „Position anzeigen als“ |
| Kopfzeile → „Kopfzeile beim Scrollen“ ≠ „Scrollt mit“ | Farben und Größe beim Kleben |
| Theme-Einstellungen → „Animation“ → „Animationen aktivieren“ | alle Effekte; „Art“ bzw. „Aufbau“ erst mit dem jeweiligen Effekt |
| Warenkorb → „Schwelle für kostenlosen Versand“ größer als 0 | „Schwelle der höheren Stufe“; mit einer Schwelle über 0 „Vorteil der höheren Stufe“ und „Schwelle der höchsten Stufe“ |
| Block „Menü“ → „Darstellung der Untermenüs“ ≠ „Liste wie Auswahlfelder“ | Felder des Mega-Menüs („Breite“, „Spalten“, „Dritte Ebene im Mega-Menü“, „Bilder an Links“, „Bildkacheln bei diesen Menüpunkten“) und „Hervorhebung im Untermenü“ → „Position“ |
| Brecher-Kachel oder Folie der Scroll-Story mit Link bzw. Beschriftung | „Beschriftung des Buttons“ bzw. „Link“ und „Button-Stil“ |
| Theme-Einstellungen → „Produktdaten“ → Metafeld für Portionen eingetragen und „Preis pro Tag bzw. Portion anzeigen“ an | in „Kollektion: Produktliste“ und „Produkte aus Kollektion“ der Schalter „Preis pro Tag bzw. Portion anzeigen“ |
| Produktliste → „Karten-Detail“ ≠ „Minimal (nur Bild, Titel, Preis)“ | „Variantenwahl auf der Karte“ und „Preis pro Tag bzw. Portion anzeigen“ |
| „Produkte aus Kollektion“ → „Darstellung am Handy“ „Raster“ | „Spalten auf kleinen Bildschirmen“ |
| Block „Spalten“ → „Spalten auf großen Bildschirmen“ = 2 | „Aufteilung“ |
| Block „Überschrift“ mit „Dachzeile“ | „Darstellung der Dachzeile“ |
| Block „Spalten“ → „Vertikale Ausrichtung“ = „Gleiche Höhe“ oder „Oben“ | „Kurze Spalte läuft mit“ |
| Block „Blogbeiträge“ → „Bild anzeigen“ | „Bild-Seitenverhältnis“ |
| „Länder in der Auswahl“ ≠ „Alle Länder der Märkte“ | „Ländercodes“ |
| Block „Bild“ mit Bild | „Alternativtext“ und „Sofort laden“ |
| Block „Button“ mit Beschriftung | „Link“ und „Stil“; „Größe“ und „Breite“ nur, wenn der Stil nicht „Textlink“ ist |
| Badge-Farben: „Badge 1: Text“ ausgefüllt | „Hintergrund“ und „Textfarbe“ |

Ausgeblendete Einstellungen behalten ihren Wert. Schalten Sie die Bedingung später wieder ein, ist alles wie vorher.

Auswahlfelder für Produkte, Kollektionen und Seiten kann Shopify nicht ausblenden; sie bleiben immer sichtbar und wirken nur, wenn die zugehörige Option gewählt ist (der Info-Text darunter sagt, wann).

> Sie vermissen eine Einstellung, die im Handbuch steht? Prüfen Sie, ob die Einstellung darüber eingeschaltet bzw. passend gewählt ist.

## Abschnitt-Vorlagen

Über **„Abschnitt hinzufügen“** finden Sie fertig bestückte Abschnitte. Sie müssen das Block-Prinzip nicht kennen, um sie zu nutzen – alle Teile bleiben danach einzeln bearbeitbar. Die Kategorien sind dieselben wie bei den Blöcken.

| Kategorie | Abschnitt-Vorlagen |
|---|---|
| Text | „Einleitung“, „Textspalten“, „Kundenstimmen“, „Blogbeiträge“ |
| Buttons & Aktionen | „Countdown“, „Laufband“, „Popup“, „Ankündigungsleiste“ |
| Medien | „Bild mit Text“, „Bild mit Markierungen“, „Durchblick: Bild“, „Durchblick: Muster“, „Logo-Leiste“, „Scroll-Story“, „Video“ |
| Layout | „Leerer Abschnitt“ |
| Aufklappen & Tabs | „Häufige Fragen“, „Aufklappbare Inhalte“, „Registerkarten (Tabs)“ |
| Vorteile & Vergleich | „Vorteile mit Icons“, „Vergleichstabelle“, „Zeitleiste“ |
| Formulare | „Newsletter“, „Produktfinder“, „Altersabfrage“ |
| Produkte & Kollektionen | „Regal-Aufmacher“, „Produktraster“, „Hervorgehobenes Produkt“, „Kollektionsliste“, „Set zusammenstellen“, „Erneut bestellen“, „Zuletzt angesehen“, „Produktempfehlungen“ |
| Produkt: Inhalte | „Etikett-Tafel“ (Überschrift und Text links, Tafel rechts) |
| Produkt: Angaben | „Siegel & Zertifikate“ |
| Inhaltsstoffe | „Inhaltsstoffe im Fokus“ |
| Seitenvorlagen | „Eigenes Liquid“ |

**Aussehen der Vorlagen im Stil „Etikett“:** Abschnittstitel stehen groß (Stufe 5XL). „Etikett-Tafel“, „Vergleichstabelle“ und „Häufige Fragen“ setzen den Titel links und Tafel, Tabelle bzw. Liste rechts (am Handy untereinander). „Vorteile mit Icons“ ist eine Leiste über die volle Breite zwischen Linien. „Zeitleiste“ steht auf Schema 4 (Tinte) mit Füllbalken und Schritten, „Countdown“ auf Schema 5 (Leitfarbe) mit drei Zahlenfeldern, „Laufband“ auf Schema 4. „Inhaltsstoffe im Fokus“ zeigt vier Spalten ohne Bilder, „Produktraster“ den Link „Alle Produkte“ rechts neben dem Titel. „Popup“ und „Altersabfrage“ haben einen Kopf als Leitfarben-Feld (beim Popup die erste Überschrift des Inhalts), Feld und Knopf des Newsletters stehen in einer Zeile, „Ja“ und „Nein“ der Altersabfrage sind gleich breit. Die Vorlagen gelten nur für neu hinzugefügte Abschnitte; vorhandene Abschnitte behalten ihren Aufbau.

> **Höchstens zwei laute Felder je Seite:** Ein ganzer Abschnitt auf Schema 4 (Tinte) oder Schema 5 (Leitfarbe) ist ein „lautes Feld“. Mehr als zwei davon je Seite oder zwei direkt hintereinander nehmen sich gegenseitig die Wirkung. Ein „Laufband“ höchstens einmal je Seite und nicht direkt unter dem Aufmacher.

Dazu kommen Abschnitte mit festen Aufgaben, die nur in ihrer Vorlage stehen: **„Produkt“**, **„Kollektion“**, **„Suche“**, **„Warenkorb“**, **„Kopfzeile“** und **„Fußzeile“**.

**„Scroll-Story“** ist eine eigene Section mit Folien, die beim Scrollen ineinander übergehen, siehe [Animation](08-animation.md#section-scroll-story).

**„Durchblick“** ist eine eigene Section wie ein Fenster auf einen Hintergrund (Bild, Video, Farbe oder Muster), der beim Scrollen stehen bleibt oder langsamer mitläuft; Inhalte setzen Sie als „Platzierter Inhalt“ frei ins Fenster, siehe [Animation](08-animation.md#section-durchblick).

**Abschnitt „Eigenes Liquid“** (Kategorie „Seitenvorlagen“): ein eigener Abschnitt mit einem Code-Feld (Liquid und HTML), auf allen Vorlagen verfügbar, mit Farbschema, Abstand, Breite und Linie wie andere Abschnitte. Gedacht für Code-Schnipsel von Apps oder Agenturen, die einen eigenen Abschnitt erwarten. Code innerhalb eines bestehenden Abschnitts setzen Sie mit dem gleichnamigen Block ein. Fehlerhafter Code kann die Seite stören; prüfen Sie die Seite nach dem Einfügen in der Vorschau.

> **Vor dem Einfügen von Code:** Duplizieren Sie das Theme (Onlineshop → Themes → **„…“ → „Duplizieren“**) und testen Sie den Code in der Kopie. Refill unterstützt das Einfügen von Code in „Eigenes Liquid“, der Support deckt den Code selbst aber nicht ab. Für Code-Anpassungen empfehlen wir einen Shopify-Partner. Siehe [Eigener Code und „Eigenes Liquid“](17-support.md#eigener-code-und-eigenes-liquid).

## Gruppe und Spalten

**„Gruppe“** fasst Blöcke zusammen. Im Picker gibt es sie als **„Gruppe: untereinander“** und **„Gruppe: nebeneinander“** (Suche: „Gruppe“).

- **„Richtung“**: „Untereinander“ oder „Nebeneinander“. Nebeneinander teilen sich alle Inhalte den Platz und brechen um, wenn es eng wird; Buttons und Badges behalten ihre Breite.
- **„Horizontale Ausrichtung“** (Knöpfe links, mittig, rechts), **„Vertikale Ausrichtung“** (bei „Untereinander“ wirkt sie nur, wenn die Gruppe direkt in „Spalten“ steht), **„Abstand zwischen Blöcken“**.
- **„Volle Breite nutzen“**: Nebeneinander steht der erste Block am Anfang und der letzte am Ende, der Abstand verteilt sich dazwischen (z. B. Überschrift links, Link „Alle ansehen“ rechts). Untereinander nehmen die Blöcke die ganze Breite ein. Ersetzt die frühere Ausrichtung „Verteilen“.
- Die **„Horizontale Ausrichtung“** der Gruppe richtet alle Blöcke darin aus. „Text“, „Überschrift“, „Countdown“ und „Zähler-Leiste“ haben eine eigene **„Ausrichtung“** mit den Werten **„Wie die Gruppe“** (Standard), links, mittig und rechts:
  - **In einer Gruppe** folgt der Block mit „Wie die Gruppe“ der Gruppe – auch in verschachtelten Gruppen gilt die nächste Gruppe (eine linke Gruppe in einer mittigen stellt ihren Text wieder links). Jeder andere Wert gilt, auch gegen die Gruppe.
  - **Außerhalb einer Gruppe** (direkt im Abschnitt, in Spalten, Karussell oder Tabs) steht der Block mit „Wie die Gruppe“ am Anfang (er folgt der Umgebung); die anderen Werte gelten auch dort.
  - Gruppe „Nebeneinander“ mit **„Volle Breite nutzen“**: Die Ausrichtung ist ausgeblendet und gilt als „links“.
  - Eigene Ausrichtung ohne Gruppenbezug haben „Logo-Leiste“ (Ausrichtung gilt immer) sowie Buttons, Bilder und Badges (sie richtet nur die Gruppe aus).
- **„Innenabstand“**, **„Rahmenlinie anzeigen“**, **„Eigenes Farbschema verwenden“** – damit wird eine Gruppe zur Karte oder Infobox.
- **Badge in der Ecke**: Beginnt eine solche Karte („Untereinander“, mit Farbschema oder Rahmenlinie und mit Innenabstand) mit einem Badge, macht ihm die Fläche oben links Platz. Karten mit und ohne Badge stehen dadurch nebeneinander auf einer Höhe. Im Inhalt bleibt ein Badge ab 25 Zeichen, auf einer durchscheinenden Fläche, über einem Hintergrundvideo und mit **Theme-Einstellungen → „Stil“ → „Badges am Foto“ → „Bündig in der Ecke“**.
- **„Deckkraft der Fläche“** (erscheint mit eigenem Farbschema): Unter 100 % scheint das Hintergrundbild oder -video des Abschnitts in der Farbe der Gruppe durch. Text, Label und Sekundärtext direkt in der Gruppe stehen dann in voller Schriftfarbe. Prüfen Sie die Lesbarkeit über Ihrem Bild; bei „Hoher Kontrast“ bleibt die Fläche deckend. Bei 0 % bleibt nur die Farbwelt des Schemas für den Inhalt.
- **„Ausrichtung am Handy“**: „Wie am Desktop“ (Standard), links oder mittig – z. B. rechtsbündig am Desktop, linksbündig am Handy.
- **„Bezeichnung für Screenreader“**: kündigt die Gruppe unter einem Namen an, z. B. „Morgenroutine“.
- **„Sichtbarkeit“**: zeigt die Gruppe samt Inhalt nur am Desktop und Tablet oder nur am Handy, siehe [Das Prinzip](#das-prinzip).

**„Spalten“** erzeugt Spalten, die auf dem Handy umbrechen – gleich breit oder, bei zwei Spalten, mit eigener Aufteilung.

- **„Spalten auf großen Bildschirmen“** und **„Spalten auf kleinen Bildschirmen“** (1 oder 2).
- **„Aufteilung“** (erscheint nur bei zwei Spalten): „Gleich breit“ (Standard), 33 / 67, 40 / 60, 60 / 40 oder 67 / 33 – erste Spalte / zweite Spalte, z. B. eine schmale Einleitung neben breitem Inhalt. Gilt auf großen Bildschirmen; auf kleinen gilt „Spalten auf kleinen Bildschirmen“.
- **„Vertikale Ausrichtung“**: „Gleiche Höhe“ (Standard), „Oben“, „Mitte“ oder „Unten“ – setzt z. B. ein Bild neben Text mittig, auch ohne Gruppe.
- **„Kurze Spalte läuft mit“** (Standard aus): Steht neben einer langen Liste nur eine kurze Einleitung, bleibt sie beim Scrollen im Blick, bis die Liste zu Ende ist. Die Spalten beginnen dann oben. Ist die kurze Spalte höher als das Fenster, bleibt ihr unteres Ende stehen. Auf dem Handy stehen die Spalten untereinander, dort hat die Einstellung keine Wirkung.
- **„Abstand zwischen Spalten“**: mit „Keiner“ stoßen die Spalten aneinander. Zwei Gruppen mit eigenem Farbschema ergeben so zwei Hälften; über einem Hintergrundvideo des Abschnitts und mit „Deckkraft der Fläche“ unter 100 % scheint es in beiden Farben durch. Eine Schlagzeile über beide Hälften: links eine „Überschrift“ als H1 mit dem zweiten Teil als „Zusatztext für Screenreader“, rechts eine „Überschrift“ als „Normaler Text“ mit „Vor Screenreadern verbergen“.
- **„Linien zwischen Spalten“** für den sachlichen Datenblatt-Stil; die Linie folgt der Aufteilung.

Faustregel: Für Raster mit gleich breiten Kacheln und für Bild neben Text in festem Verhältnis (z. B. 40 / 60) „Spalten“, für Text neben Button „Gruppe“.

### Bestehenden Block in eine Gruppe oder Spalte verschieben

Per Ziehen ändert der Theme-Editor nur die Reihenfolge eines Blocks innerhalb seines bisherigen Eltern-Elements (Abschnitt, Gruppe, Spalten). In eine andere Gruppe oder Spalte – also eine andere Verschachtelungsebene – lässt sich ein vorhandener Block nicht ziehen; er springt an seinen Platz zurück. Das ist eine Grenze des Shopify-Editors, nicht des Themes: „Gruppe“ und „Spalten“ nehmen alle Blöcke auf. Shopify hat das Verschieben über Ebenen hinweg angekündigt, aber noch nicht freigegeben.

So geht es trotzdem:

1. Im Ziel (z. B. in der Gruppe) **„Block hinzufügen“** und denselben Block neu anlegen.
2. Die Einstellungen und Unterblöcke (z. B. die Markierungen von „Bild mit Markierungen“) vom alten Block übernehmen.
3. Den alten Block löschen.

## Alle Blöcke nach Picker-Kategorie

Der Picker **„Block hinzufügen“** ordnet die Blöcke in 15 Kategorien; innerhalb einer Kategorie stehen sie alphabetisch. Über das Suchfeld oben finden Sie jeden Block auch direkt.

- **Empfohlene Blöcke:** In den Abschnitten **„Produkt“**, **„Kollektion“**, **„Suche“** und **„Warenkorb“** zeigt der Picker zuerst die passenden Blöcke (z. B. Produktbilder, Preis, Kauf-Buttons); alle übrigen erreichen Sie über **„Alle anzeigen“**. In Gruppen und Spalten stehen immer alle Blöcke zur Wahl.
- **Seitenvorlagen:** Blöcke mit einem Doppelpunkt im Namen, etwa **„Warenkorb: Positionen“**, gehören zu einer bestimmten Vorlage. An anderer Stelle zeigen sie nichts oder nur einen Hinweis im Editor. Sie stehen gesammelt in der Kategorie „Seitenvorlagen“, damit Sie sie nach versehentlichem Löschen wieder einfügen können. Ganz ausblenden lassen sie sich in anderen Vorlagen nicht: Shopify erlaubt diese Einschränkung nur für Abschnitte, nicht für Blöcke.
- **Unterblöcke** wie „Eintrag“, „Frage“, „Tab“, „Vorteil“, „Brecher-Kachel“, „Folie“ oder „Bild“ (im Menü) erscheinen nur im Picker ihres Eltern-Blocks und stehen dort ohne Kategorie oben.

### Text

| Block | Zweck |
|---|---|
| Überschrift | Überschrift mit optionaler Dachzeile; „Gliederungsebene (SEO)“ wählbar. **„Ausrichtung“**: „Wie die Gruppe“ (Standard), „Links“, „Mitte“ oder „Rechts“, siehe [Gruppe und Spalten](#gruppe-und-spalten). **„Darstellung der Dachzeile“** → „Reiter auf der Abschnittskante“ setzt die Dachzeile in der Farbe des Abschnitts auf dessen obere Kante. Das gilt für die erste Überschrift eines Abschnitts, wenn der Abschnitt darüber eine andere Farbe, mindestens mittleren Abstand und weder Hintergrundvideo noch Akzent hat und auf allen Geräten sichtbar ist; sonst und ab 33 Zeichen bleibt die Zeile über der Überschrift. Nehmen Sie höchstens zwei Reiter je Seite. |
| Text | Formatierter Text in drei Größen, normal oder gedämpft. Unter **„Icon“** optional ein Icon **„Über dem Text“** oder **„Links neben dem Text“** (dann mit **„Vertikale Ausrichtung des Icons“**: oben, mittig, unten). **„Icon-Quelle“**: „Kein Icon“ (Standard), „Icon-Bibliothek“ (die Linien-Icons des Themes), „Eigenes Bild“ (wird in die **„Icon-Größe“** S–XL, 24–48 px, eingepasst) oder „Freitext“ – ein kurzes Zeichen, eine Zahl oder ein Emoji wie „01“ mit **„Schriftgröße“**, **„Schrift“** (Überschriften-, Fließtext- oder Daten-Schrift) und **„Stärke“**. **„Icon-Farbe“** gilt für Bibliotheks-Icon und Freitext. Es erscheinen nur die Felder der gewählten Quelle. Das Icon ist Schmuck und wird von Screenreadern nicht vorgelesen. **„Ausrichtung“** wie beim Block „Überschrift“. |
| Zitat | Zitat mit Name und Rolle; ohne **„Name der Person“** erscheint es ohne Namenszeile, „Rolle oder Ort“ erst mit Namen. Unter **„Darstellung“**: **„Schriftgröße“** (S–XL) und **„Schriftdicke“** („Normal“, „Fett“); **„Standard“** übernimmt die Einstellung des Karussells, in dem das Zitat steht, sonst M und die Dicke der Überschriften-Schrift. Das Zitat steht groß in der Überschriften-Schrift, immer in der Schreibweise, die Sie eingeben (auch wenn Ihre Überschriften in Großbuchstaben erscheinen), und kursiv, wenn Ihr Shop Wörter kursiv hervorhebt (Theme-Einstellungen → „Typografie“ → **„Darstellung der Hervorhebung“**). Der Name folgt nach einem kurzen Strich. Mehrere Zitate in einem Karussell trennt eine feine Linie; auf Karten mit Namensschild liegen sie mit **„Position der Steuerung“** › „In der Ecke“ (siehe „Karussell“). |
| Badge | Ein Schild in der Form Ihrer Badges am Foto, „Rahmen“ oder „Akzent“. |
| Blogbeiträge | Beiträge eines Blogs. **„Anordnung“**: „Raster“ (Standard), „Liste“ (wie ein Inhaltsverzeichnis: Titel groß in der Überschriften-Schrift, Foto klein am Ende der Zeile, am Handy als Quadrat; Beiträge ohne Foto nutzen die ganze Breite), „Erster Beitrag groß“ (der neueste über die ganze Breite, darunter das Raster), „Erster Beitrag doppelt breit“ (der neueste über zwei Spalten und zwei Zeilen, die nächsten rechts daneben; bei zwei Spalten über die ganze Zeile) oder „Erster Beitrag groß, Liste daneben“ (links der neueste mit großem Foto, rechts die nächsten als Zeilen mit kleinem Bild, darunter der Link „Alle Beiträge“; gedacht für drei bis fünf Beiträge, in schmalen Bereichen und am Handy wie die Liste). Der erste Beitrag trägt bei „groß“ und „doppelt breit“ den Titel groß in der Überschriften-Schrift. Jede Karte hat einen feinen Rahmen (Stil „Karten“: „Kachel“ ohne Rahmen), das Bild im **„Bild-Seitenverhältnis“** (3 : 2 als Standard, 1 : 1, 4 : 5 oder 16 : 9; erscheint mit „Bild anzeigen“), darunter Datum und Kategorie (das erste Tag des Beitrags) in der Daten-Schrift, den Titel fett und den Anriss; **„Spalten auf großen Bildschirmen“** (nicht bei den beiden Listen): „Automatisch“ (so viele, wie gut passen) oder fest 2, 3 oder 4 – in schmalen Bereichen werden es weniger. Bei „Erster Beitrag groß“ legt **„Aufteilung Bild / Inhalt“** fest, wie breit das Bild des ersten Beitrags ist: „Standard“ (60 / 40, wie bisher) oder 50 / 50, 40 / 60, 67 / 33, 33 / 67. Bündig mit dem Raster darunter: 50 / 50 bei 2 oder 4 Spalten, 67 / 33 bei 3. **„Überschrift“** leer lassen, wenn darüber ein eigener Block „Überschrift“ steht; **„Blog-Titel als Überschrift“** (erscheint bei leerem Feld) zeigt stattdessen den Namen des Blogs. Der Link **„Alle Beiträge“** lässt sich ausblenden, umbenennen („Text des Links“) und als Button zeigen („Button-Stil“, „Button-Größe“; Standard Textlink). |
| Team und Fachleute | Personen mit Porträt, Name, Rolle, Qualifikation, kurzem Text und optionalem Link, je Person ein Unterblock **„Person“**. Ohne Porträt steht der Anfangsbuchstabe auf der Bildfläche. **„Darstellung“**: „Spalten“ (Standard) oder **„Ausweis“** – je Person eine Karte mit Foto links, rechts der Name groß und darunter „Rolle“ und „Qualifikation“ als beschriftete Zeilen („Aufgabe“, „Ausbildung“), unten der Text; zwei Karten je Reihe, am Handy eine. Leere Felder entfallen samt Zeile. **„Bild-Seitenverhältnis“** (nur bei „Spalten“): 1 : 1, 4 : 5, 3 : 2 oder 16 : 9, wie bei Blogbeiträgen und Kollektionsliste; im Ausweis füllt das Foto die Höhe der Karte. Ohne Personen im Shop ausgeblendet. |

### Buttons & Aktionen

| Block | Zweck |
|---|---|
| Button | Link als Button („Primär“, „Sekundär“, „Tertiär“) oder Textlink; „Größe“ „Normal“ oder „Klein“, **„Breite“** „Nach Text“ (Standard) oder „Volle Breite“ (füllt die Spalte bzw. die Handybreite; nicht beim Textlink). Aussehen des Tertiär-Buttons unter Theme-Einstellungen → „Buttons“. **„Produkt“** und **„Preis hinter der Beschriftung“**: zeigt den Preis oder den Abo-Preis des Produkts groß in einem eigenen Feld am Ende des Buttons, beim Abo-Preis dazu das Lieferintervall klein unter der Beschriftung. In sehr schmalen Spalten rutscht der Preis unter die Beschriftung. Kleine Buttons, „Tertiär“ und Textlink nennen beides in einer Zeile („Abonnieren · 22,41 € · Alle 30 Tage“). Ohne eigenen Link führt der Button zum Produkt. |
| Countdown | Zeit bis zu einem Datum; danach ausgeblendet oder mit Ersatztext. **„Ende“**: „Einmalig (Datum)“, „Jede Woche“ (Wochentag und Uhrzeit, z. B. Sonntag 23:59), „Jedes Monatsende“ (Uhrzeit) oder „Alle N Tage ab Datum“ (erstes Ende als Datum, „Abstand in Tagen“). Wiederkehrende Enden laufen nie ab: Bei 0 beginnt der Zähler mit dem nächsten Termin. Alle Zeiten gelten in der Zeitzone des Shops. Ein nicht lesbares Datum (Format `JJJJ-MM-TT HH:MM`) oder eine nicht lesbare Uhrzeit (`HH:MM`) blendet den Block aus; im Editor steht dann ein Hinweis. **„Ausrichtung“**: „Wie die Gruppe“ (Standard; in einer Gruppe folgt der Countdown ihrer Ausrichtung), links, mittig oder rechts. **„Darstellung“**: „Zahlen mit Einheit“ (Standard) oder **„Zahlenfelder“** – drei gleich breite Felder in Tinte mit den Ziffern groß in der Leitfarbe, die Einheit darunter (auf einem dunklen Schema Felder in der Leitfarbe) – oder **„Zeile“**: die Beschriftung links, rechts die Restzeit mit kurzen Einheiten („5 T 19 h 38 min“) auf einer Fläche in der Leitfarbe. Tragen Sie zu „Zahlenfelder“ einen **„Beginn“** ein (Format wie beim Enddatum, nur bei „Einmalig“), zeigt ein Füllbalken, wie viel von der Laufzeit noch übrig ist: Die Restzeit steht darin, Beginn und Ende stehen darunter. Der Balken rechnet mit der wirklichen Laufzeit; tragen Sie deshalb den echten Beginn Ihrer Aktion ein. Ohne Enddatum erscheint der Countdown im Shop nicht. |
| Laufband | Durchlaufende Textzeile; steht still bei reduzierter Bewegung und hat einen Pause-Button. **„Geschwindigkeit“** Langsam (Standard), Normal oder Schnell. Wie der Pause-Button aussieht (Symbol oder Text), stellen Sie unter Theme-Einstellungen → „Animation“ → „Laufband“ ein. Die Meldungen stehen in der Überschriften-Schrift in Versalien, getrennt durch „●“. |

### Medien

| Block | Zweck |
|---|---|
| Bild | Einzelbild mit Seitenverhältnis (2 : 3 bis 3 : 1), Einpassung, **„Bildausrichtung“** für den Ausschnitt und optionalem Link. **„Bildunterschrift“**: ein kurzer Satz unter dem Bild; das Foto macht ihm unten links Platz, kein Text liegt auf dem Bild. Auf schmalen Bildern und bei langem Text (ab rund 60 Zeichen) steht er darunter. |
| Bild mit Text | Bild und Textfläche nebeneinander oder untereinander; die Textfläche nimmt weitere Blöcke auf (Überschrift, Text, Button …). Sie übernimmt das Farbschema des Abschnitts; mit **„Eigenes Farbschema für die Textfläche“** bekommt sie ein eigenes. Mit **„Video statt Bild“** läuft in der Bildfläche ein stummes Endlos-Video wie beim Hintergrundvideo des Abschnitts (Start erst sichtbar, Knopf zum Anhalten, bei „Bewegung reduzieren“ nur Standbild); das Bild dient dann als Standbild. **„Bild am Handy“**: eigenes Bild für Bildschirme unter 750 px, z. B. im Hochformat; mit Seitenverhältnis „Original“ hat die Bildfläche am Handy dessen Format. Darstellung: Seitenverhältnis (2 : 3 bis 3 : 1) oder **„Bildhöhe“** am Bildschirm (ein Drittel, halb, drei Viertel; ab 750 px Breite), **„Breite der Bildspalte“** (ein Drittel bis zwei Drittel) und **„Bildausrichtung“** (ein in Shopify gesetzter Fokuspunkt hat Vorrang). **„Form des Fotos“** „Schild“ gibt dem Foto die Form Ihres Stils: Mit dem Stil-Schalter „Preisschild“ → „Anhänger“ wird es ein Papieranhänger mit Loch und Faden, sonst eine Seite ganz rund oder, ohne runde Ecken, ein Balken über dem Foto. Loch und Faden liegen nie auf Text; ist kein Platz für den Faden, bleibt nur das Loch. Verwenden Sie die Form höchstens einmal je Seite und wählen Sie ein Foto, bei dem an der Lochseite (zum Text hin) nichts Wichtiges liegt. Ein eigenes Farbschema färbt dann den ganzen Aufmacher; „Parallax“ ist dabei aus. Unter „Bewegung“: **„Parallax“** (wie Theme-Einstellungen, an oder aus; „An“ wirkt auch, wenn die Animationen in den Theme-Einstellungen ausgeschaltet sind, nie bei „Bewegung reduzieren“, siehe [Animation](08-animation.md#theme-einstellungen-animation)) und **„Text-Animation der Textfläche“** – „Automatisch“ zeigt den Text des Aufmachers ganz oben (mit „Sofort laden“) ohne Verzögerung. |
| Bild mit Markierungen | Bild mit nummerierten Punkten („Markierung“), je Punkt ein Produkt oder ein eigener Eintrag (Titel, Text, Link). Ein Klick auf den Punkt öffnet eine Karte mit Bild, Name, Preis, Grundpreis und optional Schnellkauf; am Handy steht stattdessen eine nummerierte Liste (Legende) unter dem Bild. Jeder Eintrag ist als Ganzes ein Link. **„Legende anzeigen“** (Standard an) aus: Die Liste entfällt, die Punkte öffnen ihre Karte auch am Handy direkt am Bild. **„Alle Produkte in den Warenkorb“** macht aus Legende und Einkauf eine Liste: Produkte mit der Nummer ihres Punkts, Varianten als Schalter, Preis, Grundpreis und Häkchen, am Ende Punkte ohne Produkt als Text, darunter Gesamtpreis und ein Knopf für alle. Ein Punkt hebt seine Zeile hervor. Mit „2 Spalten“ oder „3 Spalten“ steht die Liste neben dem Bild, und das Bild wird so hoch wie sie, höchstens so weit, dass jeder Punkt zu sehen bleibt. Position je Punkt mit „Waagerecht“/„Senkrecht“ in %, dazu optional eine „Beschriftung“ und das „Farbschema der Punkte“. **„Anordnung“** „2 Spalten“ bzw. „3 Spalten“ stellt die Legende ab 750 px Breite neben das Bild (ein Punkt springt zu seinem Eintrag). „Linien“ zeigt die Einträge ab 900 px Breite links und rechts neben dem Bild, eine dünne Linie führt vom Punkt zu seinem Text – für höchstens vier Punkte je Seite und Texte von zwei, drei Zeilen; schmaler und mit mehr Punkten steht die nummerierte Liste; bei „Bild, Karte am Punkt“ steht die Legende nur am Handy unter dem Bild, am Desktop öffnen die Punkte ihre Karte – „Legende anzeigen“ wirkt dort also nur am Handy. **„Spalten der Legende“** zeigt die Einträge in 1, 2 oder 3 Spalten – in der Legende neben dem Bild und in der Liste „Alle Produkte in den Warenkorb“ (nur dann sichtbar); jede Spalte bleibt mindestens etwa 240 px breit (neben dem Bild 160 px, in der Einkaufsliste 320 px), am Handy steht eine Spalte. **„Darstellung“** „Kacheln“ zeigt die Einkaufsliste stattdessen als gleich hohe Kacheln mit Spalten nach Breite („Spalten der Legende“ gilt dann für diese Liste nicht). Seitenverhältnis und **„Bildausrichtung“** wie beim Bild. |
| Video | Video aus Shopify oder YouTube/Vimeo. Zuerst steht nur das Vorschaubild da, unten in der Ecke mit einem großen Startknopf und dem **„Text neben dem Startknopf“** (leer: „Video abspielen“). Ein Klick irgendwo auf das Bild startet; externe Videos laden erst dann. Bei YouTube und Vimeo tragen Sie das **„Vorschaubild (YouTube/Vimeo)“** ein, ein Video aus Shopify bringt seines mit (ändern unter Inhalte → Dateien). Mit **„Stumm in Schleife abspielen“** läuft ein Video aus Shopify von selbst, ohne Startknopf. Neu eingefügt mit einem Beispielvideo von Shopify – Link ersetzen. |
| Logo-Leiste | Logos von Partnern oder Presse, auf Wunsch einfarbig in Textfarbe. **„Automatisch durchlaufen“** für lange Listen: Die Logos laufen langsam und endlos durch („Geschwindigkeit“ Langsam, Normal oder Schnell), halten beim Überfahren, bei Tastaturfokus und mit dem Pause-Button an und stehen bei reduzierter Bewegung still. **„Ausrichtung“** links, mittig (Standard) oder rechts; sie gilt auch in einer Gruppe (die Logo-Leiste folgt der Gruppe nicht) und wirkt nicht beim Durchlaufen. Den Pause-Button stellen Sie wie beim Laufband unter Theme-Einstellungen → „Animation“ → „Laufband“ ein. |
| Video-Reels | Kurze Hochkant-Videos in einer Reihe. Steht **„Sichtbare Elemente auf kleinen Bildschirmen“** auf 1, ist ein Video am Handy etwas schmaler als der Bildschirm: Das nächste schaut am Rand hervor und lädt zum Wischen ein. Ein Klick öffnet das Video mit Ton im Vollbild. Bei „Bewegung reduzieren“ und im Datensparmodus spielen die Videos nicht von selbst. |

### Layout

| Block | Zweck |
|---|---|
| Gruppe: untereinander / Gruppe: nebeneinander | Block „Gruppe“: fasst Blöcke zusammen, optional mit Rahmen und eigenem Farbschema. |
| Spalten | Gleich breite Spalten, die auf kleinen Bildschirmen umbrechen. |
| Karussell | Waagerecht blätterbare Reihe beliebiger Blöcke; von selbst blättert sie nur mit **„Weiterblättern“** (Standard „Aus“). **„Position der Steuerung“**: „Unter den Folien“ (Standard) mit Pfeilen und Zähler, „Auf den Folien“, „Auf den Folien, nur am Handy“ oder „In der Ecke“. Mit „In der Ecke“ macht die letzte sichtbare Folie unten rechts Platz für die Pfeile, der Zähler entfällt, und Zitate liegen auf hellen Karten mit dem Namen als Schild. Das passt zu Zitaten und Bildern; für Folien, die unten rechts selbst einen Knopf haben (Produktkarten, Videos), wählen Sie „Unter den Folien“. Die Scrollleiste des Browsers ist ausgeblendet (Pfeile, Wischen und Tastatur bleiben); **„Fortschrittsanzeige“** zeigt wahlweise eine dezente „Leiste“ oder „Punkte“ unter den Folien (Standard „Keine“). Unter **„Zitate“** legen **„Schriftgröße“** und **„Schriftdicke“** das Aussehen aller Zitate darin fest. |
| Trennlinie | Horizontale Linie zwischen Inhalten. |
| Leerraum | Zusätzlicher Abstand in der gewählten **„Größe“**. **„Richtung“**: „Automatisch“ (in einer Gruppe „Nebeneinander“ ein waagerechter Abstand, sonst ein senkrechter), „Vertikal (Höhe)“ oder „Horizontal (Breite)“. „Horizontal (Breite)“ wirkt nur in einer Gruppe „Nebeneinander“; anderswo hat der Leerraum dann keine Höhe. |
| Brotkrumen | Pfad zur aktuellen Seite, z. B. Startseite › Kollektion › Produkt; am Handy ein Schritt zurück zur Ebene darüber. |

### Aufklappen & Tabs

| Block | Zweck |
|---|---|
| Aufklappbare Inhalte | Aufklappbare Einträge. **„Immer nur ein Eintrag offen“** schließt beim Öffnen die anderen (Standard aus). Auch auf der Landingpage ohne Kopfzeile. |
| FAQ | Fragen und Antworten zum Aufklappen, mit strukturierten Daten für Suchmaschinen. „Gliederungsebene (SEO)“ und **„Größe“** der Überschrift (sechs Stufen wie bei den übrigen Blöcken; „Sehr groß“ passt für Fragengruppen auf der FAQ-Seite) sowie „Sprungmarke“ wählbar; ohne Fragen im Shop ausgeblendet. |
| Themenliste | Rahmen für mehrere Blöcke „FAQ“ oder „Aufklappbare Inhalte“. Links steht eine Liste der Themen, rechts stehen die Fragen in einer Spalte. Die Liste entsteht aus den Überschriften der Blöcke darin; ein Klick springt zum Thema. Ab 800 px Breite bleibt sie beim Scrollen stehen und zeigt das Thema, das gerade gelesen wird; am Handy steht sie über den Fragen. Sie erscheint ab zwei Themen. Zwischen die Fragen können Sie auch andere Blöcke setzen, z. B. ein Bild oder einen Button. |
| Registerkarten (Tabs) | Inhalte in Tabs; ein Tab kann an ein Produkt-Metafeld gebunden werden und weitere Blöcke enthalten. **„Abstand nach unten“** je Tab: Abstand unter dem Inhalt und zwischen weiteren Blöcken, z. B. vor „Produkte aus Kollektion“ (Standard Mittel). |
| Info-Popup / Info-Popup: Tabelle / Info-Popup: Dosiertabelle / Info-Popup: Größentabelle | Link, Button oder Zeile mit Kurzantwort öffnet ein Fenster mit Inhalt aus Text, einer Seite oder einem Produkt-Metafeld – z. B. eine Größentabelle. Ersetzt Größentabellen-Apps. Siehe [Produktseite](06-product-page.md#info-popup-größen-und-dosiertabelle). |

**Aussehen aller Aufklapper** („Aufklappbare Inhalte“, „FAQ“ und die aufklappbaren Produkt-Blöcke): eine Liste mit starker Linie oben und einer feinen Linie je Zeile, links der Titel, rechts das Plus, offen ein Minus. Blöcke, die direkt untereinander stehen, teilen sich ihre Linien und wirken wie eine Liste. Die Art der starken Linie wählen Sie unter **Theme-Einstellungen → „Stil“**, ebenso, ob rechts ein Plus oder ein Pfeil steht. Das Öffnen ist dezent animiert, außer bei „Bewegung reduzieren“. Die Filter auf Kollektions- und Suchseiten sehen gleich aus.

### Vorteile & Vergleich

| Block | Zweck |
|---|---|
| Icon mit Text | Ein Symbol mit Überschrift und Text, z. B. als Kachel in „Spalten“. **„Icon-Quelle“** wie beim Block „Text“: „Icon-Bibliothek“ (Standard), „Eigenes Bild“, „Freitext“ oder „Kein Icon“, dazu **„Icon-Farbe“**. Die Einstellungen stehen unter den Überschriften „Icon“, „Inhalt“, „Anordnung“ und „Kachel“. Steht das Icon neben dem Text („Anordnung“ nebeneinander oder am Handy nebeneinander), richtet **„Vertikale Ausrichtung des Icons“** es oben (Standard), mittig oder unten zum Text aus. **„Icon neben Überschrift, Text darunter“** stellt Icon und Überschrift in eine Zeile, den Text über die volle Breite darunter. **„Schild“** macht die Kachel selbst zum Schild in der Form Ihres Stils: Papieranhänger mit Loch (Stil-Schalter „Badges am Foto“ → „Papieranhänger“; das Loch ersetzt das Icon), ohne runde Ecken eine Etikettzeile mit dunkler Zelle fürs Icon, sonst eine weiche Karte. In „Spalten“ sind alle Schilder gleich hoch; bei Etikettzeilen ergibt der Spaltenabstand „Keiner“ einen gemeinsamen Rahmen. „Kachel-Hintergrund“ färbt das Schild, sonst gilt er wie oben unter [Kachel-Hintergrund](#das-prinzip). |
| Vorteilsliste (USPs) | Kompakte Liste mit Icons, z. B. unter den Kauf-Buttons; Einträge aus einem Produkt-Metafeld oder als Unterblöcke „Vorteil“; „Kachel-Hintergrund“ gilt für alle Vorteile. **„Darstellung“**: „Liste“ (Standard), **„Leiste mit Quadraten“** oder **„Leiste mit Icons“** – alle Vorteile in einer Zeile zwischen Linien, in der Daten-Schrift, davor ein kleines Quadrat in der Leitfarbe bzw. das Icon; am Handy zwei mal zwei. In einem Abschnitt mit „Volle Breite“ laufen die Linien bis an den Rand, der Text beginnt am Seitenrand. „Anordnung“, „Spalten auf großen Bildschirmen“ und „Icon und Text zentrieren“ gelten nur für „Liste“. |
| Vergleichstabelle | Zwei Spalten im Vergleich; „ja“/„nein“ werden zu ✓ und –. „Spaltenabstand“ und „Zeilenabstand“ einstellbar. |
| Zeitleiste | Abfolge von Schritten mit Zeitpunkt, z. B. Ablauf einer Bestellung oder eines Abos. **„Darstellung“**: „Linie“ (Standard) – kurze Zeitpunkte stehen groß auf der Linie, bis zwei Zeichen im Kreis („1“), bis 14 Zeichen als Schild („Tag 30“); beim Scrollen füllt sich die Linie, und die erreichte Station steht in der Leitfarbe. Ist ein Zeitpunkt länger als 14 Zeichen, zeigen alle einen Punkt, der Zeitpunkt steht dann über dem Text. Achten Sie in Übersetzungen auf dieselbe Länge. Oder **„Schritte“** – der Zeitpunkt groß in der Überschriften-Schrift, am Handy je Schritt eine Zeile (Zeitpunkt links, Text rechts), auf breiten Bildschirmen alle Schritte nebeneinander; auf einem dunklen Schema steht der Zeitpunkt in der Leitfarbe. Unter **„Füllbalken“** zeigt **„Füllbalken über den Einträgen zeigen“** einen großen Balken, z. B. ein Abo-Intervall: **„Füllung bis“** und **„Höchstwert“** (gleiche Einheit, z. B. 27 von 30 Tagen), **„Text im Balken“**, **„Marke am Anfang“** und **„Marke am Ende“**. Die Werte sind ein festes Beispiel, keine Angabe über den Vorrat eines Kunden; bei Höchstwert 0 entfällt der Balken. |
| Zähler-Leiste | Kennzahlen ohne Produktbezug, z. B. „12.500 · Bestellungen im Jahr“, „48 h · Versandzeit“. Je Wert ein Unterblock **„Zähler“** mit „Wert“ (Zahl mit Einheit, Text davor und danach erlaubt) und „Beschriftung“. Die Werte stehen in der Überschriften-Schrift, die Beschriftung in der Daten-Schrift. Einstellungen: **„Darstellung“** – „Linien“ (Linie oben, feine Linien zwischen den Werten) oder „Zellen mit Rahmen“ (jeder Wert in einer Zelle mit 1-px-Rand, wie die Kennzahlen der Produktseite; dazu **„Letzte Zelle in der Leitfarbe“**, nur einmal je Bildschirm verwenden) oder **„Regal“** (die Zahlen stehen sehr groß auf einer Linie über die ganze Seite, die Beschriftung darunter in normaler Schrift; die Größe richtet sich nach dem längsten Wert und der Zahl der Werte, Größe, Ausrichtung und Hintergrund entfallen dann; am besten mit zwei bis fünf kurzen Zahlen), „Größe der Werte“ (Klein wie die Kennzahlenleiste bis Sehr groß), „Beschriftung“ über (Standard) oder unter dem Wert, „Ausrichtung“ („Wie die Gruppe“ als Standard, am Anfang, mittig oder am Ende), „Kachel-Hintergrund“ für alle Zähler, „Spalten am Handy“, „Linie oben“ und **„Beim Erscheinen hochzählen“**: Die Zahl zählt von 0 hoch, sobald die Leiste ins Bild scrollt – nur unterhalb des ersten Bildschirms und nie bei „Bewegung reduzieren“; Tausender- und Dezimalzeichen bleiben wie eingegeben. Ohne JavaScript steht der Endwert da. **„Wert aus“** am Zähler: „Eigener Text“ (Standard) oder aus einem gewählten Produkt die Reichweite, der Preis pro Tag bzw. Portion oder derselbe Preis im Abo – gerechnet wie auf der Produktseite; solche Werte zählen nicht hoch und entfallen, wenn dem Produkt Portionen oder ein Abo-Plan fehlen. |
| Portionsband | Eine Packung als Reihe von Portionen: verbrauchte leer, übrige voll, die nächste im Rahmen (Text frei, z. B. „Heute“; leer = kein Rahmen). **„Anzahl Portionen“** (2–60) und **„Davon verbraucht“**; die Spalten wählt der Block selbst (30 Portionen: 15 × 2 am Desktop, 10 × 3 am Handy). **Bilder:** „Portion leer“ und „Portion voll“, freigestellt und im selben Format – das volle Bild liegt über dem leeren. Mit nur einem Bild erscheinen verbrauchte Portionen blass, ohne Bilder zeichnet das Theme einen Löffel in den Farben des Schemas. **„Bild am Ende“** (z. B. die nächste Packung) mit Schild und Textzeile: am Desktop eine eigene Spalte rechts, am Handy unter dem Raster. **„Legende“** darunter mit Text am Anfang, „… verbraucht · … übrig“ und der Textzeile vom Ende. **„Beim Laden einmal abspielen“**: Die Portionen leeren sich der Reihe nach (höchstens rund 3,5 Sekunden, keine Schleife); mit „Bewegung reduzieren“ und im Editor steht sofort der Endzustand. Screenreader lesen einen Satz („27 von 30 Portionen verbraucht“) statt jeder Portion. In einem Abschnitt mit Breite „Volle Breite“ läuft das Band randlos mit Linien oben und unten. Die Zahlen stellen Sie selbst ein; sie ändern sich nicht von Tag zu Tag. |
| Abo in Schritten | Oben ein Beispielkalender, darunter der Ablauf des Abos als kurze, nummerierte Schritte, je Schritt ein Unterblock **„Schritt“** mit Titel, Text und Icon. **„Beispielkalender zeigen“** (Standard an) zeigt heute und die nächsten Lieferungen (**„Anzahl Lieferungen“**) mit großem Datum, gerechnet ab dem Tag des Seitenaufrufs – ein Beispiel, keine Lieferzusage. Auf Produktseiten mit Portionsangabe steht unter jedem Datum ein Füllbalken: dunkel bis zur nächsten Lieferung, hell die Reserve der Packung („68 Tage Vorrat“, „nächste nach 60“). Ohne Kalender stehen die Schritte in Spalten mit Icon. Den Abstand stellen Sie passend zu Ihrem häufigsten Abo-Plan ein: **„Einheit des Abstands“** „Wochen“ (Standard) mit **„Abstand in Wochen“** (1–12) oder „Tage“ mit **„Abstand in Tagen“** (10–120). Bei „alle 30 Tage“ zeigt „Tage“ mit 30 genau 30, 60 und 90 Tage; vier Wochen sind nur 28 Tage. **„Hinweis“** (steht darunter) für Sätze wie „Jederzeit pausieren oder kündigen“. |
| Kundenstimmen | Mehrere Stimmen aus dem Editor, je Stimme ein Unterblock **„Kundenstimme“** mit Text, Name, „Zusatz, z. B. Ort“, „Sterne“ (0 blendet sie aus) und optional einem Produkt. **„Anordnung“**: „Wand“ (Karten in Spalten), „Reihe“ (eine Zeile zum Wischen) oder „Eine groß“: Die erste Stimme steht groß auf der Leitfarbe, die übrigen stehen als Zeilen daneben, am Handy darunter. Setzen Sie dafür Ihre stärkste Stimme an den Anfang, am besten mit höchstens 200 Zeichen; ihre Schriftgröße richtet sich nach der Länge. Hat sie ein Produkt, steht dessen Packung unten in der Fläche. **„Als verifizierten Kauf kennzeichnen“** nur ankreuzen, wenn Sie den Kauf belegen können. Die Stimmen sind Ihr eigener Text und stehen deshalb nicht in den strukturierten Daten; Bewertungen aus einer App zeigt der Block „Bewertungssterne“. |
| Presse und Auszeichnungen | Karten mit Logo oder Name der Quelle, kurzem Zitat, „Datum oder Anlass“ und Link zum Artikel, je Eintrag ein Unterblock **„Pressestimme“**. Nur Logos in einer Reihe zeigt der Block „Logo-Leiste“. |
| Nachhaltigkeits-Bilanz | Vergleiche „vorher gegen nachher“ als zwei dicke Balken übereinander, z. B. Verpackung je Dose gegen Verpackung je Nachfüllbeutel. Namen und Werte stehen in den Balken; was gespart wird, ist die gestrichelte Lücke mit der Prozentzahl. Ist die Lücke schmal, steht die Zahl rechts daneben; ist der zweite Wert größer, gibt es keine Lücke. Je Vergleich ein Unterblock **„Vergleich“** mit Bezeichnung, Einheit und zwei Werten. Das Theme rechnet nur das Verhältnis; tragen Sie nur Zahlen ein, die Sie belegen können. |

### Formulare

| Block | Zweck |
|---|---|
| Kontaktformular | Shopify-Kontaktformular, anpassbar. Die Felder bilden ein Blatt: Die Bezeichnung steht im Feld und bleibt beim Schreiben sichtbar, der Knopf schließt das Blatt ab. Ob die Felder aneinanderstoßen oder einzeln stehen, folgt Theme-Einstellungen › „Stil“ › **„Auswahlzeilen“**; das Kommentarformular im Blog sieht genauso aus. Freiwillige Felder tragen den Zusatz „(optional)“, alle anderen sind Pflicht. Name, Telefon und Nachricht lassen sich einzeln zeigen und zur Pflicht machen, die E-Mail-Adresse ist immer Pflicht. Eigene Felder sind Unterblöcke **„Formularfeld“**: Text, mehrzeiliger Text, Auswahlliste, Ankreuzfeld, Datum, Zahl oder Telefonnummer, mit Hilfetext, auf Wunsch als Pflichtfeld und in halber Breite (zwei halbe Felder stehen nebeneinander, sobald Platz ist). Jede Antwort steht mit ihrer Bezeichnung in der E-Mail an Ihren Shop. Dazu **„Einleitung“**, **„Beschriftung des Buttons“**, **„Betreff im Text der E-Mail“** (die Betreffzeile selbst lässt Shopify nicht ändern) und **„Text nach dem Absenden“**. **„Bestätigung zeigt“** ergänzt Datum und Uhrzeit oder eine Kopie der Angaben zum Drucken; die Bestätigung steht dann an der Stelle des Formulars. Nach einem Fehler bleiben alle Eingaben stehen. Eine E-Mail an den Absender verschickt Shopify nicht. Fertige Seiten: Vorlagen `page.contact`, `page.withdrawal` und `page.cancellation`. |
| Newsletter-Anmeldung | E-Mail-Feld für Shopify-Kunden mit wählbaren Kunden-Tags. **„Darstellung“**: „Feld“ (Standard, auch für Popups) oder „Linie“ für einen eigenen Abschnitt: Die Adresse steht groß in der Überschriften-Schrift auf einer Linie, der Button an ihrem Ende. Dazu passt eine Überschrift in „Sehr groß“ oder „Riesig“. |
| Produktfinder | Eine Frage mit Antworten, die auf Kollektionen oder Seiten verlinken, oder mehrere Fragen nacheinander („Frage“ mit „Antworten“). Bei einer Frage zeigt **„Bilder zeigen“** die Antworten als Kacheln: das Bild der Antwort oder ihrer Kollektion, der Name in der freien Ecke. Hat eine Antwort kein Bild, bleibt es für alle bei der Liste; im Theme-Editor sagt das ein Hinweis. Im Stil „Etikett“: links Etikett-Zeile, „Frage 1 von 3“ mit schmalem Füllbalken und die Überschrift groß, rechts die Antworten als Zeilen mit Kästchen – Name fett, die **Beschreibung** der Antwort als Stichworte rechts in der Daten-Schrift; die gewählte Zeile steht in der Leitfarbe mit gefülltem Kästchen. Am Handy untereinander. Die Vorlage „Produktfinder“ beginnt auf Farbschema 2 (Karton). Je Frage **„Ausrichtung der Antworten (vertikal)“** (oben, mittig, unten): Lage von Kästchen und Text, wenn eine Zeile mehrzeilig wird. **Darstellung „Satz“:** Die Fragen stehen als ein Satz in der Überschrift, jede Antwort als Schild zum Aufklappen (am Handy als Blatt von unten), die Treffer direkt darunter. Im Feld **„Satzvorlage“** steht `[1]`, `[2]`, `[3]` für die erste, zweite, dritte Frage; Satzzeichen direkt hinter dem Platzhalter bleiben am Schild. Je Frage legt **„Vorausgewählte Antwort“** fest, was beim Laden gewählt ist. Passt nichts auf alle Antworten, zeigt der Block die nächsten Treffer und sagt, welche Frage er dafür weggelassen hat. Halten Sie Antworten kurz (bis etwa 18 Zeichen); längere werden kleiner gesetzt und brechen um. Den Satz und die Antworten übersetzen Sie in „Translate & Adapt“ mit denselben Platzhaltern. Bei mehr als 50 Produkten in der Kollektion kommen die ersten Treffer kurz nach dem Laden. |

### Produkte & Kollektionen

| Block | Zweck |
|---|---|
| Produkte aus Kollektion | Produktkarten einer Kollektion als Raster. **„Darstellung am Handy“**: „Raster“ (Standard) oder „Wischreihe“ – unter 750 px eine Zeile zum seitlichen Wischen. **„Karten-Detail“** legt fest, wie viel die Karten zeigen, siehe [Kollektionen](05-collections.md#produktkarten). Unterblock **„Brecher-Kachel“** für eine Aktions-Kachel im Raster, siehe [Kollektionen](05-collections.md#brecher-kachel). |
| Hervorgehobenes Produkt | Ein gewähltes Produkt mit Galerie (Standard „Slider“, wahlweise „Raster“), Preis, Varianten, Kaufoptionen und Kauf-Buttons auf jeder Seite; jeder Teil ist schaltbar. **„Darstellung“** „Karte“ bringt Packung, Kennzahlen, Größe, Kaufart und Knopf auf einen Bildschirm. **„Aufteilung Bild / Inhalt“** (Standard wie die Produktseite, oder fest 50 / 50 bis 33 / 67) bringt die Galerie bündig mit Spalten darunter; **„Position der Medien“** „Rechts“ tauscht Galerie und Kaufbereich. Auch als Abschnitt-Vorlage. Siehe [Produktseite](06-product-page.md#hervorgehobenes-produkt). |
| Kollektionsliste | Kollektionen als Kacheln mit dem Namen in der freien Ecke des Fotos; leer gelassen alle Kollektionen mit Produkten. **„Spalten auf kleinen Bildschirmen“**: 2 (Standard) oder 1 für große Kacheln untereinander. **„Darstellung“** „Regal“ zeigt statt der Kacheln je Kollektion ein Regalbrett mit Namen, Packungen und Anzahl, siehe [Kollektionsliste](05-collections.md#kollektionsliste). Auf der Seite „Alle Kollektionen“ seitenweise. |
| Unterkollektionen | Unterkollektionen als Leiste: aus einem Kollektions-Metafeld, sonst aus einer festen Auswahl, sonst aus dem Menü. Siehe [Kollektionen](05-collections.md#unterkollektionen). |
| Set zusammenstellen | Kunden wählen mehrere Produkte einer Kollektion und legen sie gemeinsam in den Warenkorb. Bis zu 50 Produkte, gezählt werden nur bestellbare; lässt sich das Set damit nicht füllen, blendet sich der Block aus. **„Sichtbar“** legt fest, wie viele sofort zu sehen sind, die weiteren stehen unter „Weitere … anzeigen“. **„Variante“**: „Kundschaft wählt“ (Standard), „Erste verfügbare Variante“ oder „Variante mit Optionswert“ (z. B. `100 g`; Produkte ohne diesen Wert nehmen die erste verfügbare Variante, ist der Wert ausverkauft, entfällt das Produkt). Jedes Produkt steht als gleich hohe Zeile Bild – Name, Varianten als Schalter, Preis und Grundpreis – Menge, auch am Handy (ab drei Optionen eine Auswahlliste). **„Darstellung“**: „Zeilen“ (Standard) oder „Kacheln“ (Bild, Name, Preis, Varianten, Menge untereinander; Spalten nach Breite). Unten im Fenster sehen Kunden, wie sich das Set füllt: je Stück der Mindestmenge ein Platz, daneben „2 von 3“, die Summe und der Knopf. **„Set im Abo anbieten“** (Standard aus) ergänzt die Wahl zwischen Einmalkauf und Ihren Abo-Plänen für das ganze Set. Siehe [Set zusammenstellen](07-cart-and-checkout.md#set-zusammenstellen). |
| Erneut bestellen | Letzte Bestellung angemeldeter Kunden mit einem Klick erneut in den Warenkorb. Ist von einem Artikel weniger da als damals, nennt die Liste die Menge, die heute geht. **„Restreichweite zeigen“** (Standard aus) schätzt je Artikel, wie lange er noch reicht: Die Packung ist so weit gefüllt, daneben stehen groß die Tage. **„Reihenfolge“** stellt das Dringendste nach oben. **„Darstellung“** „Kurzer Hinweis“ zeigt statt der Liste nur den Artikel, der als Nächstes ausgeht. Siehe [Erneut bestellen](07-cart-and-checkout.md#erneut-bestellen). **„Im Editor mit Beispieldaten zeigen“** (Standard aus) zeigt im Theme-Editor eine Beispielbestellung mit bis zu drei Produkten Ihres Shops, damit Sie die Gestaltung sehen; im Shop erscheinen nie Beispieldaten. |
| Regal | Packungen auf einem Brett, darunter je ein Preisschild (Preis pro Tag bzw. pro Einheit aus „Preis pro“, berechnet aus den Portionen; ohne Portionen der Produktpreis). Unterblöcke **„Packung“** (Produkt, wahlweise eigenes Bild, z. B. eine freigestellte Packung; **„Am Handy ausblenden“**; **„Sofort laden“** für das Regal ganz oben) und **„Lücke“** (ein festes Beispiel mit dem hervorgehobenen Schild in der Leitfarbe). **„Bildhintergrund“**: „Freigestellt“ für Bilder ohne Hintergrund (PNG oder WebP mit Transparenz, Packung unten im Bild) oder „Mit Hintergrund“ (jedes Bild als Kachel). Steht eine Lücke im Regal, erscheint darüber der Hinweis **„Beispiel“**. Form von Brett und Schildern über [Theme-Einstellungen › Stil](01-getting-started.md). Auch als Abschnitt-Vorlage **„Regal-Aufmacher“** mit großer Überschrift, Text und zwei Buttons. **„Kollektion“**: Hat das Regal keine eigenen Packungen, stehen die ersten Produkte dieser Kollektion auf dem Brett (ohne Lücke), **„Anzahl Produkte“** drei bis sechs – so zeigt die 404-Seite Bestseller, ohne dass Sie Produkte einzeln wählen. **„Volle Breite nutzen“** verteilt die Packungen über die ganze Breite (am Handy drei), **„Namen auf den Schildern zeigen“** setzt den Produktnamen auf das Schild und den Preis groß darunter. Freigestellte Packungen stehen immer mit der Unterkante auf dem Brett, auch wenn das Bild durchsichtigen Rand hat. |
| Zuletzt angesehen | Zuletzt besuchte Produkte, nur im Browser des Besuchers gespeichert, höchstens 30 Tage und nur mit Einwilligung, siehe [Pflichtangaben](11-compliance.md#8-was-das-theme-im-browser-speichert). **„Darstellung“**: „Karten“ (Standard) oder **„Streifen“** – Bild, Name und Preis klein in einer Zeile unter einer kleinen Überschrift, am Handy zum Wischen; der Streifen lädt schneller als ganze Karten. Bei „Karten“ dazu „Darstellung am Handy“ und „Karten-Detail“ wie bei „Produkte aus Kollektion“; stehen nur zwei oder drei Karten in der Reihe, rückt die Überschrift ab 990 px links daneben. **„Im Editor mit Beispieldaten zeigen“** (Standard aus) zeigt im Theme-Editor Produkte Ihres Shops als Beispielkarten; im Shop nie. |
| Routine mit Produkten | Eine Routine in Schritten, je Schritt ein Produkt, alle mit einem Klick in den Warenkorb. Siehe [Produktseite](06-product-page.md#routine-mit-produkten). |
| Produktvergleich | Zwei bis vier Produkte nebeneinander, Zeile für Zeile. Siehe [Kollektionen](05-collections.md#produktvergleich). |
| Schnellbestellliste | Liste zum schnellen Bestellen vieler Varianten, z. B. für Geschäftskunden: das Produkt einmal, darunter je Variante eine Zeile mit Artikelnummer, Preis, Mengenpreisen und Mengenfeld. Eine Leiste am unteren Rand zählt mit (Anzahl und Summe) und legt alles zusammen in den Warenkorb; eine fixierte Kaufleiste weicht ihr so lange. Verfügbarkeit steht nur dort, wo etwas knapp oder ausverkauft ist. **„Bild anzeigen“** zeigt bei einer Kollektion das Produktbild. **„Quelle“**: „Varianten des aktuellen Produkts“ oder „Produkte einer Kollektion“ (mit Seitenzahlen, **„Produkte pro Seite“**). Hat das aktuelle Produkt nur eine Variante, bleibt die Liste ausgeblendet. **„Bestellung per Liste einfügen“** (nur bei einer Kollektion): Kunden fügen Zeilen wie „Artikelnummer; Menge“ ein; durchsucht werden die ersten 50 Produkte der Kollektion. Ausverkaufte Varianten und Produkte, die es nur im Abo gibt, haben kein Mengenfeld. |

Wie Produktkarten in allen Rastern aussehen (Bildbewegung beim Überfahren, Varianten auf der Karte, Bewertungssterne, Badges), stellen Sie zentral ein: [Kollektionen und Produktkarten](05-collections.md#produktkarten).

### Produkt: Kauf

Die drei Produkt-Kategorien zeigen Daten des aktuellen Produkts und wirken nur auf Produktseiten. Außerhalb zeigt der Editor den Hinweis „Zeigt Daten des Produkts – wirkt nur auf Produktseiten.“ Für ein Produkt auf anderen Seiten nehmen Sie **„Hervorgehobenes Produkt“**.

| Block | Zweck |
|---|---|
| Preis | Preis, Streichpreis, Grundpreis, optional Hinweis zu Steuern und Versand und Shop Pay Ratenzahlung (**„Shop Pay Ratenzahlung anzeigen“**, standardmäßig an; erscheint nur, wenn Shop Pay Ratenzahlung im Shop aktiv ist). |
| Variantenauswahl | Optionen als Kacheln, Zeilen oder Variantenbilder, mit Farbfeldern (Swatches; abschaltbar unter Theme-Einstellungen → „Produktdaten“ → **„Farbfelder anzeigen“**, gilt auch für Produktkarten und Filter). |
| Verwandte Produkte | Sorten, die Sie als eigene Produkte anlegen (Duft, Geschmack), als Auswahl vor der Variantenauswahl; jede führt auf ihre Produktseite. Braucht ein Metafeld, siehe [Produktseite](06-product-page.md#verwandte-produkte-sorten-als-eigene-produkte). |
| Kaufoptionen | Einmalkauf oder Abo mit Ersparnis und Lieferzeitleiste. |
| Kauf-Buttons | Menge, „In den Warenkorb“, dynamische Checkout-Buttons, Bestand, Vorbestellung, Benachrichtigung bei Verfügbarkeit; bei Geschenkgutscheinen „An jemand anderen senden“ mit E-Mail, Name, Nachricht und Versanddatum. |
| Mengenstaffel | Packungsgrößen oder Mengenrabatt mit Preis je Stufe. Beim Mengenrabatt wählbar: vorausgewählte Stufe und Stufen je Produkt aus einem Metafeld, siehe [Warenkorb und Kasse](07-cart-and-checkout.md). |
| Fixierte Kaufleiste | Kaufleiste beim Scrollen, sobald die Kauf-Buttons nicht mehr sichtbar sind. |
| Lieferdatum | Eine Zeile „bei dir bis Mi., 25.11.“ aus Bestellschluss, Bearbeitungszeit, Laufzeit und Feiertagen, optional mit Lieferzeit je Produkt und mit dem Bestand links daneben. Siehe [Produktseite](06-product-page.md#lieferdatum). |
| Abholung im Geschäft | Abholbarkeit als Zeile, wenn Abholung aktiviert ist; ab zwei Standorten mit der Liste zum Aufklappen. |
| Häufig zusammen gekauft | Produkt der Seite plus bis zu drei Ergänzungen mit Kontrollkästchen, Gesamtpreis und „Alle hinzufügen“. Siehe [Produktseite](06-product-page.md#häufig-zusammen-gekauft). |
| Versandkosten-Fortschritt | Balken mit „12,50 € bis Gratisversand“; auf Produktseiten zählt die gewählte Packung schon mit, auf anderen Seiten nur der Warenkorb. Die Schwelle kommt aus Theme-Einstellungen → „Warenkorb“ → **„Schwelle für kostenlosen Versand“**; bei `0` erscheint der Block nicht. Den Versandtarif legen Sie in Shopify an, siehe [Warenkorb und Kasse](07-cart-and-checkout.md#fortschrittsbalken-mit-stufen). |
| Häkchen „Vergleichen“ | Nimmt das Produkt in den Produktvergleich auf. Siehe [Kollektionen](05-collections.md#produktvergleich). |
| Reichweitenrechner | Rechnet aus, wie lange eine Packung reicht, und schlägt das passende Abo-Intervall vor. Mit „Aufklappbar“ eine Zeile in der Liste der Aufklapper. Siehe [Abo](10-subscriptions.md#reichweitenrechner-wie-lange-reicht-das). |
| Ersparnisrechner | Rechnet vor, was das Abo gegenüber dem Einmalkauf spart. „Aufklappbar“ wie beim Reichweitenrechner. Siehe [Abo](10-subscriptions.md#ersparnisrechner). |

### Produkt: Inhalte

| Block | Zweck |
|---|---|
| Produktbilder | Galerie mit Videos und 3D-Modellen; Raster, Untereinander, Mosaik oder Slider mit Vorschaubildern; Variantenbild und Vollbild. Siehe [Produktseite](06-product-page.md#produktbilder). |
| Produkttitel | Titel, optional Marke und Unterzeile. |
| Bewertungssterne | Sterne, Zahl und Anzahl aus den Standard-Metafeldern einer Bewertungs-App. Siehe [Produktseite](06-product-page.md#bewertungssterne). |
| Produktbeschreibung | Beschreibung aus dem Admin, optional einklappbar. |
| Kennzahlen | Portion, Portionen, Preis pro Tag bzw. Portion, Reichweite und bis zu zwei eigene Werte. Lange Werte wie „1 gestrichener Messlöffel“ werden automatisch kleiner und brechen notfalls um, statt überzulaufen. |
| Metafeld-Inhalt | Überschrift eingeben, Metafeld verknüpfen, Darstellung wählen (Text, Liste, Tabelle), optional aufklappbar („Aufklappbar“ erscheint erst mit Überschrift). Kurze Werte stehen gleich in der Zeile. Für alle Produktangaben ohne eigenen Block (Pflege, Material, Maße …). Siehe [Produktseite](06-product-page.md#metafeld-inhalt). |
| Set-Inhalt (Bundle) | Bestandteile eines festen Bundles, z. B. aus Shopify Bundles. |
| Etikett-Tafel | Vier Zahlen auf einen Blick in der Leitfarbe: Portion, Reichweite, Preis pro Tag und Preis im Abo (große Schlusszeile). **„Quelle“** „Produkt“ (leer = Produkt der Seite; folgt der gewählten Variante und dem Abo) oder „Eigene Zeilen“ (Unterblock **„Zeile“** mit Bezeichnung, Wert und „Als große Schlusszeile“). Optional mit Füllbalken. Bei eigenen Zeilen oder einem fest gewählten Produkt steht unten der Hinweis **„Beispiel“**. Form über [Theme-Einstellungen › Stil](01-getting-started.md) („Etikett“: Tafel, Banderole, Klarglas). |
| Füllbalken | Zeigt, wie lange eine Packung reicht und wann die nächste kommt, als gefüllten Balken mit Marken. **„Quelle“**: „Produkt: Reichweite und Abo-Intervall“ (Skala wie die Kaufoptionen: der ganze Balken ist die Packung der gewählten Variante, dunkel bis zur nächsten Lieferung, hell mit Teilstrichen die Reserve, z. B. „+15 Tage“; reicht die Packung nicht bis zur Lieferung, bleibt die Lücke bis „Tag 30: nächste Lieferung“ leer; ohne Abo voller Balken mit dem Vorrat) oder „Eigene Werte“ (Füllstand, Höchstwert und drei Marken frei; mit **„Text der Reserve“** steht der Rest hinter dem Füllstand als helle Reserve da, ohne ihn bleibt er leer). Text im Balken und Marken leer = automatisch. Form über [Theme-Einstellungen › Stil](01-getting-started.md) („Füllstand“: Balken oder Röhre). |

„Etikett-Tafel“ und „Füllbalken“ funktionieren auch auf anderen Seiten, wenn Sie dort ein Produkt wählen oder eigene Werte eintragen.

### Produkt: Angaben

| Block | Zweck |
|---|---|
| Datentafel: Nahrungsergänzung / Nährwerte / Futtermittel / Fütterung | Block „Datentafel“ mit voreingestelltem Tafeltyp: Nährstoffe je Tagesdosis, Nährwerttabelle pro 100 g (Getränke: „Pro 100 ml“ bei „Spaltenkopf 2“ eintragen), analytische Bestandteile oder Fütterungstabelle. Unter **„Tafeltyp“** auch „Eigene Spalten“. **„Zahlen beim ersten Sichtbarwerden einrollen“** (Standard an) lässt die Werte einmal wie ein Zählwerk aufrollen. |
| Pflichtangaben | Bezeichnung, Zutaten, Füllmenge, Verzehr- bzw. Anwendungsempfehlung, Hinweise und Hersteller je nach Produktart. |
| Produktsicherheit | Hersteller, verantwortliche Person und Sicherheitshinweise (GPSR). |
| Gewährleistung (EU) | Amtliche EU-Mitteilung zur gesetzlichen Gewährleistung als Link, Button oder Zeile mit Fenster oder direkt auf der Seite, in der Sprache der Seite, nur in EU-Ländern. Auch in der Fußzeile und auf anderen Seiten. Siehe [Pflichtangaben](11-compliance.md#11-gesetzliche-gewährleistung-die-eu-mitteilung). |
| Siegel & Zertifikate | Zertifikate als kleine Schilder in der Form Ihrer Badges, optional mit Prüfbericht zum Download. |
| Anwendung | Schritte zu Anwendung oder Zubereitung und bis zu drei Kennwerte (Temperatur, Zeit, Menge). Mit Kennwerten stehen beide auf einer Karte: groß die Werte, daneben oder darunter die Schritte. Die Form folgt [Theme-Einstellungen › Stil](01-getting-started.md) (Anhänger, Tafel oder Karte mit runden Ecken). „Gliederungsebene (SEO)“ der Überschrift wählbar, in einem Tab eine Ebene unter dessen Titel. |
| Profil-Skalen | Eigenschaften wie Geschmack, Duft oder Textur als Skala, z. B. 3 von 5; auf Wunsch aufklappbar. Siehe [Produktdaten](09-product-data.md#profil-skalen). |

### Inhaltsstoffe

| Block | Zweck |
|---|---|
| Inhaltsstoffe: Im Fokus | Hauptinhaltsstoffe mit Bild, Form, Herkunft und Beschreibung. **„Linie über jedem Inhaltsstoff“** schaltet die Trennlinie über den Einträgen aus. Die Etikett-Zeile (Form, Herkunft) steht über dem Namen, der Name groß in der Überschriften-Schrift. Mit Bild steht der Name in der freien Ecke des Fotos, Fachbezeichnung und Text folgen darunter. **„Spalten auf großen Bildschirmen“**: „Automatisch“ (so viele, wie Platz ist; Standard) oder fest 2, 3 oder 4 – am Handy dann zwei. |
| Inhaltsstoff: Steckbrief | Ein Inhaltsstoff im Detail. Auf seiner Lexikon-Seite groß, mit Pfeilen zum vorigen und nächsten Eintrag. |
| Inhaltsstoff: Produkte | Produkte, die einen bestimmten Inhaltsstoff enthalten. |
| Inhaltsstoffe: Lexikon | Alle Inhaltsstoffe von A bis Z als Register, am Computer in drei Spalten. |
| Herkunftskarte | Anbaugebiete und Rohstoffherkünfte (Metaobjekte „origin“) als Punkte auf einer Karte. Ein Ort ist immer offen: Bild, Land, Höhenlage, Text und Produkte stehen in der freien Ecke der Karte oder daneben (**„Anordnung“**), ein Faden führt zu seinem Punkt. Pfeile blättern, ein Klick auf Punkt oder Namen zeigt einen anderen Ort; darunter stehen alle Orte nach Land. **„Kartenhöhe“**: „Automatisch“ (Ausschnitt um die Punkte, wie bisher) oder fest „Niedrig (2 : 1)“, „Mittel (3 : 2)“, „Hoch (4 : 3)“ – der Ausschnitt wird dafür erweitert, alle Punkte bleiben sichtbar. Im Stil „Etikett“: Umriss als feine Linie in Tinte auf Karton, Punkte eckig, der gewählte Punkt in der Leitfarbe; mit **„Farbe der Landflächen“** bekommt das Land zusätzlich eine Fläche – „Schema: Grundfarbe“ hebt es vom Meer ab. Einrichtung: [Produktdaten](09-product-data.md#herkunftskarte). |

### Standorte

| Block | Zweck |
|---|---|
| Standorte | Ihre Läden, Nachfüllstationen und Verkaufsstellen nach Ort, mit Öffnungszeiten, Telefon und einem Knopf „Route“; dazu Suche, Merkmale, „In meiner Nähe“ und eine optionale Karte. **„Anordnung“**: „Untereinander“ oder „Karte daneben“. In einer Spalte (Teil „Liste“, **„Spalten“**) ist jeder Standort eine Zeile, in zwei oder drei Spalten eine Karte. Einrichtung: [Produktdaten](09-product-data.md#standorte). |

### Termine

| Block | Zweck |
|---|---|
| Termine | Kommende Termine wie Verkostungen oder Workshops: der nächste groß mit Foto und Knopf, die weiteren als Zeilen zum Aufklappen; als Liste oder Monatskalender, mit Filter nach Art und „In den Kalender“; vergangene Termine verschwinden von selbst. Einrichtung: [Produktdaten](09-product-data.md#termine). |

### Seitenvorlagen

| Block | Vorlage | Zweck |
|---|---|---|
| Warenkorb: Positionen | Warenkorb | Artikel mit Mengenauswahl, Abo-Wechsel und optional Empfehlungen. |
| Warenkorb: Übersicht | Warenkorb | Zwischensumme, Fortschrittsbalken mit bis zu drei Stufen (Theme-Einstellungen → „Warenkorb“ → **„Fortschrittsbalken“**), optional Geschenkverpackung, Bestellnotiz und dynamische Checkout-Buttons. |
| Kollektion: Kopfbereich | Kollektion | Titel, Beschreibung und Bild der Kollektion (**„Bild“**, Standard „Kollektionsbild (sonst eigenes Bild)“; bei „Kein Bild“ oder ohne Bild entfällt die Bildspalte). |
| Kollektion: Produktliste | Kollektion | Produkte der Kollektion mit Filtern, Sortierung und Seitenzahlen, „Mehr laden“ oder Endlos-Scrollen. |
| Suche: Kopfbereich | Suche | Titel mit Suchbegriff und großes Suchfeld mit Knopf. Nach einer Suche darunter Reiter „Alle“, „Produkte“, „Seiten“, „Beiträge“; ohne Treffer lautet der Titel groß „Keine Treffer für …“. **„Seitentitel anzeigen“** aus: nur das Suchfeld, z. B. auf der 404-Seite. |
| Suche: Ergebnisse | Suche | Produkte als Karten, darunter Seiten und Beiträge als Zeilen, mit Filtern. Ohne Treffer: Hinweis, **Vorschläge als Chips** (Menü aus **„Vorschläge ohne Treffer (Menü)“**, leer: die Kollektionen aus Ihrem Hauptmenü, sonst die Ihres Shops, höchstens acht), Knopf zum Sortiment und Produkte aus der Kollektion für leere Ergebnisse. |
| Blogbeitrag: Inhalt | Beitrag | Inhalt eines Beitrags: über dem großen Titel eine Zeile mit Blog, Datum, Autor und – mit **„Lesezeit zeigen“** – der geschätzten Lesezeit (200 Wörter pro Minute). Text in Lesebreite; Zwischenüberschriften fett in der Fließtext-Schrift, Zitate mit Balken links, Tabellen mit kräftiger Linie oben. **„Kopf des Beitrags“** (erscheint mit „Bild anzeigen“): „Bild unter dem Titel“ (Standard) oder „Bild neben dem Titel“ – links Angaben, Titel und als Einleitung der Auszug des Beitrags, rechts das Foto. So beginnt der Text am Computer noch im ersten Bildschirm. Den Auszug tragen Sie in Shopify am Beitrag ein; ohne ihn entfallen Einleitung und Linie. Am Handy steht alles untereinander. Das Foto füllt ein hohes Feld und wird dafür beschnitten; mit einem Fokuspunkt am Bild (Inhalte → Dateien) bleibt das Wichtige sichtbar. |
| Seite: Inhalt | Seite | Titel und Text einer Shopify-Seite; gestaltet wie der Blogbeitrag (großer Titel, Zwischenüberschriften, Zitate, Tabellen). **„Zwischentitel neben dem Text“** zeigt die Seite wie ein Datenblatt: Die Überschriften der Ebene 2 (H2) stehen groß links, der Text daneben, dazwischen feine Linien. Ihren Text müssen Sie dafür nicht ändern. Hat die Seite keine H2, ändert sich nichts; am Handy und in schmalen Abschnitten steht alles untereinander. Ein Absatz vor der ersten H2 wird zur etwas größeren Einleitung. |
| Passwortseite: Formular | Passwort | Logo (eigenes Bild, sonst Logo aus Einstellungen → Marke, sonst Shopname groß in der Überschriften-Schrift), „Überschrift“ als Etikett darüber (z. B. „Bald geöffnet“), Nachricht und Passwortfeld mit Knopf in einer Zeile. |
| Eigenes Liquid | alle | Code von Apps oder Agenturen; fehlerhafter Code kann die Seite stören. Vorher Theme duplizieren, siehe [Eigener Code](17-support.md#eigener-code-und-eigenes-liquid). |

### Nicht mehr im Picker

Diese Blöcke funktionieren in bestehenden Vorlagen weiter, lassen sich aber nicht mehr neu hinzufügen, weil ein anderer Block dasselbe kann:

| Block | Stattdessen |
|---|---|
| Aufklapper aus Metafeld | „Metafeld-Inhalt“ mit **„Aufklappbar“** (Standard an). |

### Apps

In Abschnitten, Gruppen und Spalten lassen sich auch **App-Blöcke** einsetzen, z. B. Bewertungen. Diese bringen ihre eigene Darstellung mit.

## Kopf- und Fußzeile

Die Kopfzeile (Logo, Menü, Suche, Konto, Warenkorb, Land und Sprache) und die Ankündigungsleiste beschreibt [Kopfzeile und Navigation](04-header.md), die Fußzeile [Erste Schritte](01-getting-started.md#fußzeile).

## Seitenvorlagen

Weisen Sie einer Seite, einem Produkt oder einer Kollektion im Admin rechts unter **„Theme-Vorlage“** eine andere Vorlage zu.

| Vorlage | Zweck |
|---|---|
| `page` | Standardseite |
| `page.contact` | Seite mit Kontaktformular |
| `page.withdrawal` | „Vertrag widerrufen“: Formular mit Name, E-Mail und Angaben zur Bestellung, siehe [Pflichtangaben](11-compliance.md#9-widerruf-vertrag-widerrufen) |
| `page.cancellation` | „Verträge hier kündigen“: Formular für die Kündigung eines Abos, siehe [Pflichtangaben](11-compliance.md#10-kündigung-verträge-hier-kündigen) |
| `page.faq` | Seite mit FAQ-Block (strukturierte Daten), im Preset „Refill“ nach Themen mit dem Block „Themenliste“ |
| `page.about` | „Über uns“ mit Grundsätzen in Spalten |
| `page.landing` | Kampagnenseite ohne Navigation |
| `page.ingredients` | Inhaltsstoff-Lexikon A–Z, siehe [Inhaltsstoff-Lexikon](12-ingredient-glossary.md) |
| `page.accessibility` | Barrierefreiheitserklärung, siehe [Barrierefreiheit](13-accessibility.md) |
| `product` | Produktseite |
| `product.subscription` | Produktseite mit Kaufoptionen direkt unter dem Preis |
| `product.bundle` | Produktseite für feste Bundles |
| `collection` | Kollektion mit Kollektionsbild (falls vorhanden), Unterkollektionen-Leiste und Filtern, siehe [Kollektionen](05-collections.md) |
| `collection.featured` | Kollektion mit Kollektionsbild im Kopf |

Dazu kommen Vorlagen für Startseite, Suche, Warenkorb, Blog, Beitrag, Kollektionsübersicht, 404, Passwortseite, Geschenkgutschein und die Lexikon-Seite je Inhaltsstoff.
