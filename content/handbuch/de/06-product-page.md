# Produktseite

Die Produktseite ist der Abschnitt **„Produkt“** in der Vorlage `product` (dazu `product.subscription` und `product.bundle`). Jeder Teil ist ein eigener Block, den Sie verschieben, ausblenden oder löschen können. Beim Hinzufügen zeigt der Picker zuerst die passenden Blöcke; alle übrigen finden Sie unter **„Alle anzeigen“**.

Produkt-Blöcke zeigen immer das Produkt der Seite. Ein anderes Produkt auf einer beliebigen Seite zeigen Sie mit **„Hervorgehobenes Produkt“** (unten).

## Aufbau der Vorlage

So ist die Vorlage `product` im Stil Refill bestückt (von oben nach unten in der Kaufspalte):

| Block | Kurz | Mehr dazu |
|---|---|---|
| Produktbilder | Galerie links | [Galerie](#produktbilder) |
| Produkttitel mit Etikett-Zeile (Produkttyp · Bewertung) | Kopf der Kaufspalte | [unten](#titel-und-preis) |
| Kennzahlen | Portion, Reichweite, Preis pro Tag | [Produktdaten](09-product-data.md) |
| Verwandte Produkte | andere Sorten als eigene Produkte; unsichtbar, solange das Metafeld leer ist | [unten](#verwandte-produkte-sorten-als-eigene-produkte) |
| Variantenauswahl, Kaufoptionen mit Füllbalken, Preis (nur Hinweise), Kauf-Buttons | Auswahl und Kauf | [unten](#variantenauswahl), [Abo](10-subscriptions.md) |
| Lieferdatum mit Bestand, Versandkosten-Fortschritt, Abholung im Geschäft, Vergleichen | Lieferung, als eine Liste | [unten](#lieferdatum) |
| Siegel & Zertifikate | Vertrauen | [Produktdaten](09-product-data.md#siegel-und-prüfbericht) |
| Produktbeschreibung (offen), Profil-Skalen, Reichweiten- und Ersparnisrechner, Info-Popup „Verzehrempfehlung“, Metafeld-Inhalt, Pflichtangaben, Produktsicherheit, Gewährleistung (EU) | Datenblatt: Zeilen zum Aufklappen | [unten](#datenblatt-unter-dem-kaufknopf) |
| Häufig zusammen gekauft | Ergänzungen („Passt gut dazu“) | [unten](#häufig-zusammen-gekauft) |
| Fixierte Kaufleiste | am Handy von Anfang an am unteren Rand | [unten](#fixierte-kaufleiste) |

Die Reihenfolge folgt dem Stil „Etikett“: Am Handy stehen Titel, Kennzahlen, Packungsgröße, Kaufart mit Füllbalken und der Kaufknopf direkt unter der Galerie; Anwendung, Vertrauen und die aufklappbaren Angaben folgen danach. Am Desktop steht die Galerie links (etwas breiter, sie bleibt beim Scrollen stehen), die Kaufspalte rechts. Beides ändern Sie am Abschnitt **„Produkt“**: **„Aufteilung Bild / Inhalt“** („Standard“, etwa 52 / 48, oder 50 / 50, 60 / 40, 40 / 60, 67 / 33, 33 / 67) und **„Position der Medien“** („Links“, Standard, oder „Rechts“ – die gewählte Aufteilung bleibt bei den Medien). Beide wirken, sobald Galerie und Kaufbereich nebeneinander stehen (ab Tablet-Breite); am Handy bleibt die Galerie oben.

Darunter folgen die Abschnitte „Datentafel und Inhaltsstoffe“, „Routine mit Produkten“, Produktempfehlungen und „Zuletzt angesehen“. „Produktempfehlungen“ hat wie jeder Abschnitt „Farbschema“ (Standard „Karton“, Schema 2: eine ruhige Fläche, die die Empfehlungen vom Kaufbereich absetzt), „Abstand oben und unten“, „Breite“ und „Linie über dem Abschnitt“. „Produktempfehlungen“ und „Zuletzt angesehen“ haben außerdem **„Darstellung am Handy“** („Raster“ oder „Wischreihe“) und **„Karten-Detail“**, siehe [Kollektionen](05-collections.md#produktkarten). Die Überschriften von „Produktempfehlungen“ und „Zuletzt angesehen“ stehen groß als Abschnittstitel; für „Zuletzt angesehen“ wählen Sie „Karton“ im Farbschema des Abschnitts, in dem der Block steht. Mortar und Pumice ergänzen ein Info-Popup und eine andere Galerie, siehe [Stile](02-presets.md).

### Datenblatt unter dem Kaufknopf

Nach dem Kaufknopf kommen in den Vorlagen nur noch Zeilen. So findet Ihre Kundschaft jede Angabe an derselben Stelle:

1. **Lieferung:** Bestand mit Lieferdatum, Versandkosten, Abholung, „Vergleichen“.
2. **Siegel** als kleine Schilder.
3. **Aufklapper:** Beschreibung (offen), Rechner, Anwendung, Pflichtangaben, Produktsicherheit, Gewährleistung.

Diese Blöcke lassen sich dafür einstellen:

| Block | Einstellung | Wirkung |
|---|---|---|
| Reichweitenrechner, Ersparnisrechner, Profil-Skalen | **„Aufklappbar“**, „Standardmäßig geöffnet“ | Der Block wird eine Zeile in der Liste der Aufklapper. |
| Info-Popup | **„Darstellung“ „Zeile“** mit **„Kurzantwort“** und **„Aufklappbar“** | siehe [Info-Popup](#info-popup-größen-und-dosiertabelle) |
| Gewährleistung (EU) | **„Darstellung“ „Zeile“** | letzte Zeile mit Pfeil; das Fenster bleibt gleich |

Blöcke, die direkt untereinander stehen, teilen sich ihre Linien und wirken wie eine Liste, auch wenn sie verschieden sind. Die starke Linie steht nur über dem ersten Aufklapper. Ein anderer Block dazwischen (z. B. „Siegel & Zertifikate“) trennt die Listen. Was Kunden aufgeklappt haben, bleibt offen, wenn sie Größe oder Kaufart wechseln.

Galerie und Kaufspalte stehen ab Tablet-Breite (Fenster ab etwa 765 px, auch Tablet hochkant) nebeneinander, am Handy untereinander.

## Produktbilder

Block **„Produktbilder“** → **„Anordnung auf großen Bildschirmen“**:

| Anordnung | Darstellung ab Tablet-Breite |
|---|---|
| „Raster“ (Standard) | erstes Bild groß, darunter zwei Spalten; ein übriges letztes Bild nimmt die volle Breite |
| „Untereinander“ | alle Bilder in voller Breite untereinander |
| „Raster gleichmäßig (2 Spalten)“ | gleich große Bilder in zwei Spalten |
| „Mosaik (ein großes, zwei kleine)“ | abwechselnd ein großes und zwei kleine Bilder |
| „Slider“ | ein Bild, Pfeile in der freien Ecke unten rechts, Pfeiltasten |

Beim **Slider** erscheinen zwei weitere Einstellungen: **„Vorschaubilder“** („Unten“, „Oben“, „Links“, „Rechts“ oder „Keine (Punkte oder Zähler)“) und – nur bei „Keine“ – **„Position anzeigen als“** („Zähler (1 / 4)“ oder „Punkte“). Vorschaubilder links oder rechts stehen am Handy unten. Hat ein Produkt nur ein Bild, entfallen die Vorschaubilder.

**„Seitenverhältnis“**: 1 : 1 oder 4 : 5. Für den Stil „Etikett“ empfehlen wir 1 : 1: Dann stehen am Handy Titel und Kennzahlen noch im ersten Bildschirm. Am Handy ist die Galerie immer eine Wischleiste mit Zähler („1 / 5“ unten rechts) bzw. Vorschaubildern. Produkte stehen unten auf der Bildfläche; Vorschaubilder haben einen dünnen Rahmen, das aktuelle einen doppelt so starken.

**„Darstellung am Handy“** bestimmt, wie die Wischleiste aussieht:

| Auswahl | Darstellung |
|---|---|
| „Ein Bild mit Rand“ (Standard) | ein Bild je Ansicht mit dem Seitenrand links und rechts |
| „Nächstes Bild schaut hervor“ | das Bild ist etwas schmaler, am rechten Bildschirmrand beginnt schon das nächste: So sieht man, dass es mehr zu wischen gibt. Ab zwei Bildern; ein einzelnes behält die volle Breite |
| „Bis an den Rand“ | das Bild füllt die ganze Breite und beginnt direkt unter der Kopfzeile, das Badge steht unten links. Steht der Abschnitt mit den Brotkrumen direkt darüber, sitzt der Pfeil zurück in der oberen Ecke des Bilds |

„Bis an den Rand“ wirkt, wenn die Produktbilder der erste Block im Abschnitt „Produkt“ sind. Auf breiten Bildschirmen ändert die Einstellung nichts.

**Fotos im Querformat** (ab 1,2 : 1) füllen ihre Kachel bis zum Rand, statt zwischen zwei leeren Streifen zu stehen. Packungen bleiben immer ganz: Mit Theme-Einstellungen → „Produktdaten“ → **„Bildanpassung“** › „Ganzes Bild zeigen“ gilt das nicht für das erste Bild, Bilder einer Variante und frei zugeschnittene PNG-Dateien. Den Ausschnitt bestimmt der Fokuspunkt aus Shopify (Inhalte → Dateien); im Vollbild ist das ganze Foto zu sehen.

**Videos, YouTube/Vimeo und 3D-Modelle** stehen in derselben Galerie. Sie zeigen zuerst ihr Vorschaubild ganz, mit einem Knopf in der freien Ecke unten rechts; ein Klick irgendwo auf das Bild startet. YouTube und Vimeo laden erst dann, vorher gehen keine Daten an den Anbieter. Auf Handys mit AR erscheint „In deinem Raum ansehen“.

### Variantenbild

Hat eine Variante ein eigenes Bild (Admin → Produkt → Variante → Bild), zeigt die Galerie es beim Wechsel der Variante:

- **Raster, Untereinander, Mosaik:** Das Bild der gewählten Variante rückt an die erste Stelle, die übrigen folgen in ihrer Reihenfolge. Das gilt auch beim Aufruf über einen Variantenlink.
- **Slider:** Der Slider blättert zum Variantenbild.

Die Seite selbst scrollt dabei nicht – Kundinnen und Kunden bleiben bei der Auswahl.

### Vollbild

**„Vollbild beim Klick auf ein Bild“** (Standard an): Ein Klick auf ein Bild lässt es auf den ganzen Bildschirm wachsen, die Produktinfo gleitet zur Seite (am Handy nach unten).

- Blättern: Wischen, Pfeile oder Pfeiltasten; der Zähler zeigt „2 / 4“.
- Vergrößern: Lupen-Knopf, Klick mit der Maus oder Doppeltippen; der Ausschnitt folgt Maus oder Finger.
- Schließen: ×, Escape, Scrollen mit Mausrad oder Trackpad, am Handy senkrecht ziehen.

Das Vollbild lädt Bilder in der Auflösung, die der Bildschirm braucht. Bei „Bewegung reduzieren“ öffnet es ohne Animation. Ist die Einstellung aus, sind die Bilder nicht klickbar.

## Titel und Preis

**„Produkttitel“**: **„Etikett-Zeile anzeigen“** mit **„Position der Etikett-Zeile“** (über oder unter dem Titel), **„Text der Etikett-Zeile“** („Marke“ oder „Produkttyp“) und **„Marke verlinken“** (Seite mit allen Produkten der Marke). **„Bewertung in der Etikett-Zeile anzeigen“** setzt Sterne und Zahl in dieselbe Zeile („Pflanzenextrakte · ★ 4,5 (73)“); in den Vorlagen ist das an, der eigene Block „Bewertungssterne“ entfällt dort. Der Titel steht in der Überschriften-Schrift, am Handy 44 px. **„Unterzeile anzeigen“** erscheint, sobald unter Theme-Einstellungen → „Produktdaten“ ein **„Metafeld: Unterzeile“** eingetragen ist.

**„Preis“**: **„Bei Abo-Produkten nur Hinweise zeigen“** (in den Vorlagen an): Bietet die gewählte Variante ein Abo an, steht der Preis in jeder Kaufart-Zeile und im Kaufknopf; der Block zeigt dann nur den Hinweis zu Steuern und Versand. Bei Produkten ohne Abo steht der Preis groß in der Überschriften-Schrift. Dazu **„Hinweis zu Steuern und Versand anzeigen“**, **„Shop Pay Ratenzahlung anzeigen“** (erscheint nur, wenn Ratenzahlung im Shop aktiv ist) und **„Farbe des Streichpreises“** (leer = Sekundärtext des Farbschemas).

### Bewertungssterne

Der Block **„Bewertungssterne“** zeigt Sterne, Durchschnitt und Anzahl der Bewertungen – ohne Skript einer Bewertungs-App.

**Voraussetzung:** eine Bewertungs-App, die Shopifys Standard-Metafelder für Bewertungen befüllt (z. B. Judge.me, Loox, Yotpo, Shopify Product Reviews; prüfen Sie das in der Hilfe der App). Die Felder sind im Admin nicht sichtbar, die App schreibt sie selbst.

| Metafeld | Typ | Inhalt |
|---|---|---|
| `reviews.rating` | Bewertung | Durchschnitt mit Skala, z. B. 4,6 von 5 |
| `reviews.rating_count` | Ganzzahl | Anzahl der Bewertungen |

**Einrichten:**

1. Produktseite → **„Block hinzufügen“** → **„Bewertungssterne“** (Kategorie „Produkt: Inhalte“), unter den Titel ziehen. In den Vorlagen steht er dort bereits.
2. **„Darstellung“**: **„Zahl zeigen (z. B. 4,6)“** und **„Anzahl der Bewertungen zeigen“**.
3. Optional **„Link zu den Bewertungen“** → **„Anker des Bewertungsbereichs“**: die ID des Bereichs, in dem Ihre App die Bewertungen zeigt (mit oder ohne `#`). Dann springen die Sterne dorthin.
4. Auf Produktkarten: Theme-Einstellungen → „Produktdaten“ → „Produktkarten“ → **„Bewertungssterne“**.

Ohne Bewertungen (oder mit 0 Bewertungen) bleibt der Block unsichtbar; im Editor erscheint ein Hinweis. Screenreader hören „4,6 von 5 Sternen, 128 Bewertungen“. Die Werte fließen auch in die strukturierten Daten ein.

## Variantenauswahl

Block **„Variantenauswahl“**:

| Einstellung | Wirkung |
|---|---|
| „Darstellung“ | „Kacheln“, „Zeilen“ oder „Bilder (Variantenbilder)“ – Bildkacheln für Optionen, deren Varianten eigene Bilder haben; am Handy vier Bilder je Zeile. |
| „Größe“ | Klein, Mittel, Groß (Trefferfläche immer mindestens 44 px). |
| „Kacheln ohne Rahmen“ | Fläche statt Rahmen; nicht bei „Zeilen“. |
| „Bei Farbfeldern nur das Feld zeigen“ | Nur das Farbfeld, der Name erscheint beim Überfahren und über der Auswahl; nur sichtbar, wenn „Farbfelder anzeigen“ in den Theme-Einstellungen an ist. |
| „Preise zeigen“ | Nur bei „Bilder (Variantenbilder)“: große Bilder nebeneinander, je mit Preis, Grundpreis und Zahl der Portionen; der niedrigste Grundpreis ist markiert. Auf sehr schmalen Handys stehen die Kacheln untereinander. Standard aus. |

Bei **„Zeilen“** zeigt jede Packungsgröße, wie lange sie reicht („reicht 100 Tage“), was ein Tag kostet und einen Balken im Verhältnis zur größten Packung. Das Theme rechnet mit der Portionsangabe des Produkts und zählt nach **„Reichweite zählen in“**; mit gewähltem Abo gilt dessen Preis. Reichweite, Preis je Tag und die Preise in den Kacheln erscheinen bei Produkten mit genau einer Option. Fehlt die Portionsangabe oder reichen alle Größen gleich lang, bleiben die Zeilen ohne diese Angaben.

**Farbfelder** kommen aus Shopify: Wählen Sie beim Produkt eine Produktkategorie mit einem Attribut wie „Farbe“ und verbinden Sie die Option mit diesem Kategorie-Metafeld; jeder Wert bekommt dort eine Farbe oder ein Bild.

Die Packungsgröße steht als gleich breite Felder (zwei je Zeile am Handy), die gewählte in Tinte; Farbfelder sind 36 px groß und eckig. Kaufoptionen (Abo oder Einmalkauf als Reiter oder Zeilen, mit Füllbalken) beschreibt [Abo](10-subscriptions.md#2-kaufoptionen-auf-der-produktseite).

**Kaufknopf:** Menge links, darunter ihre Reichweite („90 Tage“ bzw. „100 Tassen“; sie zählt mit, wenn sich die Menge ändert, und fehlt ohne Portionsangabe), Knopf rechts mit dem Preis der gewählten Kaufart („In den Warenkorb · 19,90 €“, mit gewähltem Abo „Abo in den Warenkorb · 17,91 €“); ab zwei Stück steht dort die Summe, auch mit Mengenpreisen aus Ihrem B2B-Katalog; in schmalen Spalten steht der Preis unter dem Text, auf sehr schmalen Handys der Knopf unter der Menge. Dynamische Checkout-Buttons stehen darunter in voller Breite. Was bei ausverkauften Varianten dort steht, beschreibt [Ausverkaufte Varianten](#ausverkaufte-varianten-ersatz-und-benachrichtigung). Liegt der Bestand unter der Mindestmenge (B2B), heißt der gesperrte Knopf „Nicht verfügbar“, darunter steht der Grund. Der Bestand steht als Zeile in der Daten-Schrift unter den Knöpfen. Im Block **„Kauf-Buttons“** stellen Sie Menge, dynamische Checkout-Buttons, Bestandsanzeige (**„Geringer Bestand unter“**), **„Ersatz anbieten, wenn ausverkauft“** und **„Benachrichtigung bei Verfügbarkeit anbieten“** ein. Das Metafeld für den Vorbestell-Termin steht unter Theme-Einstellungen → „Produktdaten“ → **„Metafeld: voraussichtlicher Versand (Vorbestellung)“**.

**Kauf ohne Verbindung:** Reißt das Internet ab (im Keller, im Zug), geht ein Kauf nicht verloren. Der Knopf heißt dann „Wartet auf Verbindung“, darunter steht, welches Produkt wartet, mit „Abbrechen“. Ist die Verbindung zurück, legt das Theme es von selbst in den Warenkorb, genau einmal. Eine andere Größe, Kaufart oder Menge nimmt den wartenden Kauf zurück, ebenso das Verlassen der Seite. Das gilt auf der Produktseite, auf Produktkarten und in der Schnellansicht; einzustellen gibt es nichts. Bei einem ganzen Set, einer Routine und der Schnellbestellliste erscheint weiter eine Meldung.

## Ausverkaufte Varianten: Ersatz und Benachrichtigung

Ist die gewählte Variante ausverkauft, steht an der Stelle des Kaufknopfs eine Karte: was ausverkauft ist, was es stattdessen gibt und darunter das Feld „Benachrichtigen“. Kaufart, Menge, Lieferdatum und Versandkosten-Fortschritt entfallen, solange diese Variante gewählt ist. Ersatz und Benachrichtigung schalten Sie im Block **„Kauf-Buttons“** ein und aus.

**„Ersatz anbieten, wenn ausverkauft“** (Standard an): Das Theme sucht in dieser Reihenfolge und zeigt den ersten Treffer mit Bild, Reichweite, Preis und eigenem Knopf („2 × 200 g in den Warenkorb“):

1. **Dieselbe Menge in kleineren Packungen** desselben Produkts, höchstens vier. Grundlage ist der Grundpreis der Varianten (im Admin an der Variante unter „Preise“); ohne ihn zählt die Portionsangabe je Variante.
2. **Dieselbe Größe in einer anderen Sorte:** eine andere Variante des Produkts oder [verwandte Produkte](#verwandte-produkte-sorten-als-eigene-produkte), davon bis zu zwei.
3. **Derselbe Hauptinhaltsstoff:** ein Produkt desselben Produkttyps aus den Kollektionen des Produkts, bei dem im Metafeld `custom.key_ingredients` derselbe Eintrag an erster Stelle steht, siehe [Produktdaten](09-product-data.md).

Vorgeschlagen wird nur, was wirklich da ist: genug Bestand, passende Mindest- und Höchstmengen, keine Vorbestellung. Der Preis steht da, wie er ist, auch wenn er höher ist als der der ausverkauften Packung. Findet das Theme nichts, steht dort nur „Benachrichtigen“. Die fixierte Kaufleiste bietet denselben Ersatz an.

**„Benachrichtigung bei Verfügbarkeit anbieten“:** ein Feld für die E-Mail-Adresse. Nach dem Absenden steht die Packung blass in ihrer Lücke, daneben „Wir melden uns.“ und darunter weiter der Ersatz. Die Anfrage kommt über das Kontaktformular zu Ihnen, siehe [Häufige Fragen](15-faq.md#benachrichtigungen-bei-verfügbarkeit-wo-kommen-sie-an). Der Text verspricht genau eine E-Mail: Schreiben Sie sie, sobald die Ware wieder da ist. Verschickt eine App diese E-Mails, schalten Sie das Feld aus und setzen Sie ihren Block ein.

Gibt es weder Ersatz noch Benachrichtigung, steht dort der gesperrte Knopf „Ausverkauft“. Die Sätze der Karte passen Sie an Ihr Sortiment an (etwa „in kleineren Beuteln“, „in einem anderen Duft“): Onlineshop → Themes → … → **Standard-Theme-Inhalte bearbeiten**, nach dem Satz suchen. Der Block „Hervorgehobenes Produkt“ zeigt den Ersatz immer.

## Verwandte Produkte (Sorten als eigene Produkte)

Viele Shops legen jede Sorte (Duft, Geschmack, Farbe) als eigenes Produkt an: Sie hat dann eigene Bilder, eigene Bewertungen und ein eigenes Suchergebnis. Der Block **„Verwandte Produkte“** verbindet die Sorten wieder. Er sieht aus wie die Variantenauswahl, ein Klick öffnet aber die Produktseite der Sorte.

1. Metafeld anlegen und die Produkte verbinden, siehe [Produktdaten](09-product-data.md#verwandte-produkte-einrichten).
2. Der Block steht in den mitgelieferten Produktvorlagen schon vor der Variantenauswahl. Solange das Metafeld leer ist, ist er im Shop unsichtbar; der Editor zeigt, was fehlt. In eigenen Vorlagen: **„Block hinzufügen“** → **„Verwandte Produkte“** (Kategorie „Produkt: Kauf“).

| Einstellung | Wirkung |
|---|---|
| „Überschrift“ | z. B. „Duft“ oder „Geschmack“. Leer: „Sorte“ in der Sprache der Seite. |
| „Darstellung“ | „Kacheln“ (Name, davor das Farbfeld), „Farbfelder“ (nur die Farbe, der Name steht darüber), „Farbkarten“ (große Farbflächen mit dem Namen darunter, die Sorte der Seite mit Häkchen; fehlt einem der Produkte das Farbfeld, erscheinen Kacheln) oder „Bilder (Produktbilder)“. |
| „Größe“, „Kacheln ohne Rahmen“ | wie bei der Variantenauswahl. |

- Die Sorte der Seite ist hervorgehoben, ausverkaufte Sorten sind durchgestrichen und bleiben anklickbar.
- Jede Sorte ist ein normaler Link: Er geht ohne JavaScript, und Suchmaschinen finden so alle Sorten. Die Seite öffnet mit der ersten verfügbaren Variante; eine gewählte Packungsgröße wandert nicht mit.
- Die Reihenfolge ist auf jeder Seite dieselbe, wenn das Metafeld überall dieselbe Liste oder dieselbe Kollektion nennt.
- Auf Produktkarten zeigt sie die Theme-Einstellung **„Verwandte Produkte auf Karten zeigen“**, siehe [Kollektionen und Produktkarten](05-collections.md#verwandte-produkte-auf-karten).
- Mit Shopify Plus und „Combined Listings“ (von Shopify verbundene Produkte) brauchen Sie den Block nicht: Die Variantenauswahl führt dort von selbst auf die verbundenen Produkte.

## Lieferdatum

Der Block **„Lieferdatum“** ist die erste Zeile der Liste zur Lieferung: links „Lieferung“, rechts „bei dir bis Mi., 25.11.“, an Versandtagen vor dem Bestellschluss darunter „bei Bestellung bis 14 Uhr“. Das Datum rechnet der Browser in der Zeitzone des Shops.

**„Bestand anzeigen“** setzt links statt „Lieferung“ den Bestand („Auf Lager“, „Nur noch 3 auf Lager“); so steht beides in einer Zeile. Schalten Sie „Bestand anzeigen“ dann im Block „Kauf-Buttons“ aus, sonst steht er doppelt da. **„Geringer Bestand unter“** legt fest, ab wann die Stückzahl erscheint.

| Gruppe | Einstellung | Bedeutung |
|---|---|---|
| „Versand“ | „Bestellschluss für Versand am selben Tag (Uhr)“ | Bis zu dieser Stunde geht die Bestellung noch heute raus. |
| | „Bearbeitungszeit (Werktage)“ | Werktage bis zum Versand. |
| „Zustellung“ | „Laufzeit mindestens / höchstens (Werktage)“ | Zustelldauer; bei unterschiedlichen Werten erscheint ein Zeitraum. |
| | „Zustellung auch samstags“ | Samstag als Zustelltag. |
| | „Tage ohne Versand und Zustellung“ | Feiertage, ein Datum pro Zeile (`JJJJ-MM-TT`). Jedes Jahr neu eintragen. |
| „Datenquelle“ | „Metafeld: Lieferzeit des Produkts“ | ersetzt die Laufzeit für einzelne Produkte. |

**Lieferzeit je Produkt:** Legen Sie das Produkt-Metafeld `custom.delivery_days` (Einzeiliger Text) an und tragen Sie die Werktage ein, z. B. `3` oder `3-5`.

Direkt darunter schließen weitere Blöcke als Zeilen an:

- **„Versandkosten-Fortschritt“:** ein Balken bis zur Schwelle aus Theme-Einstellungen → „Warenkorb“. Auf Produktseiten zählt die gewählte Packung schon mit („Diese Packung · 30,10 € bis Gratisversand“), mit Größe, Kaufart und Menge. Was schon im Warenkorb liegt, steht als eigenes Stück davor. Auf anderen Seiten zeigt er nur den Warenkorb. Ist die Variante ausverkauft, entfällt die Zeile.
- **„Abholung im Geschäft“:** Bei einem Standort steht er mit der Abholzeit in der Zeile. Ab zwei Standorten steht dort ihre Zahl, die Liste mit Zeiten und Adressen klappt auf.
- **„Vergleichen“:** das Häkchen für den Produktvergleich.

Bei ausverkauften Varianten und bei Vorbestellungen blendet sich die Zeile aus. Ohne JavaScript steht dort „Lieferzeit: 1–2 Werktage nach Versand“. Der Füllbalken der Kaufoptionen nutzt dasselbe Datum für „Bei dir“, siehe [Abo](10-subscriptions.md#4-lieferzeitleiste).

## Fixierte Kaufleiste

Der Block **„Fixierte Kaufleiste“** steht am Handy von Anfang an am unteren Rand. Kommt der eigentliche Kaufknopf ins Bild, macht die Leiste Platz, danach ist sie wieder da. Links stehen Kaufart (Variante und Abo-Plan bzw. „Einmalkauf“) und Preis, rechts der Knopf. Ist die Variante ausverkauft, nennt sie den [Ersatz](#ausverkaufte-varianten-ersatz-und-benachrichtigung) („Stattdessen: 2 × 200 g“); ohne Ersatz führt der Knopf zu „Benachrichtigen“. Sie hält Abstand zur Home-Leiste des iPhones. Steht eine Schnellbestellliste auf der Seite, verschwindet die Kaufleiste, solange deren eigene Leiste zu sehen ist. **„Auch auf großen Bildschirmen“** zeigt sie zusätzlich am Desktop, dort ab dem ersten Scrollen und mit Bild der Variante, Produktname, Kaufart, Preis und Grundpreis. Ohne JavaScript bleibt sie aus.

## Häufig zusammen gekauft

Der Block **„Häufig zusammen gekauft“** (Kategorie „Produkt: Kauf“) zeigt das Produkt der Seite mit bis zu drei Ergänzungen. **„Darstellung“** „Regal“ stellt die Packungen nebeneinander auf ein Brett, mit Kästchen in der Ecke und einem Plus dazwischen; Name, Größe und Preis stehen darunter. In der Darstellung „Zeilen“ hat jede Zeile ein quadratisches Kästchen (gewählt: gefüllt), Bild und Titel (beide verlinkt), darunter die Varianten als Schalter in einer Zeile (ab drei Optionen eine Auswahlliste, ohne Wahl der Variantenname) und darunter Preis und Grundpreis – alle Zeilen gleich hoch wie im [Set](07-cart-and-checkout.md#set-zusammenstellen). Der Gesamtpreis steht groß in einer Zelle in der Leitfarbe (auf einer Produktseite mit Kaufoptionen auf Karton, siehe unten) – neben der Liste, wenn der Platz reicht, sonst darunter – zusammen mit **„Alle hinzufügen“** bzw. **„Auswahl hinzufügen“**. Auf dem Farbschema „Etikett“ (Schema 5) ist die Zelle weiß. Ein Klick legt alles mit einem Schritt in den Warenkorb, der sich danach öffnet. Produkte, die es nur im Abo gibt, nennen unter dem Preis das Abo, das mit hineingeht. Dort steht auch eine Vorbestellung. Mit einer Mindestmenge (B2B) nennt der Preis sie („6 × 9,90 €“), der Knopf legt sie hinein, und der Gesamtpreis rechnet mit ihr.

| Einstellung | Wirkung |
|---|---|
| „Überschrift“ | Standard „Häufig zusammen gekauft“. |
| „Darstellung“ | „Zeilen“ (Standard) oder „Regal“ (Packungen nebeneinander, Varianten als Auswahlliste). |
| „Angebotstext“ | z. B. „Zusammen 10 % günstiger“ – nur, wenn Sie den Rabatt angelegt haben (siehe unten). |
| „Quelle“ | „Automatisch (Shopify-Empfehlungen)“, „Feste Auswahl“ oder „Produktlisten-Metafeld“. |
| „Feste Auswahl“ | bis zu drei Produkte; bei „Automatisch“ füllt sie fehlende Plätze auf. |
| „Metafeld“ | nur bei „Produktlisten-Metafeld“, Format `namespace.schlüssel`; vorbelegt mit Shopifys Metafeld für ergänzende Produkte. |
| „Anzahl Ergänzungen“ | 1–3, Standard 2. |
| „Ergänzungen vorab auswählen“ | Kästchen sind beim Laden angehakt. |

**Woher die Ergänzungen kommen:**

- **Automatisch:** zuerst die **ergänzenden Produkte**, die Sie in der App **Search & Discovery** pflegen (App → Produktempfehlungen → Produkt wählen → ergänzende Produkte hinzufügen), sonst Shopifys ähnliche Produkte.
- **Produktlisten-Metafeld:** je Produkt eigene Ergänzungen, z. B. ein Metafeld `custom.bought_together` vom Typ **Produkt, Liste mit Werten**.

Das Produkt der Seite folgt der gewählten Variante und Kaufoption (Einmalkauf oder Abo). Ergänzungen mit mehreren Varianten bekommen je Option eine Zeile mit Stift wie auf den Produktkarten; Produkte nur im Abo mit mehreren Plänen zusätzlich eine Zeile „Kaufoption“. Auch die **Schnellansicht** wählt Varianten über diese Zeilen. Ist die Variante der Seite ausverkauft, gibt es keine Ergänzungen, oder findet keine Quelle etwas, blendet sich der Block aus.

**Rabatt:** Das Theme ändert keine Preise. Für ein Bundle-Angebot legen Sie unter **Rabatte** einen automatischen Rabatt an (z. B. „Kaufe X, erhalte Y“ oder ein Betrag ab zwei Artikeln) und beschreiben ihn im „Angebotstext“. Shopify rechnet den Rabatt im Warenkorb ab.

## Routine mit Produkten

Der Block **„Routine mit Produkten“** (Kategorie „Produkte & Kollektionen“) zeigt Schritte mit verknüpften Produkten und legt alle mit einem Klick in den Warenkorb – etwa eine Morgen- und Abendroutine, ein Tee-Ritual oder eine Gesichtsroutine. Er funktioniert auf jeder Seite, auch auf der Produktseite (in den Stilen als eigener Abschnitt unter der Datentafel).

Jeder **„Schritt“** hat **„Zeitpunkt“** (kurzes Label wie „Morgens“ oder „Schritt 1“), **„Überschrift“**, **„Text“** und optional ein **„Produkt“**. Mit Produkt erscheint eine Produktzeile mit Bild, Titel (Link zur Produktseite), Preis und – bei mehreren verfügbaren Varianten – einer kompakten Auswahl.

| Einstellung | Wirkung |
|---|---|
| „Überschrift“, „Einleitung“ | Kopf des Blocks; beides optional. |
| „Anordnung“ | „Untereinander“ (Standard, nummerierte Liste mit Karte rechts ab 600 px Breite) oder „Nebeneinander“: Spalten ab 600 px, jeder Schritt beginnt mit einem großen Produktbild, die Nummer steht in seiner freien Ecke, darunter Text, Name, Preis und Auswahl. Schmaler stehen die Schritte untereinander, das Bild links neben dem Text. Die Theme-Einstellung „Produktkarten“ → „Bildanpassung“ gilt auch hier: Bei „Ganzes Bild zeigen“ steht eine freigestellte Packung auf der Unterkante des Felds, bei „Feld füllen“ füllt das Foto das Feld. |
| „Anordnung“: „Kacheln mit großem Bild“ | Ab 600 px Breite je Schritt eine Kachel mit großem Bild, Name, Variante, Anwendungen je Packung, Preis, Preis je Anwendung und Grundpreis; schmaler eine Liste aus Zeilen (Bild links, Preis rechts), mit der Variante, wenn sie nicht wählbar ist. Anwendungen und Preis je Anwendung erscheinen nur, wenn die [Portionen je Packung](09-product-data.md) gepflegt sind. Mit „Kachel-Hintergrund“ bekommen die Kacheln eine Fläche. |
| „Varianten wählbar“ | Aus: Jeder Schritt zeigt seine erste verfügbare Variante als Text; in den Warenkorb kommt diese Variante. |
| „Beschriftung des Buttons“, „Summe im Button zeigen“ | Eigener Text statt „Alle in den Warenkorb“; die Summe steht im Knopf („… · 32,80 €“) statt in einer eigenen Zeile. |
| „Günstigste Packung je Anwendung zeigen“ | Eine Zeile unter dem Knopf, wenn eine andere Variante eines Schritts je Anwendung weniger kostet, z. B. der Nachfüllbeutel. Das Theme rechnet sie aus Preis und Anwendungen je Packung; ohne günstigere Variante erscheint nichts. |
| Schritt → „Bild“ | Ersetzt das Produktbild im Schritt, z. B. ein freigestelltes Packungsbild (PNG mit transparentem Grund) für die Kacheln. |
| „Schritte nummerieren“ | „01“, „02“ … groß in der Überschriften-Schrift, links neben dem Schritt (nebeneinander: darüber). |
| „„Alle in den Warenkorb“ zeigen“ | Gesamtpreis und Button unter den Schritten. |
| „Button-Stil“, „Button-Größe“ | Standard Primär (seit 30.11.2026; vorher Sekundär). Die mitgelieferten Vorlagen setzen den Stil selbst. |

**So verhält sich „Alle in den Warenkorb“:**

- Legt alle **verfügbaren** Produkte der Schritte in einem Schritt in den Warenkorb (gewählte Variante, ein Stück bzw. die Mindestmenge aus dem B2B-Katalog); danach öffnet sich der Warenkorb wie bei jedem Hinzufügen.
- **Ausverkaufte** Produkte stehen mit „Ausverkauft“ im Schritt und werden übersprungen; unter dem Button steht „1 ausverkauftes Produkt wird übersprungen.“
- Geht ein Produkt nicht (z. B. weil sein Bestand inzwischen fehlt), kommen die übrigen trotzdem hinein, und die Meldung nennt, was fehlt („Nicht hinzugefügt: …“).
- Produkte mit Abo-Option kommen als Einmalkauf in den Warenkorb, Produkte nur im Abo mit ihrem ersten Plan; sein Name steht unter dem Preis.
- Ohne JavaScript bleiben die Schritte mit Links zu den Produkten; Gesamtpreis und Button entfallen.

Das Theme gewährt keinen Routine-Rabatt. Möchten Sie einen anbieten, legen Sie unter **Rabatte** einen automatischen Rabatt an (z. B. ab drei Produkten aus einer Kollektion) und erwähnen ihn in der Einleitung. Schreiben Sie Schritte sachlich (Menge, Reihenfolge, Zeitpunkt), ohne Wirkversprechen.

## Info-Popup: Größen- und Dosiertabelle

Ein Link, ein Button oder eine Zeile öffnet ein Fenster mit Zusatzinformationen – etwa eine Größentabelle, Dosier- oder Fütterungstabelle oder einen Mahlgrad-Überblick. Im Picker (Kategorie „Aufklappen & Tabs“) gibt es vier Vorlagen: **„Info-Popup“**, **„Info-Popup: Tabelle“**, **„Info-Popup: Dosiertabelle“** und **„Info-Popup: Größentabelle“**.

| Einstellung | Wirkung |
|---|---|
| „Art“ | „Allgemein“, „Dosiertabelle“ oder „Größentabelle“ – setzt Beschriftung und Symbol, solange „Beschriftung“ leer ist. |
| „Beschriftung“, „Überschrift im Fenster“ | Text des Links und Überschrift im Fenster (leer = Beschriftung). |
| „Darstellung“ | „Textlink“, „Button“ oder „Zeile“; „Icon zeigen“. |
| „Kurzantwort“ | nur bei „Zeile“: Antwort am rechten Rand, z. B. „100 g ergeben etwa 50 Tassen“. Die ganze Zeile öffnet das Fenster. Ohne Fensterinhalt ist sie nur Text. Ist der Inhalt selbst ein kurzer Satz (bis 48 Zeichen) und die Kurzantwort leer, steht er gleich als Antwort da. Je Produkt verschieden: das Feld mit einem Metafeld verbinden, z. B. `custom.usage_short` (Einzeiliger Text) mit „4 Kapseln am Tag“. |
| „Aufklappbar“ | nur bei „Zeile“: Der Inhalt klappt in der Zeile auf statt in einem Fenster; die Zeile gehört dann zu den Aufklappern darüber und darunter und zeigt nur die Beschriftung, keine Kurzantwort. |
| „Quelle“ | „Text“, „Seite“ oder „Produkt-Metafeld“. |
| „Text“ | nur bei Quelle „Text“: formatierter Text ohne Tabellen. |
| „Seite“ | Shopify-Seite, deren Inhalt im Fenster erscheint. |
| „Metafeld“, „Feld im Metaobjekt“ | nur bei Quelle „Produkt-Metafeld“; Metafeld im Format `namespace.schlüssel`. |

**Größentabelle für alle Produkte (Seite):**

1. Admin → **Onlineshop → Seiten → Seite hinzufügen**, z. B. „Größentabelle“. Die Tabelle im Seiteneditor anlegen (Tabellen-Symbol in der Werkzeugleiste).
2. Produktseite → **„Block hinzufügen“** → **„Info-Popup: Größentabelle“** → **„Seite“**: diese Seite wählen.

**Tabelle je Produkt (Metafeld):** Quelle **„Produkt-Metafeld“** und den Schlüssel eintragen. Unterstützt werden Rich Text, ein- und mehrzeiliger Text, Seiten-Verweis, Datei (Bild) und Metaobjekt-Verweis – bei Metaobjekten liest der Block das Feld aus **„Feld im Metaobjekt“** (Standard `content`).

Ohne Inhalt bleibt der Block unsichtbar. Das Fenster schließt mit ×, Escape oder Klick daneben; ohne JavaScript klappt der Inhalt an Ort und Stelle auf.

## Vorteilsliste (USPs)

Block **„Vorteilsliste (USPs)“** – kurze Punkte wie „Versand in 24 h“ oder „Laborgeprüft“, z. B. unter den Kauf-Buttons. **„Anordnung“**: „Untereinander“ oder „Nebeneinander“. Nebeneinander legt **„Spalten auf großen Bildschirmen“** die Spaltenzahl fest: „Automatisch“ (so viele, wie Platz ist), 2 oder 3 – am Handy steht eine Spalte. **„Icon und Text zentrieren“** stellt das Icon über den Text, beides mittig.

- **Für alle Produkte gleich:** Unterblöcke **„Vorteil“** mit **„Text“** und **„Icon“**.
- **Je Produkt:** Metafeld `custom.usps` (Liste von einzeiligen Texten oder mehrzeiliger Text, eine Zeile je Vorteil). Ist es befüllt, ersetzt es die Unterblöcke; dann gilt das **„Icon“** im Block unter „Datenquelle“ für alle Einträge.

## Metafeld-Inhalt

Für jede Produktangabe ohne eigenen Block – Pflege, Material, Maße, Herkunft. Block **„Metafeld-Inhalt“**:

1. **„Überschrift“** eingeben, z. B. „Pflege und Handhabung“.
2. **„Metafeld“**: Schlüssel eintragen, z. B. `custom.care`.
3. **„Darstellung“** (erscheint, sobald ein Metafeld eingetragen ist): „Automatisch“, „Text“, „Liste“ (eine Zeile je Punkt) oder „Tabelle“ (Zeilen `Bezeichnung: Wert` oder JSON).
4. **„Text (wenn kein Metafeld befüllt ist)“**: Rückfall für Produkte ohne Wert. Gilt für alle Produkte mit dieser Vorlage.
5. **„Aufklappbar“** (Standard an) und **„Standardmäßig geöffnet“** (nur mit Überschrift).

**Kurze Werte** (ein Wort oder eine Zahl, bis 24 Zeichen) stehen ohne Aufklappen groß in derselben Zeile wie die Überschrift, z. B. „Haltbar nach dem Öffnen · 12 Monate“. Mit „Aufklappbar“ reiht sich die Zeile zwischen die Aufklapper ein, ohne steht sie für sich.

Ohne Wert und ohne Rückfalltext blendet sich der Block aus. Er funktioniert auch innerhalb eines Tabs.

## Datentafel: rollende Zahlen

Im Block **„Datentafel“** ist **„Zahlen beim ersten Sichtbarwerden einrollen“** standardmäßig an: Scrollt jemand zur Tafel, rollen die Werte einmal wie ein Zählwerk auf ihre echte Zahl. Einheiten und Trennzeichen bleiben stehen, die Tafel verändert ihre Größe nicht. Keine Animation, wenn die Tafel beim Laden schon sichtbar ist, bei „Bewegung reduzieren“ und ohne JavaScript; Screenreader lesen immer die echte Zahl. Wie Sie die Tafel befüllen, steht in [Produktdaten](09-product-data.md#datentafel-einrichten).

## Brotkrumen

Block **„Brotkrumen“** über dem Produkt: Startseite › Kollektion › Produkt. Die Kollektion wählt das Theme so:

1. Produkt-Metafeld **„Metafeld: Eltern-Kollektion“** (Standard `custom.breadcrumb_collection`, Typ Kollektion),
2. sonst die Kollektion, aus der die Person kommt (Adresse `/collections/…/products/…` oder, mit **„Zuletzt besuchte
   Kollektion verwenden“**, Standard an, die zuletzt besuchte),
3. sonst die Kollektion des Produkts mit dem alphabetisch ersten Handle – zuerst unter denen mit Kollektionsbild;
   „frontpage“ und „all“ zählen nicht. So steht in jeder Sprache dieselbe Kollektion da, und Aktionen ohne Bild („Sale“)
   rücken nach hinten.

Suchmaschinen sehen immer Stufe 1, die Kollektion aus der Adresse oder Stufe 3. Soll eine bestimmte Kollektion
erscheinen, setzen Sie das Metafeld.

**Am Handy** steht statt des ganzen Pfads ein Schritt zurück: ein Pfeil mit dem Namen der Ebene darüber, auf der Produktseite
also der Kollektion, im Beitrag dem Blog, sonst der Startseite. Im Beitrag entfällt dafür der Blogname in der Zeile über dem
Titel. Die strukturierten Daten nennen weiter den ganzen Pfad. Gehen die [Produktbilder](#produktbilder) bis an den Rand, steht
nur der Pfeil in ihrer Ecke; Screenreader lesen „Zurück zu …“ mit dem Namen der Ebene.

## Hervorgehobenes Produkt

Block und Abschnitt-Vorlage **„Hervorgehobenes Produkt“** zeigen ein beliebiges Produkt auf jeder Seite, mit Galerie (inklusive Video und 3D), Titel, Preis, Variantenauswahl, Kaufoptionen und Kauf-Buttons wie auf der Produktseite.

1. **„Produkt“** wählen. Ohne Produkt zeigt der Editor eine Aufforderung.
2. Unter **„Inhalt“** die Teile ein- oder ausschalten: **„Galerie anzeigen“** (mit **„Anordnung auf großen Bildschirmen“** – „Slider“ mit Vorschaubildern, Standard, oder „Raster“ –, **„Aufteilung Bild / Inhalt“**, **„Position der Medien“** („Links“ oder „Rechts“) und **„Seitenverhältnis“**), **„Titel anzeigen“** (mit **„Etikett-Zeile anzeigen“**), **„Preis anzeigen“**, **„Verwandte Produkte anzeigen“** (Standard aus), **„Variantenauswahl anzeigen“** (mit **„Darstellung“**), **„Kaufoptionen (Abo) anzeigen“** (mit **„Darstellung“**: „Zeilen“ oder „Reiter“), **„Kauf-Buttons anzeigen“** (mit **„Menge anzeigen“** und **„Dynamische Checkout-Buttons anzeigen“**) und **„Link „Details ansehen“ anzeigen“**.

**„Darstellung“ „Karte“** bringt alles auf einen Bildschirm, etwa auf der Startseite: links die Packung groß auf eigener Fläche, rechts Titel, Kennzahlen, Größe, Abo oder Einmalkauf und unten der Kaufknopf über die ganze Breite. Den Abstand des Abos wählt die Kundschaft in einem Auswahlfeld, beim Einmalkauf steht ein höherer Vergleichspreis als „statt 39,80 €“ darunter. Es gelten dieselben Bedingungen wie bei „Reiter“ (eine Plan-Gruppe mit höchstens vier Abständen), sonst stehen die Pläne einzeln da. Galerie, Menge, dynamische Checkout-Buttons und Reichweitenrechner entfallen, ihre Einstellungen sind dann ausgeblendet. Freigestellte Bilder (PNG oder WebP) stehen auf dem Boden der Karte; JPEG-Fotos füllen die Fläche, ebenso alle Bilder, wenn die **„Bildanpassung“** (Theme-Einstellungen → „Produktdaten“) auf „Feld füllen (zuschneiden)“ steht. Standard ist „Ausführlich“.

Eigene Texte oder Badges setzen Sie als weitere Blöcke daneben in denselben Abschnitt; innerhalb des Blocks sind nur App-Blöcke möglich.

## Metafelder der Produktseite

| Metafeld | Typ | Wofür |
|---|---|---|
| `reviews.rating`, `reviews.rating_count` | Bewertung, Ganzzahl | Bewertungssterne (von der Bewertungs-App befüllt) |
| `custom.delivery_days` | Einzeiliger Text, z. B. `3` oder `3-5` | Lieferzeit je Produkt im Block „Lieferdatum“ |
| `custom.usps` | Liste von einzeiligen Texten oder mehrzeiliger Text | Vorteilsliste je Produkt |
| `custom.breadcrumb_collection` | Kollektion | Eltern-Kollektion in den Brotkrumen |
| `custom.siblings`, `custom.sibling_name`, `custom.sibling_swatch` | Produkt (Liste) oder Kollektion; Einzeiliger Text; Farbe oder Datei | Block „Verwandte Produkte“ und Produktkarten, siehe [Produktdaten](09-product-data.md#verwandte-produkte-einrichten) |
| `shopify--discovery--product_recommendation.complementary_products` | Produkt (Liste) | ergänzende Produkte aus Search & Discovery |
| eigener Schlüssel, z. B. `custom.bought_together` | Produkt (Liste) | „Häufig zusammen gekauft“ mit Quelle „Produktlisten-Metafeld“ |
| eigener Schlüssel, z. B. `custom.care`, `custom.size_chart` | Rich Text, Text, Seite, Datei oder Metaobjekt | „Metafeld-Inhalt“, „Info-Popup“ |

Alle Metafelder für Kennzahlen, Datentafel, Inhaltsstoffe und Siegel stehen in [Produktdaten](09-product-data.md), die Pflichtangaben in [Pflichtangaben](11-compliance.md).

### Eine Leitfarben-Fläche je Bildschirm

Auf einer Produktseite mit Kaufoptionen gehört die Leitfarbe der gewählten Kaufart (und der Datentafel). Preis pro Einheit der Kennzahlen, das Ergebnis von Reichweiten- und Ersparnisrechner und die Summe „Häufig zusammen gekauft“ stehen dort auf Karton mit Tinte, damit der Blick einen Halt hat. Ohne Kaufoptionen (Produkt ohne Abo) bleiben sie in der Leitfarbe. Es gibt dafür keine Einstellung.
