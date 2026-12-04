# Stile (Presets)

Refill gibt es in drei Stilen. Alle drei nutzen denselben Code, dieselben Blöcke und dieselben Metafelder. Sie unterscheiden sich in Gestaltung, Startseite, Produktvorlage und den Begriffen für Portion und Preis.

## Überblick

| | Refill | Mortar | Pumice |
|---|---|---|---|
| Branche | Nahrungsergänzung, Sporternährung | Gewürze, Tee, Kaffee | Naturkosmetik, Drogerie |
| Gestaltung | Stil „Etikett“: Papier, Tinte und Gelb als Leitfarbe, eckig, kräftige Linien | Stil „Kontor“: Papier, Karton, Dunkelbraun als Tinte und Ocker als Leitfarbe, gerundet, Banderole, Doppellinien, Anhänger-Schilder | Stil „Flakon“: Papier, Karton, Tannengrün als Tinte und Mint als Leitfarbe, stark gerundet, Klarglas-Etikett, Haarlinien, luftige Abstände |
| Überschriften-Schrift | Anton, Versalien | Fraunces, wie eingegeben, Betonung kursiv | Jost leicht, wie eingegeben |
| „Ecken“ | „Eckig“ | „Rund“, Buttons als Pille | „Sehr rund“, Buttons und Eingabefelder als Pille |
| „Bezeichnung der Portion“ | „Tagesdosis“ | „Tasse“ | „Anwendung“ |
| „Preis pro“ | „Tag“ | „Tasse“ | „Anwendung“ |
| „Stil eigener Badges“ | „Neutral (Rahmen)“ | „Akzentfarbe“ | „Neutral (Rahmen)“ |
| Pflichtangaben: „Produktart“ | „Nahrungsergänzung“ | „Lebensmittel (z. B. Tee, Gewürze)“ | „Kosmetik“ |
| Datentafel: „Tafeltyp“ | „Nahrungsergänzung (Menge · % NRV)“ | „Lebensmittel (pro 100 g · pro Portion)“ | keine Datentafel |
| Kopfzeile | Linie unten, Ankündigung in Tinte, im Mega-Menü ein hervorgehobenes Produkt als gelbes Feld, Warenkorb als dunkles Feld mit Anzahl | Versalien mit weitem Abstand, Untermenü gleitet auf, Suche klappt in der Leiste aus, Globus, klebt immer | Linie unten, Ankündigung in Tannengrün, Menüpunkte als Pillen, Untermenü nach Inhalt mit Bildkacheln, Suche, Konto und Warenkorb als Text |
| Produktgalerie | Raster | Slider mit Vorschaubildern links | Mosaik |
| Kollektion | 4 Spalten, 20 : 21, Kopf mit Anzahl ohne Bild, gelbe Brecher-Kachel nach Produkt 5 | 4 Spalten, 20 : 21, Kopf mit Anzahl ohne Bild, Unterkollektionen aus dem Hauptmenü, ockerfarbene Brecher-Kachel nach Produkt 5 | 4 Spalten, 20 : 21, Kopf mit Anzahl ohne Bild, Unterkollektionen aus dem Hauptmenü, mintfarbene Brecher-Kachel nach Produkt 5 |
| Produktkarten beim Überfahren | Zoom mit Bewegung zur Maus, Fuß der Karte in der Leitfarbe | Zweites Bild, kein Zoom | Leichter Zoom |
| „Vergleichen“ auf Produktkarten | aus (Vergleich über die Produktseite und die Seite „Vergleich“) | aus (wie Refill) | aus (wie Refill) |
| Warenkorb nach dem Hinzufügen | „Seitenleiste“ | „Seitenleiste“ | „Seitenleiste“ |
| Animation | Handschrift „Schnitt – hart und schnell“: Flächen stehen mit Schnitt da, der Inhalt wird hineingestellt, Überschriften zeilenweise aus der Kante, Karten mit Schnitt; Seitenwechsel blendet über | Handschrift „Ruhig“: Flächen und Karten heben sich an, Buttons geben beim Drücken nach | Handschrift „Weich“: Bilder zuerst, Text aus kurzer Maske, Seitenwechsel steigt auf |

Alle Werte lassen sich nachträglich ändern. Die Begriffe stehen unter **Theme-Einstellungen → „Produktdaten“**, Produktart und Tafeltyp in den Blöcken **„Pflichtangaben“** und **„Datentafel“** der Produktvorlage, Kopfzeile in [Kopfzeile und Navigation](04-header.md), Karten und Kollektion in [Kollektionen und Produktkarten](05-collections.md), Galerie in [Produktseite](06-product-page.md), Animation in [Animation](08-animation.md).

## Refill – Nahrungsergänzung

**Startseite:** Regal-Aufmacher, „Erneut bestellen“, Etikett-Tafel, Vorteils-Leiste, Bestseller, Produktfinder, Vergleich Abo gegen Einmalkauf, „So funktioniert das Abo“ (Zeitleiste mit Füllbalken), „Inhaltsstoffe im Fokus“, Angebot mit Countdown (nach der Installation ausgeschaltet), häufige Fragen, Blogbeiträge.

**Produktseite:** Produktbilder, Titel mit Bewertungssternen, Kennzahlen (Tagesdosis, Reichweite, Preis pro Tag), Variantenauswahl, Kaufoptionen mit Füllbalken, Preis, Kauf-Buttons, Lieferdatum, Abholung, „Vergleichen“, Info-Popup, Profil-Skalen, Reichweiten- und Ersparnisrechner, Siegel, Vorteilsliste, Beschreibung, „Pflege und Handhabung“ (Metafeld-Inhalt), Pflichtangaben, Produktsicherheit, „Häufig zusammen gekauft“. Darunter der Abschnitt „Datentafel und Inhaltsstoffe“ mit **„Datentafel“** und **„Inhaltsstoffe: Im Fokus“**, der Vergleich Abo gegen Einmalkauf, eine Routine, Empfehlungen und „Zuletzt angesehen“ – ohne Trennlinien zwischen den Abschnitten.

**Pflichtangaben:** Produktart „Nahrungsergänzung“. Die **„Standard-Bezeichnung (Nahrungsergänzung)“** und die **„Standard-Hinweise“** gelten für alle Produkte ohne eigenes Metafeld. Produkte, die keine Nahrungsergänzung sind (z. B. Proteinriegel), erhalten das Tag aus **„Ausschluss-Tag für Standardangaben“** (Standard `kein-nem`).

**Vorgeschlagene Metafelder:** `custom.data_table` (Datentafel), `custom.other_ingredients` (Zutaten), `custom.usage` (Verzehrempfehlung), `custom.warnings`, `custom.certifications`.

Die Vorlage **Produkt (Abo)** (`product.subscription`) stellt die Kaufoptionen direkt unter den Preis, siehe [Abo](10-subscriptions.md).

## Mortar – Gewürze, Tee, Kaffee

**Startseite:** Regal-Aufmacher (Lücke „Leer in 8 Tassen“), „Erneut bestellen“, Etikett-Tafel „Tasse für Tasse“ mit Füllbalken, Vorteils-Leiste, Bestseller (acht Karten), „Tee des Monats“ (hervorgehobenes Produkt), Produktfinder, Vergleich Abo gegen Einmalkauf, „So funktioniert das Abo“ (Zeitleiste mit Füllbalken über 21 Tage), „Herkünfte im Fokus“ (vier Anbaugebiete mit Brühangabe), Angebot mit Countdown (nach der Installation ausgeschaltet), häufige Fragen, Blogbeiträge (aus dem Blog `news`; fehlt er, blendet sich der Abschnitt aus).

**Produktseite:** wie Refill, ohne Siegel-Block, mit Info-Popup „Welche Beutelgröße?“, Profil-Skalen und Vorteilen in einer Reihe. Unter der Kaufspalte stehen **„Datentafel“** mit Tafeltyp Lebensmittel (Nährwert · pro 100 g · pro Portion) und **„Anwendung“** mit der Überschrift „Zubereitung“ und Kennwerten wie „85 °C · 3 min · 2 g / 250 ml“.

**Vorlage „Produkt (Nachfüllen)“** (`product.refill`): für Ware in einer Dose oder einem Glas mit Nachfüllpackung, in der Demo die Gewürze. Unter dem Titel steht die Aussage „Dose einmal kaufen. Aus dem Beutel nachfüllen.“, die Packungen stehen als Zeilen, darunter ein Hinweis zur Nachfüllpackung. Die Kaufoptionen zeigen keinen Füllbalken, und es gibt keine Kennzahlen pro Tasse. Weisen Sie die Vorlage im Produkt rechts unter **„Theme-Vorlage“** zu (`refill`). Ob „Einmal kaufen“ vorausgewählt ist, steuert die Theme-Einstellung **„Abo vorauswählen“** für alle Vorlagen gemeinsam (im Stil Mortar aus).

**Kennzahl als Skala:** Im Block **„Kennzahlen“** lassen sich bis zu zwei weitere Werte ergänzen. Ein Wert wie „3/5“ erscheint als Balken – gut für Röstgrad, Schärfe oder Intensität.

**Vorgeschlagene Metafelder:** `custom.data_table` (Nährwerte), `custom.ingredients` (Zutaten), `custom.preparation` (Zubereitungsschritte).

> Die Zubereitungsschritte und Kennwerte in der Vorlage sind ein Tee-Beispiel. Solange `custom.preparation` bei einem Produkt leer ist, erscheint dieser Beispieltext. Befüllen Sie das Metafeld je Produkt oder ändern Sie Schritte und Kennwerte im Block.

## Pumice – Naturkosmetik und Drogerie

**Startseite:** Regal-Aufmacher mit Packungen im wahren Größenverhältnis (Lücke „Leer in 4 Wochen“ neben dem Nachfüllbeutel), „Erneut bestellen“, Etikett-Tafel „Nachfüll-Daten“ (je 100 ml in der Flasche und aus dem Beutel) mit Füllbalken, Vorteils-Leiste, Bestseller (acht Karten), Produktfinder, Vergleich „Nachfüllen statt neu kaufen“, „So funktioniert der Nachfüll-Plan“ (Zeitleiste mit Füllbalken über 16 Wochen), „Rohstoffe im Fokus“ (vier Rohstoffe mit INCI-Namen), Mengen-Aktion (zwei Zellen „2 Beutel −5 %“ und „3 Beutel −10 %“, nach der Installation ausgeschaltet, weil sie die Rabatte des Shops braucht), häufige Fragen, Blogbeiträge.

**Produktseite:** wie Refill, ohne Siegel-Block, mit Kennzahlen unter dem Titel, Info-Popup „Welche Größe passt?“ und Vorteilen nebeneinander. Darunter **„Anwendung“** mit der Überschrift „Anwendung“ und **„Inhaltsstoffe: Im Fokus“**. Eine Datentafel ist nicht enthalten; bei Bedarf fügen Sie den Block **„Datentafel“** mit **„Eigene Spalten“** hinzu.

**Pflichtangaben:** Produktart „Kosmetik“: „Inhaltsstoffe (INCI)“, „Anwendung“, „Verantwortliche Person“ und „Haltbarkeit nach dem Öffnen“ aus `custom.pao` (z. B. „12 M“).

**Vorgeschlagene Metafelder:** `custom.inci` (INCI-Liste), `custom.usage` (Anwendung), `custom.pao`, `custom.key_ingredients`.

> Die Zahlen in Regal, Etikett-Tafel, Vergleich und Zeitleiste der Startseite sind ein Beispiel (Flüssigseife, sechs Wäschen am Tag, ein Beutel alle 16 Wochen). Ersetzen Sie sie durch die Werte Ihres eigenen Leitprodukts.

## Gemeinsam in allen Stilen

- **Kollektionen und Produkte** sind in den Vorlagen von Mortar und Pumice nicht vorbelegt: Die Kollektionsliste zeigt alle Kollektionen mit Produkten, Produktfinder und Probierset verweisen auf „Alle Produkte“, bis Sie eigene Kollektionen wählen.
- **Menüs**: Mortar und Pumice nutzen die in jedem Shop vorhandenen Menüs „Main menu“ und „Footer menu“.
- **Logo-Leisten** sind bewusst ohne Beispiel-Logos: Erfundene Presse-Erwähnungen wären irreführend.
- **Bewertungssterne** und **„Häufig zusammen gekauft“** (Quelle „Automatisch“) stehen in allen Produktvorlagen; ohne Bewertungs-App bzw. ohne Empfehlungen bleiben sie unsichtbar.
- **Bedienhilfen-Panel** und der Knopf **„Follow on Shop“** sind in allen Stilen aus.

## Tiernahrung und andere Branchen

Für Tiernahrung gibt es keinen eigenen Stil. Stellen Sie einen der drei Stile so ein:

| Einstellung | Wert |
|---|---|
| Theme-Einstellungen → „Produktdaten“ → „Bezeichnung der Portion“ | „Fütterung“ |
| Theme-Einstellungen → „Produktdaten“ → „Preis pro“ | „Tag“ |
| Block „Datentafel“ → „Tafeltyp“ | „Futtermittel (analytische Bestandteile)“ oder „Fütterungstabelle (Gewicht · Menge)“ |
| Block „Pflichtangaben“ → „Produktart“ | „Futtermittel“ |

Im Block-Picker gibt es die Datentafel direkt in den passenden Varianten: „Datentafel: Supplemente“, „Datentafel: Nährwerte“, „Datentafel: Futtermittel“, „Datentafel: Fütterung“, „Datentafel: Zusammensetzung“ und „Datentafel: Zusammensetzung (INCI)“.

Für alle übrigen Verbrauchsgüter wählen Sie „Portion“ bzw. „Anwendung“ und die Produktart „Sonstiges“.

## Was „Portion“ und „Preis pro“ bewirken

- **„Bezeichnung der Portion“** erscheint in der Kennzahlenleiste, auf Produktkarten, im Kopf der Datentafel und in den strukturierten Daten, z. B. „Tasse 2 g“.
- **„Preis pro“** steuert den Wert „€ pro Tag“ bzw. „€ pro Tasse“. „Tag“ rechnet mit den Portionen pro Tag, alle anderen Werte mit einer Portion (Preis geteilt durch Portionen je Packung).

Woher die Zahlen kommen, beschreibt [Produktdaten](09-product-data.md).
