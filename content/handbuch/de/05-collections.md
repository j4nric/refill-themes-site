# Kollektionen und Produktkarten

Produktkarten erscheinen überall, wo Produkte in einem Raster stehen: Kollektion, Suche, „Produkte aus Kollektion“, Empfehlungen, „Zuletzt angesehen“. Ihr Aussehen stellen Sie einmal zentral ein. Die Kollektionsseite selbst besteht aus den Blöcken **„Kollektion: Kopfbereich“**, **„Unterkollektionen“** und **„Kollektion: Produktliste“**.

## Produktkarten

**Theme-Einstellungen → „Produktdaten“ → „Produktkarten“** – gilt für alle Raster im Shop:

**Aufbau der Karte (Stil „Etikett“):** Die Karte hat einen 1-px-Rand in Tinte. Oben das Bild auf der Bildfläche des Farbschemas (Seitenverhältnis 20 : 21, also 1 : 1,05; freigestellte Packungen stehen unten), in der linken oberen Ecke ein [Badge](#badges) wie „Angebot“, wenn das Produkt eines hat. Darunter der Name (immer ganz; die Karten einer Reihe bleiben auf einer Linie, auch wenn ein Name länger ist), das Häkchen „Vergleichen“, der Reichweiten-Strich und die Bewertungssterne. Direkt über dem Preis stehen bis zu drei gleiche Zeilen, links der Name, rechts die Zahl: die **Größe** (als Auswahl; bei nur einer Ausführung als Text), der **Preis pro Tag** bzw. Portion und die **Abo-Ersparnis**. Ganz unten der **Fuß**: Preis groß in der Überschriften-Schrift (ein Streichpreis klein darüber, der Grundpreis darunter) und rechts „In den Warenkorb +“. Der ganze Fuß ist der Knopf – ein Klick auf den Preis legt also ebenfalls in den Warenkorb bzw. öffnet die Auswahl; beim Überfahren färbt er sich in der Leitfarbe. Mit der Tastatur ist er ein einziger Tab-Stopp. Passen Preis und Knopftext nicht nebeneinander (zwei Spalten am Handy, lange Texte), steht der Knopftext rechtsbündig darunter. Der Stil-Schalter **„Karten“ → „Kachel“** (Theme-Einstellungen → „Stil“) nimmt den Rand weg und rundet nur das Bild.

Den Preis pro Tag zeigt die Karte auch bei mehreren Packungsgrößen: Er gilt für die günstigste Variante (deren Preis steht als „ab …“ im Fuß), mit deren Portionen; sind die Portionen nur am Produkt hinterlegt, nur dann, wenn die günstigste Variante die erste ist (so legt der Import die Portionen am Produkt an).

**Reichweiten-Strich:** Unter dem Titel zeigt jede Karte, wie lange eine Packung reicht („Reicht · 30 Tage“), dazu einen kurzen Balken (voll ab 100 Tagen). Die Zahl kommt aus den Portionen der Variante bzw. des Produkts (Theme-Einstellungen › Produktdaten). Je Liste blendet ihn nur **„Karten-Detail“** → „Minimal“ aus (siehe unten). Die Kennzahlen-Zeile mit Portion und Portionen ist Standard aus und lässt sich in den Theme-Einstellungen einschalten (siehe unten). Mit **„Reichweite zählen in: Portionen“** (Theme-Einstellungen › Produktdaten) zeigt der Strich die Portionen je Packung, z. B. „Ergibt · 50 Tassen“, voll ab 100 Portionen (bei einer Portion am Tag dieselbe Füllung wie in Tagen), siehe [Produktdaten](09-product-data.md#reichweite-in-portionen-statt-tagen).


| Einstellung | Wirkung | Standard |
|---|---|---|
| „Bewertungssterne“ | Sterne und Anzahl der Bewertungen unter dem Titel, siehe [Produktseite](06-product-page.md#bewertungssterne). | an |
| „Farbfelder anzeigen“ | Farbfelder (Swatches) auf Karten, in der Variantenauswahl und in Filtern. | an |
| „Verwandte Produkte auf Karten zeigen“ | Sorten, die eigene Produkte sind (Duft, Geschmack), als Farbfelder unter dem Titel, siehe [Verwandte Produkte auf Karten](#verwandte-produkte-auf-karten). | aus (Stil Pumice: an) |
| „Zweites Bild beim Überfahren“ | Mit der Maus blendet die Karte weich auf das zweite Produktbild über (nur bei Produkten mit mindestens zwei Bildern). | aus |
| „Zweites Bild am Handy durch Wischen“ | Wischen auf dem Bild der Karte zeigt das zweite Produktbild; zwei Punkte weisen darauf hin. Antippen öffnet weiter das Produkt. Nicht in Reihen, die selbst zur Seite laufen. Braucht „Zweites Bild beim Überfahren“. | aus (Stil Mortar: an) |
| „Bildbewegung beim Überfahren“ | „Keine Bewegung“, „Leichter Zoom“ oder „Zoom mit Bewegung zur Maus“. | Zoom mit Bewegung zur Maus |
| „Titel beim Überfahren unterstreichen“ | Unterstreicht den Produkttitel, sobald die Maus über der Karte steht. | an |
| „Titelfarbe beim Überfahren“ | „Akzent“, „Text“ (keine Farbänderung) oder „Sekundärtext“ aus dem Farbschema der Karte, oder eine Markenfarbe. | Akzent |
| **Kaufen auf Produktkarten** | | |
| „Varianten auf der Karte wählen“ | Geschmack, Farbe oder Packungsgröße direkt auf der Karte wählen. Aus: kompakte Karten, „In den Warenkorb“ öffnet eine Auswahl im Dialog (siehe [Kompakte Karten](#kompakte-karten-ohne-variantenwahl)). | an |
| „Schnellkauf auf Produktkarten“ | Knopf „In den Warenkorb“ bzw. „Optionen wählen“ auf der Karte; ausverkaufte Produkte zeigen an derselben Stelle einen grauen, gesperrten Knopf „Ausverkauft“. Ist die Variante nur noch vorbestellbar, heißt er „Vorbestellen“. | an |
| „Kürzere Karten am Handy“ | Siehe [Kürzere Karten am Handy](#kürzere-karten-am-handy). | aus (Stil Mortar: an) |
| „Bevorzugte Option für Karten“, „Optionen für Packungsgrößen“ | Reihenfolge und Darstellung der Optionszeilen, siehe unten. | – |

Darunter folgen eigene Badges und Badge-Farben (siehe [Badges](#badges)).

**Kennzahlen und Preis pro Tag:** Die Zeile mit Portion und Portionen schalten Sie für alle Listen gemeinsam ein: Theme-Einstellungen → „Produktdaten“ → **„Kennzahlen anzeigen (Portion, Portionen)“** (Standard aus; erscheint erst, wenn dort ein Metafeld für Menge je Portion oder Portionen pro Packung eingetragen ist). Sie gilt für die Kollektionsseite, „Produkte aus Kollektion“ und die Suche. **„Preis pro Tag bzw. Portion anzeigen“** gibt es in den Theme-Einstellungen und zusätzlich als Schalter in „Kollektion: Produktliste“ und „Produkte aus Kollektion“; der Schalter im Block erscheint nur, wenn die Theme-Einstellung an und das Metafeld für Portionen eingetragen ist.

**Bildformat:** Theme-Einstellungen → „Produktdaten“ → „Produktkarten“ → **„Bildformat“** (20 : 21 als Standard, 1 : 1, 4 : 5, 9 : 16) und **„Bildanpassung“** („Ganzes Bild zeigen“ oder „Feld füllen (zuschneiden)“) gelten für alle Listen ohne eigenes Feld: Suche, Empfehlungen, „Zuletzt angesehen“, „Inhaltsstoff: Produkte“ und Produktfinder. „Kollektion: Produktliste“ und „Produkte aus Kollektion“ haben eigene Felder; sie haben Vorrang.

**Karten-Detail:** Wie viel eine Karte zeigt, legen Sie je Liste mit **„Karten-Detail“** fest:

| Wert | Die Karte zeigt |
|---|---|
| „Wie Theme-Einstellungen“ (Standard) | alles, was unter Theme-Einstellungen → „Produktdaten“ eingeschaltet ist |
| „Kompakt (ohne Profil-Skalen und ‚Vergleichen‘)“ | wie oben, ohne Profil-Skalen und ohne das Häkchen „Vergleichen“ |
| „Minimal (nur Bild, Titel, Preis)“ | zusätzlich ohne Reichweiten-Strich, Preis pro Tag, Kennzahlen, Variantenwahl und verwandte Produkte |

Der Grundpreis (z. B. „16,86 €/100 g“) bleibt in jeder Stufe sichtbar: Die Preisangabenverordnung verlangt ihn bei Waren nach Gewicht, Volumen oder Länge in der Regel überall, wo ein Preis steht. Das Feld gibt es in „Produkte aus Kollektion“, „Kollektion: Produktliste“, „Suche: Ergebnisse“ (auch für die Vorschläge bei leerer Suche), „Inhaltsstoff: Produkte“, „Zuletzt angesehen“, „Produktfinder“ (Ergebnisse auf der Seite) und im Abschnitt „Produktempfehlungen“. Eigener Schalter daneben bleibt **„Variantenwahl auf der Karte“** (Standard: an, siehe [Kompakte Karten](#kompakte-karten-ohne-variantenwahl)); er erscheint nicht bei „Minimal“.

**Wischreihe am Handy:** „Produkte aus Kollektion“, „Kollektionsliste“, „Zuletzt angesehen“ und „Produktempfehlungen“ haben **„Darstellung am Handy“**: „Raster“ (Standard) oder „Wischreihe“. Unter 750 px Fensterbreite stehen die Karten dann in einer Zeile zum seitlichen Wischen, die nächste Karte ist angeschnitten; liegt der Block direkt im Abschnitt, läuft die Zeile bis an beide Bildschirmränder. Ab 750 px bleibt das Raster. Das spart Höhe auf Startseiten mit mehreren Produktreihen. Die Karten sind in der Wischreihe breiter als im zweispaltigen Raster; „Spalten auf kleinen Bildschirmen“ ist bei „Wischreihe“ ausgeblendet. „Zuletzt angesehen“ hat diese Einstellung nur in der Darstellung „Karten“; der „Streifen“ lässt sich am Handy immer wischen.

Produkttitel stehen auf Karten immer ganz, auch lange. Preise und Knöpfe einer Reihe bleiben dabei auf einer Linie. Im Warenkorb-Drawer und bei Empfehlungen im Warenkorb enden sehr lange Titel mit „…“. Überschriften und Titel trennen Wörter nur, wenn ein Wort allein nicht in die Zeile passt.

### Bildbewegung beim Überfahren

- **„Leichter Zoom“** vergrößert das Bild um wenige Prozent.
- **„Zoom mit Bewegung zur Maus“** vergrößert ebenso und verschiebt das Bild um höchstens ein paar Pixel entgegen der Mausbewegung – das Bild wirkt plastisch, ohne dass eine Kante sichtbar wird.
- Beide wirken nur mit Maus, nicht auf Touch-Geräten und nicht bei „Bewegung reduzieren“. Mit **„Zweites Bild beim Überfahren“** kombinierbar: Dann zoomen beide Bilder gemeinsam.

### Titel beim Überfahren

Die ganze Karte ist ein Link. Damit sichtbar ist, welche Karte gleich geöffnet wird, hebt sie den Titel hervor, sobald die Maus irgendwo über der Karte steht – und ebenso, wenn jemand per Tastatur zum Titel springt:

- **„Titel beim Überfahren unterstreichen“** schaltet die Unterstreichung an oder aus.
- **„Titelfarbe beim Überfahren“** wählt die Farbe aus dem Farbschema der Karte: „Akzent“ (Farbe der Links und Kaufknöpfe), „Text“ (Farbe bleibt) oder „Sekundärtext“. Alle drei sind im Farbschema gut lesbar. Dazu kommen die fünf Markenfarben: Ist eine davon auf dem Grund der Karte zu schwach (unter 4,5 : 1, etwa Akzent 1 auf dem dunklen Schema), zeigt die Karte dort die Textfarbe des Schemas. Freie Farben gibt es bewusst nicht, damit der Titel auf hellen und dunklen Schemata lesbar bleibt.
- Mit „Text“ und ausgeschalteter Unterstreichung bleibt der Titel ruhig; dann zeigt nur noch die Bildbewegung (falls aktiv) die Karte an.

### Varianten auf der Karte

Mit **„Varianten auf der Karte wählen“** kaufen Kundinnen und Kunden direkt aus der Liste, ohne die Produktseite zu öffnen:

- Jede Option mit mehreren Werten erscheint als **ruhige Zeile** über dem Knopf: links der Optionsname (z. B. GESCHMACK), daneben der gewählte Wert, rechts ein kleines Bearbeiten-Symbol (Stift über einem Quadrat).
- Ein Klick auf die Zeile zeigt die Werte darunter als Auswahlfelder, bei „Zeile in der Infobox“ am Computer als Streifen unten am Bild; das Produkt bleibt darüber zu sehen. Das Symbol wird zum ×. Es ist immer nur eine Zeile offen. Nach der Wahl bleibt die Zeile offen, damit man in Ruhe vergleichen kann; geschlossen wird sie mit dem × (oder per Tastatur mit Escape). Die Fläche hinter Symbol und × folgt der Einstellung „Ecken“ (eckig, leicht gerundet oder rund).
- Die Auswahl wechselt Bild (Variantenbild), Preis, Streichpreis und Grundpreis. Ausverkaufte oder nicht vorhandene Kombinationen sind durchgestrichen.
- **„In den Warenkorb“** legt genau die gewählte Variante in den Warenkorb, der sich danach öffnet. Ist „Abo vorauswählen“ aktiv und bietet die Variante ein Abo, kommt das Abo mit; die Karte zeigt dann den Abo-Preis (Einmalpreis durchgestrichen), den Preis pro Tag zum Abo-Preis und den Knopf „Im Abo dazu“.
- Produkte mit nur einer Variante haben keine Zeilen. Gibt es ein Produkt nur im Abo, heißt der Knopf **„Optionen wählen“** und öffnet die Schnellansicht.

Dieselben Zeilen erscheinen in **„Set zusammenstellen“**, bei **„Häufig zusammen gekauft“** und in der **Schnellansicht**. Die Produktseite behält ihre eigene Variantenauswahl.

So steuern Sie die Zeilen (gilt für alle vier Stellen):

| Einstellung | Bedeutung | Beispiel |
|---|---|---|
| „Bevorzugte Option für Karten“ | Optionsnamen, durch Komma getrennt. Diese Zeilen stehen oben, die übrigen folgen in der Reihenfolge des Produkts. | `Geschmack, Farbe, Sorte` |
| „Optionen für Packungsgrößen“ | Die Werte dieser Optionen erscheinen als Text-Felder, auch wenn sie Farbfelder haben. Alle anderen Optionen zeigen das Farbfeld neben dem Namen, sofern „Farbfelder anzeigen“ an ist und der Wert eins hat. Vorbelegt mit gängigen Namen in fünf Sprachen. | `Größe, Packungsgröße, Inhalt` |

Ohne JavaScript entfallen die Zeilen auf der Karte, und der Knopf führt auf die Produktseite.

### Kürzere Karten am Handy

Mit **„Kürzere Karten am Handy“** (Theme-Einstellungen → „Produktdaten“ → „Produktkarten“) passen mehr Produkte auf einen Bildschirm, ohne dass etwas fehlt:

- Packungsgröße und Preis pro Tag, Portion oder Tasse teilen sich eine Zeile: „100 g … 0,22 € / Tasse“.
- Der Kaufknopf wird zum Plus neben dem Preis. Er legt die Größe in den Warenkorb, die darüber steht, und zeigt danach einen Haken. Screenreader hören weiter „In den Warenkorb: Produktname“.
- Knöpfe, die etwas anderes sagen („Im Abo dazu“, „Vorbestellen“, „Optionen wählen“, „Ausverkauft“), behalten Text und eigene Zeile. Dasselbe gilt neben sehr langen Beträgen (ab neun Zeichen, etwa „1.194,00 €“).

Ab 750 px Fensterbreite ändert sich nichts.

### Kompakte Karten ohne Variantenwahl

Wo die Optionszeilen zu viel Platz brauchen – etwa in einer schmalen Reihe auf der Startseite oder bei den Empfehlungen –, schalten Sie im Block **„Variantenwahl auf der Karte“** aus (Standard: an). Den Schalter gibt es in denselben Blöcken wie „Karten-Detail“: „Produkte aus Kollektion“ (auch in Tabs), „Kollektion: Produktliste“, „Suche: Ergebnisse“, „Inhaltsstoff: Produkte“, „Zuletzt angesehen“, „Produktfinder“ (Ergebnisse auf der Seite) und im Abschnitt „Produktempfehlungen“. Er erscheint nur, wenn „Varianten auf der Karte wählen“ in den Theme-Einstellungen an ist und „Karten-Detail“ nicht auf „Minimal“ steht; ist es dort aus, verhalten sich alle Karten so wie hier beschrieben.

- Die Karte zeigt keine Optionszeilen und ist dadurch kürzer. Farbfelder (falls „Farbfelder anzeigen“ an ist) bleiben als kleine Vorschau.
- **„In den Warenkorb“** öffnet bei Produkten mit mehreren Varianten die **Schnellansicht** als Dialog: Bild, Preis, dieselben Optionszeilen, Abo-Auswahl und Menge, in der Reihenfolge der Produktseite (ohne Datentafel). Am Handy schiebt sie sich als Blatt über die volle Breite von unten ins Bild, am Desktop steht sie mittig mit Galerie links und Kaufbereich rechts. Der Fokus springt in den Dialog auf die erste Optionszeile; Escape, das × oder ein Klick daneben schließen ihn, danach steht der Fokus wieder auf dem Knopf der Karte. Nach dem Hinzufügen schließt sich der Dialog und der Warenkorb öffnet sich.
- Wählt die Schnellansicht ein Abo vor („Abo vorauswählen“ an oder Produkt nur im Abo), zeigt die Karte schon dessen Preis (Einmalpreis durchgestrichen, Grundpreis und Preis pro Tag bzw. Portion zum Abo-Preis) – denselben Betrag wie danach die Schnellansicht. Der Knopf heißt trotzdem „In den Warenkorb“, weil er nur die Schnellansicht öffnet. Steht „ab …“ vor dem Preis (mehrere Größen, „Preis auf der Karte“: günstigste Variante), bleibt es beim Einmalpreis.
- Bei Produkten mit nur einer Variante legt der Knopf direkt in den Warenkorb.
- Ohne JavaScript führt der Knopf auf die Produktseite.
- Der Knopf erscheint nur mit „Schnellkauf auf Produktkarten“.

### Bestimmte Variante zeigen

Karten zeigen das Hauptbild des Produkts und den Preis nach [„Preis auf der Karte“](#preis-auf-der-karte). In einer Kollektion „Nachfüllen“ stehen so lauter Flaschen mit dem Preis der Flasche. Tragen Sie in „Kollektion: Produktliste“ oder „Produkte aus Kollektion“ unter **„Gezeigte Variante auf der Karte“** ein, welche Variante die Karten zeigen: Teile des Variantentitels oder der Artikelnummer (SKU), durch Komma getrennt, z. B. `Nachfüllbeutel` oder `-NB`. Groß- und Kleinschreibung ist egal.

- Die Karte zeigt die erste passende Variante, die es zu kaufen gibt, in der Reihenfolge des Produkts. Bild, Preis (ohne „ab“), Grundpreis, Reichweite, Abo-Rabatt, Link, Optionszeilen und Schnellansicht gehören dann zu ihr, und „In den Warenkorb“ legt genau sie in den Warenkorb.
- Sind alle passenden Varianten ausverkauft, zeigt die Karte die erste davon mit dem Knopf „Ausverkauft“.
- Produkte ohne passende Variante sehen aus wie bisher. Filtert jemand die Liste, zählen nur Varianten, die zum Filter passen.
- Variantentitel werden übersetzt: In mehrsprachigen Shops tragen Sie die Wörter aller Sprachen ein (`Nachfüllbeutel, Refill pouch`) oder einen Teil der Artikelnummer. Sie ist in allen Sprachen gleich.
- Das Bild kommt aus dem Variantenbild in Shopify. Ohne Variantenbild bleibt das Hauptbild des Produkts.

### Verwandte Produkte auf Karten

Legen Sie jede Sorte (Duft, Geschmack, Farbe) als eigenes Produkt an, zeigt die Karte auf Wunsch auch die anderen: **Theme-Einstellungen → „Produktdaten“ → „Produktkarten“ → „Verwandte Produkte auf Karten zeigen“**. Welche Produkte zusammengehören, steht in einem Metafeld, siehe [Produktdaten](09-product-data.md#verwandte-produkte-einrichten).

- Unter dem Titel stehen bis zu vier Sorten als Farbfelder; die Sorte der Karte ist umrandet. Gibt es mehr, folgt „+2“. Ohne Farbe zeigt das Feld das Produktbild, ohne beides steht der Name da.
- Jedes Feld führt auf die Seite dieser Sorte. Der Rest der Karte öffnet wie immer das Produkt der Karte.
- Die Variantenwahl bleibt daneben stehen: oben die Sorte (ein anderes Produkt), unten die Packungsgröße. Nur wenn das Produkt selbst mehrere Farben mit Farbfeldern zur Wahl hat, bleibt es bei diesen – zwei Reihen Farben mit verschiedener Wirkung wären verwirrend.
- Bei „Karten-Detail“ → „Minimal“ entfällt die Reihe.
- Mit der Einstellung stehen die Sorten auch in der Schnellansicht. Dort wechselt ein Klick das Produkt im selben Fenster.
- Karten sehen aus Rücksicht auf die Ladezeit nur die ersten fünf Einträge des Metafelds an. Stellen Sie die wichtigsten Sorten nach vorn. Sind mehr als fünf verbunden, kann „+2“ auch Produkte mitzählen, die gerade nicht veröffentlicht sind.

### Badges

**Am Foto** steht, was nur wenige Produkte haben: „Ausverkauft“, „Angebot −12 %“ und bis zu zwei eigene Badges aus dem Produkt-Tag `badge:…` oder einem Metafeld (siehe [Produktdaten](09-product-data.md#badges-auf-produktkarten)). **Unten beim Text** steht, was viele Produkte haben: der Abo-Rabatt als Zeile über dem Preis („Abo · −10 %“) und Angaben aus Metafeldern wie „90 °C · 3 min“ links neben dem Preis pro Tasse. So bleiben die Fotos frei, und ein Angebot fällt auf.

Auf breiten Karten sind zwei Badges zu sehen, auf schmalen (zwei Spalten am Handy) das wichtigste: zuerst „Ausverkauft“, dann „Angebot“, dann Ihre eigenen. Screenreader lesen alle vor.

**Form:** **Theme-Einstellungen → „Stil“ → „Badges am Foto“**

| Auswahl | Aussehen |
|---|---|
| **„In einer Aussparung“** (Standard) | Das Foto macht dem Badge Platz. Ohne Eckenrundung ist das eine Stufe, um die auch der Rahmen der Karte läuft, mit Rundung ein weicher Bogen. |
| **„Papieranhänger“** | Schild mit gestutzten Ecken und Öse in der Schrift der Überschriften, ebenfalls in einer Aussparung (Standard im Stil „Mortar“) |
| **„Bündig in der Ecke“** | Schild auf dem Foto, bündig in der linken oberen Ecke. Richtig, wenn hinter Ihren Karten ein Farbverlauf liegt: Eine Aussparung ist immer einfarbig. |

Die Form gilt auch für das Produktbild, die Hervorhebung im Menü, Popup, Schnellansicht und Info-Fenster (dort hat das Kreuz seine eigene Ecke), die Brecher-Kachel, die Blöcke „Badge“ und „Siegel & Zertifikate“ und für alles, was in einer Ecke am Bild steht: Name der Kollektion, Bildunterschrift, Abspielknopf von Videos, Pfeile des Karussells, Scroll-Story und Video-Reels.

**Inhalt und Ort:** **Theme-Einstellungen → „Produktdaten“**

| Einstellung | Wirkung |
|---|---|
| **„Etikett an der Karte“** | „Abo-Rabatt“ oder „Metafeld“, etwa für die Brühangabe eines Tees |
| **„Ort des Etiketts“** | „Unten beim Text“ (Standard) oder „Am Foto“. Am Foto steht es als erstes Badge. |
| **„Abo-Rabatt zusätzlich über dem Preis“** | Nur bei „Metafeld“: zeigt neben der Angabe aus dem Metafeld auch die Abo-Zeile. Die Karten werden dadurch höher. |
| **„Rabatt in Prozent am Badge „Angebot““** | „Angebot −12 %“ statt „Angebot“. Die Zahl ist abgerundet, damit sie nie mehr verspricht, als der Preis hält. Mit der Variantenwahl auf der Karte ändert sie sich mit. Zeigt die Karte den Abo-Preis, steht dort nur „Angebot“, denn durchgestrichen ist dann der Einmalpreis. |
| **„Stil eigener Badges“** | „Neutral“, „Akzentfarbe“ oder „Leitfarbe“ |
| **„Badges auch am Produktbild“** | Dieselben Badges am ersten Bild der Produktseite, in „Hervorgehobenes Produkt“ und in der Schnellansicht (Standard an). Sie folgen der gewählten Variante; mit gewähltem Abo steht nur „Angebot“ ohne Zahl. |

Haben die Abo-Pläne eines Produkts verschiedene Rabatte, nennt die Karte den Rabatt des vorausgewählten Plans – desselben, den „In den Warenkorb“ nimmt; ist kein Abo vorausgewählt, heißt es „bis zu −15 %“. In Listen mit dem Karten-Detail „Minimal“ entfallen Abo-Zeile und Metafeld-Angabe.

Eigene Farben für bestimmte Badges: **Theme-Einstellungen → „Produktdaten“ → „Badge-Farben“**. Tragen Sie unter **„Badge 1: Text“** den Text des Badges ein (z. B. `Neu`; Groß- und Kleinschreibung egal), danach erscheinen **„Hintergrund“** und **„Textfarbe“**. Ohne Textfarbe wählt das Theme Schwarz oder Weiß, je nachdem, was besser lesbar ist. Vier Badges lassen sich so einfärben.

### Preis auf der Karte

**Theme-Einstellungen → „Produktdaten“ → „Preis auf der Karte“:** „Günstigste Variante“ (Standard) zeigt „ab …“ mit dem niedrigsten Preis unter den lieferbaren Varianten und Reichweite und Preis pro Einheit dieser Variante. „Vorausgewählte Variante“ zeigt Preis, Reichweite und Preis pro Einheit der Variante, die auf der Karte vorausgewählt ist und die „In den Warenkorb“ hinzufügt – bei Tee etwa den 100-g-Beutel statt der 25-g-Probe; „ab“ steht dann nur, wenn diese Variante die günstigste ist. Die vorausgewählte Variante ist die erste verfügbare in der Reihenfolge des Produkts. Die Stilvarianten Refill und Mortar nutzen „Vorausgewählte Variante“, damit Karte und Regal dieselbe Packung zeigen. In Listen mit [„Gezeigte Variante auf der Karte“](#bestimmte-variante-zeigen) gilt der Preis dieser Variante.

### Schnellkauf in schmalen Karten

Passt „In den Warenkorb +“ in schmalen Karten (zwei Spalten am Handy) nicht in eine Zeile, steht dort die Kurzform „Dazu +“. Screenreader hören „Dazu – In den Warenkorb: Produktname“; der sichtbare Text ist damit Teil des Namens. Kurze Beschriftungen (Englisch „Add to cart“) bleiben unverändert.

## Kollektionsseite

Die Vorlage `collection` enthält Brotkrumen, **„Kollektion: Kopfbereich“** (Titel, Beschreibung, Kollektionsbild – **„Bild“** steht in der mitgelieferten Vorlage auf „Kein Bild“, im Block ist „Kollektionsbild (sonst eigenes Bild)“ Standard), **„Unterkollektionen“** und **„Kollektion: Produktliste“**. Am Abschnitt „Kollektion“ selbst stellt **„Breite“** das Raster von „Seitenbreite“ (Standard) auf „Volle Breite“: Auf großen Bildschirmen nutzt es dann die ganze Fensterbreite, der Seitenrand bleibt.

Im Stil „Etikett“ steht der Titel groß in der Überschriften-Schrift (am Desktop werden lange Namen kleiner, damit sie in etwa zwei Zeilen passen; abgeschnitten wird nichts), die Anzahl („58 Produkte“) als kleines Etikett in der Leitfarbe daneben und die Beschreibung etwas größer darunter. Die mitgelieferte Vorlage zeigt die Anzahl und kein Bild; mit Bild steht es rechts neben dem Text. Ohne Bild im Kopf lädt die erste Kartenreihe sofort (**„Bilder der ersten Reihe“** → „Sofort“ in der Produktliste).

### Kopfbereich gestalten

Block **„Kollektion: Kopfbereich“** (Standard wie bisher: Text links, Bild rechts):

| Einstellung | Wirkung |
|---|---|
| „Darstellung“ | **„Groß“** (Standard) oder **„Flach“**: der Name in einer Zeile, das Bild klein daneben, darunter eine schmale Leiste mit Anzahl und Sortierung. So stehen die ersten Produkte schon ohne Scrollen im Bild. „Bildposition“, „Deckkraft der Überlagerung“, „Höhe“ und „Anzahl der Produkte anzeigen“ gibt es nur bei „Groß“. Die Stilvarianten Mortar und Pumice nutzen in ihren Demo-Shops „Flach“. |
| „Anzahl der Produkte anzeigen“ | Kleines Etikett „12 Produkte“ neben dem Titel (bei mittiger oder rechter Ausrichtung darunter; Standard aus, in der mitgelieferten Vorlage an). |
| „Bild“ | „Kein Bild“, „Kollektionsbild (sonst eigenes Bild)“ (Standard) oder „Immer eigenes Bild“; **„Eigenes Bild“** springt bei Kollektionen ohne Bild ein. „Eigenes Bild“, „Bildposition“ und „Deckkraft der Überlagerung“ erscheinen nur mit Bild. |
| „Bildposition“ | Rechts oder links neben dem Text, über dem Text oder **„Als Hintergrund hinter dem Text“**. |
| „Deckkraft der Überlagerung“ | Nur beim Hintergrund: Fläche in der Hintergrundfarbe des Farbschemas zwischen Bild und Text, 65–95 % (Standard 75 %). Ab 65 % bleibt der Text auch auf sehr hellen oder dunklen Bildern lesbar. |
| „Textausrichtung“ | Links, mittig oder rechts. |
| „Höhe“ | „Nach Inhalt“ (Standard) oder Klein / Mittel / Groß – Mindesthöhe von Bild bzw. Kopf je nach Bildschirmhöhe. |
| „Eigenes Farbschema verwenden“ | Kopf als Fläche im gewählten Schema; beim Hintergrund bestimmt es auch Überlagerung und Textfarbe. |
| „Beschreibung am Handy“ | **„Eine Zeile mit ‚Mehr‘“** (Standard): Lange Texte stehen in einer Zeile, ein Tipp auf „Mehr“ zeigt sie ganz. So beginnen die Produkte höher. „Ganzer Text“ zeigt alles, „Nicht zeigen“ blendet die Beschreibung am Handy aus. Suchmaschinen und Screenreader finden immer den ganzen Text. |

### Produktliste

Block **„Kollektion: Produktliste“**:

| Gruppe | Einstellungen |
|---|---|
| „Darstellung“ | „Spalten auf großen Bildschirmen“ (2–5, Standard 4), „Spalten auf kleinen Bildschirmen“ (1–2), „Bild-Seitenverhältnis“ (20 : 21 = 1 : 1,05 als Standard, 1 : 1, 4 : 5, 9 : 16), „Bildanpassung“ („Feld füllen (zuschneiden)“ oder „Ganzes Bild zeigen“ für freigestellte Produkte), „Karten-Detail“, „Preis pro Tag bzw. Portion anzeigen“, „Variantenwahl auf der Karte“, „Gezeigte Variante auf der Karte“ (siehe [Bestimmte Variante zeigen](#bestimmte-variante-zeigen)), „Kacheln oder Liste am Handy“ |
| „Filter & Sortierung“ | „Filter anzeigen“, „Filter am Computer“, „Sortierung anzeigen“, „Standard-Sortierung“ |
| „Seitennavigation“ | „Produkte pro Seite“, „Seitennavigation“ |
| „Ende der Liste“ | „Mit einem Regal abschließen“, „Überschrift“, „Seite für Wünsche“ |

Neben einer Filterleiste werden Karten nie schmaler als etwa 200 px; bei wenig Platz zeigt das Raster dann eine Spalte weniger als eingestellt. Der Abstand zwischen den Karten ist 12 px am Handy und 24 px ab 750 px (Stil-Schalter „Luft“ → „Luftig“: etwas mehr).

Am Handy stehen **„Filter“** und **„Sortieren nach“** in einer Leiste nebeneinander, mit der Zahl der Produkte im Feld „Filter“ („Alle 32“, mit Filtern „14 von 32“). Beide öffnen ein Blatt von unten. Wer weiterscrollt, behält sie: Ist die Leiste aus dem Bild, schweben „Filter“ und „Sortieren“ am unteren Rand mit und gehen am Ende der Liste wieder. Nach einer Wahl steht die neue Liste von oben da. Ab 900 px stehen die Filter als Seitenleiste links, die Zahl links und die Sortierung rechts über der Liste. Filtergruppen klappen mit Plus/Minus auf; jeder Wert ist eine Zeile mit Kästchen, gewählte Werte haben die Auswahlfläche und ein gefülltes Kästchen. Aktive Filter stehen als Chips mit Kreuz über dem Raster.

**Kacheln oder Liste am Handy:** Mit **„Kacheln oder Liste am Handy“** (Standard aus) steht neben der Anzahl ein kleiner Schalter. Als Liste nimmt jedes Produkt eine Zeile ein: kleines Bild, Name, Größe, Reichweite, Preis und Kaufknopf. Das hilft bei vielen Produkten, deren Namen man kennt. Der Shop merkt sich die Wahl für den Besuch, mit Einwilligung in Präferenzen auch für den nächsten. Am Computer bleiben es Kacheln.

**Filter am Computer:** Mit **„Leiste über den Produkten“** (statt „Spalte neben den Produkten“) steht jeder Filter als Knopf in einer Zeile über dem Raster, daneben Anzahl und Sortierung; die Produkte nutzen die ganze Breite. Ein Klick klappt das Feld des Filters auf, ein Klick daneben oder Escape schließt es, und es ist immer nur eins offen. Was nicht in die Zeile passt, steht hinter **„Alle Filter“**: Der Knopf öffnet alle Filter in einem Fenster am Rand. Am Handy ändert sich nichts. Dieselbe Einstellung hat der Block **„Suche: Ergebnisse“**.

**Kein Treffer:** Passt zu mehreren Filtern zusammen kein Produkt, zeigt die Liste je Filter eine Zeile: was ohne ihn im Regal stünde, mit Packungen und Anzahl. Ein Tipp darauf nimmt den Filter heraus. So sieht man sofort, welcher im Weg war. Das gilt auch in der Suche und braucht keine Einstellung. Die Packungen kommen einen Augenblick nach dem Text, weil der Shop je Filter einmal nachsieht.

**Filter** richten Sie in der App **Search & Discovery** ein (Verfügbarkeit, Preis, Produkttyp, Optionen, Metafelder). Farbwerte mit Swatches erscheinen als Farbfelder.

### Standard-Sortierung

Shopify sortiert eine Kollektion so, wie es in der Verwaltung eingestellt ist (Produkte → Kollektion → **Sortieren**). Das ist der schnellste Weg. Soll eine Kollektion anders sortiert öffnen, ohne dass Sie jede Kollektion umstellen, wählen Sie im Block **„Standard-Sortierung“**, z. B. „Meistverkauft“ oder „Datum, neu nach alt“. Weicht die Auswahl ab, leitet das Theme beim Öffnen sofort auf die sortierte Adresse weiter (eine zusätzliche Seitenanfrage). „Wie in der Kollektion festgelegt“ schaltet das aus. Die Vorauswahl wirkt auch, wenn „Sortierung anzeigen“ aus ist.

**Empfehlung: Sortierung in der Verwaltung an der Kollektion setzen**, nicht im Block. Die Weiterleitung ist eine Notlösung: Sie kostet Ladezeit, und Shopify sperrt sortierte Adressen (`/collections/…?sort_by=…`) in der robots.txt für Suchmaschinen – die Kollektion kann dann aus den Suchergebnissen fallen. Im Theme-Editor leitet das Theme nicht weiter; die Vorschau zeigt die Sortierung der Kollektion.

### Seitenzahlen, „Mehr laden“ oder Endlos-Scrollen

**„Seitennavigation“**:

| Wert | Verhalten |
|---|---|
| „Seitenzahlen“ | klassische Seiten 1, 2, 3 … |
| „Button „Mehr laden““ | hängt die nächste Seite an die Liste an. |
| „Automatisch beim Scrollen“ | lädt die nächste Seite, kurz bevor das Ende der Liste erreicht ist. Nach fünf Seiten erscheint wieder der Button „Mehr laden“, damit die Fußzeile erreichbar bleibt. |

Über dem Button „Mehr laden“ stehen die Zahl („24 von 58“) und ein schmaler Füllbalken. Bei „Mehr laden“ und „Automatisch“ bleibt die Adresse teilbar (sie zeigt die zuletzt geladene Seite), Screenreader hören „36 von 60 Produkten angezeigt“. Ohne JavaScript erscheint ein Link zur nächsten Seite. Dieselbe Auswahl gibt es im Block **„Suche: Ergebnisse“**.

### Ende der Liste

Mit **„Mit einem Regal abschließen“** (Standard aus) endet eine Kollektion nicht einfach. Ist das letzte Produkt geladen, folgt ein Regal: Darauf steht, was der Besucher in dieser Liste geöffnet hat, bis zu vier Packungen, am Handy zwei. Daneben bleibt eine Lücke für Ideen. Ihr Link führt zur **„Seite für Wünsche“**, zum Beispiel zu Ihrem Kontaktformular. Ohne gewählte Seite entfällt die Lücke. Darunter führt ein Link zurück nach oben.

- **„Überschrift“:** Bleibt das Feld leer, steht dort „Das war alles in …“ mit dem Namen der Kollektion.
- Das Regal erscheint in Kollektionen mit mehr als acht Produkten.
- Was jemand geöffnet hat, weiß nur sein Browser, und nur mit Einwilligung in Präferenzen. Es ist dieselbe Liste wie bei „Zuletzt angesehen“. Ohne sie bleibt die Lücke allein stehen.

## Brecher-Kachel

Eine Kachel mitten im Produktraster – für eine Aktion, einen Ratgeber oder ein Probierset. Sie steht im Block **„Kollektion: Produktliste“** und im Block **„Produkte aus Kollektion“**.

1. Block aufklappen → **„Block hinzufügen“** → **„Brecher-Kachel“**.
2. **„Platzierung“**: **„Nach Produkt Nr.“** (0 = vor dem ersten Produkt) und **„Breite“** („1 Spalte“ oder „2 Spalten“).
3. **„Inhalt“**: **„Bild“** (mit **„Bildanpassung“**, sobald ein Bild gewählt ist), **„Überschrift“**, **„Text“**, **„Link“** und – sobald ein Link eingetragen ist – **„Beschriftung des Buttons“**.
4. **„Darstellung“** → **„Farbschema“** (Standard Schema 5 „Etikett“: die Leitfarbe; ruhiger ist Schema 4 „Tinte“).

Gut zu wissen:

- Im Stil „Etikett“ hat die Kachel den Rand der Produktkarten, die Überschrift steht groß in der Überschriften-Schrift, der Knopf bildet den Fuß der Kachel (auf Höhe der Kartenfüße). Ein Bild ist möglich, aber nicht vorgesehen.
- Mehrere Kacheln sind möglich, jede mit eigener Position – **höchstens eine je zwölf Produkte**: Steht eine Kachel weniger als zwölf Produkte nach der vorigen (gleiche Position zählt mit), ist sie im Shop ausgeblendet. Im Theme-Editor bleibt sie sichtbar und auswählbar und trägt einen Hinweis.
- In der Kollektion stehen die Kacheln nur auf der ersten Seite. „Mehr laden“ und Endlos-Scrollen hängen weitere Produkte ohne Kacheln an; nach Filtern oder Sortieren steht die Kachel wieder an ihrer Stelle.
- Ist die Position größer als die Zahl der Produkte, steht die Kachel am Ende.
- **„Sichtbar ab“** und **„Sichtbar bis“** zeigen die Kachel nur in dieser Zeit. Für danach legen Sie eine zweite an derselben Stelle an, siehe [Aktionen mit Ende](03-sections-and-blocks.md#aktionen-mit-ende).
- Mit Link ist die ganze Kachel klickbar. Ohne Überschrift, Text und Bild bleibt sie im Shop unsichtbar; im Editor erscheint ein Hinweis.
- Der Knopf steht wie der Fuß der Produktkarten unter der Fläche, auf einer Linie mit den Füßen der Karten in derselben Reihe.
- Kurze Knopftexte wählen: In einer Spalte am Handy (390 px) passen rund 18 Zeichen in eine Zeile, z. B. „Mehr zum Abo“. Längere Texte brechen um.
- Fällt eine Kachel mit 2 Spalten in die letzte Spalte einer Reihe, rückt die nächste Produktkarte in die Lücke. Gehen die Reihen am Handy mit zwei Spalten nicht auf, reicht eine Kachel mit 1 Spalte dort über beide. Am Handy hat eine Kachel, die allein in ihrer Reihe steht, mindestens die halbe Rasterbreite als Höhe.

## Unterkollektionen

Block **„Unterkollektionen“** zeigt über der Produktliste eine Leiste mit Kollektionen als Chips. Die Quelle in dieser Reihenfolge:

1. **Kollektions-Metafeld** der aktuellen Kollektion (empfohlen, je Kollektion eigene Unterkollektionen),
2. sonst **„Kollektionen (Ersatz)“** – dieselbe Auswahl auf allen Kollektionsseiten ohne Metafeld,
3. sonst ein **„Menü“** (nur sichtbar, solange keine Rückfall-Kollektionen gewählt sind).

**Metafeld einrichten:**

1. Admin → **Einstellungen → Metafelder und Metaobjekte → Kollektionen → Definition hinzufügen**.
2. Name z. B. „Unterkollektionen“, Namespace und Schlüssel `custom.subcollections`.
3. Typ **Kollektion**, **Liste mit Werten**, speichern.
4. Oberkollektion öffnen (Produkte → Kollektionen) → unten unter **Metafelder** die Unterkollektionen wählen. Die Reihenfolge dort ist die Reihenfolge der Chips.

Die Chips stehen in einer Zeile, die sich bei vielen Einträgen waagerecht wischen lässt (auch am Desktop); die aktuelle Kollektion ist eine Tintenfläche mit heller Schrift. Der erste Chip „Alle“ führt zur aktuellen Kollektion. Haben Sie einen anderen Schlüssel, tragen Sie ihn im Block unter **„Datenquelle“ → „Metafeld: Unterkollektionen“** ein.

**Darstellung:** Statt der Chips können die Kollektionen auch anders stehen:

| Wert | Wirkung |
|---|---|
| „Chips“ (Standard) | Leiste mit Chips, wie oben beschrieben. |
| „In der Überschrift“ | Die Kollektionen stehen als Überschrift der Seite: die aktuelle groß, die anderen als Liste. Am Computer steht die Liste rechts neben dem Titel, am Tablet darunter; am Handy als eine Reihe von Chips zum Wischen. Der Titel im Kollektionskopf ist dann nur noch für Screenreader da. |
| „Reiter“ | Karteireiter: Die aktuelle Kollektion geht ohne Kante in die Fläche mit Titel und Beschreibung über, die anderen stehen daneben. Steht die aktuelle Kollektion nicht in der Liste, führt sie die Reihe an; statt „Alle“ trägt der erste Reiter den Namen der übergeordneten Kollektion. Passt zum großen und zum flachen Kopf. |

Für „In der Überschrift“ und „Reiter“ stellen Sie den Block **direkt über „Kollektion: Kopfbereich“**.

| Metafeld | Ressource | Typ | Wofür |
|---|---|---|---|
| `custom.subcollections` | Kollektion | Kollektion (Liste) | Chips der Unterkollektionen-Leiste |

## Kollektionsliste

Block **„Kollektionsliste“**: Kollektionen als Kacheln; leer gelassen alle Kollektionen mit Produkten. Auf der Seite „Alle Kollektionen“ ist die Liste seitenweise (**„Anzahl Kollektionen“** je Seite). **„Darstellung am Handy“**: „Raster“ (Standard) oder „Wischreihe“, eine Zeile Kacheln zum seitlichen Wischen (siehe [Produktkarten](#produktkarten); auf Seiten mit Seitennavigation immer das Raster). **„Spalten auf kleinen Bildschirmen“** gilt im Raster: 2 (Standard) oder 1 für große Kacheln untereinander am Handy. **„Bild-Seitenverhältnis“** (1 : 1, 20 : 21, 4 : 5, 4 : 3, 3 : 2) und **„Bildanpassung“** („Ganzes Bild zeigen“, Standard – nichts wird abgeschnitten – oder „Feld füllen“). Der Name steht unten links in der freien Ecke des Fotos, lange Namen zweizeilig und kleiner, sehr lange unter dem Foto. Mit dem Stil-Schalter „Badges am Foto“ → „Bündig in der Ecke“ stehen alle Namen unter dem Foto. Die Zahl der Produkte lesen nur Screenreader vor. Die Kacheln haben wie die Produktkarten einen 1-px-Rand (Stil-Schalter „Karten“ → „Kachel“: ohne Rand).

**„Darstellung“ → „Regal“:** Statt Kacheln steht je Kollektion ein Regalbrett: links der Name, daneben bis zu acht Packungen, rechts die Zahl der Produkte. Die ganze Reihe führt zur Kollektion. **„Regale nebeneinander“**: 1 oder 2 (am Handy immer untereinander), **„Größe der Packungen“**: klein, mittel oder groß. Gezeigt werden die ersten Produkte in der Reihenfolge der Kollektion, so viele, wie in die Breite passen. Am schönsten wirkt das mit freigestellten Packungen (PNG oder WebP mit Transparenz); Fotos mit Hintergrund erscheinen als kleine Kacheln. Bei „Regal“ entfallen Spalten, Wischreihe, Seitenverhältnis und Bildanpassung.

## Suchseite

Die Vorlage „Suche“ enthält **„Suche: Kopfbereich“** und **„Suche: Ergebnisse“** mit Filtern, Spalten, „Karten-Detail“ und derselben **„Seitennavigation“** wie die Kollektion (Seitenzahlen, „Mehr laden“, „Automatisch beim Scrollen“). Bildformat und Kennzahlen der Karten kommen aus den Theme-Einstellungen (siehe [Produktkarten](#produktkarten)). Am Abschnitt „Suche“ stellt **„Breite“** das Raster auf „Volle Breite“, wie bei der Kollektion. Die Schnellsuche in der Kopfzeile beschreibt [Kopfzeile und Navigation](04-header.md#suche).

**Das Suchwort ist die Überschrift:** Nach einer Suche mit Treffern steht das Suchwort groß auf einer Linie und ist zugleich das Suchfeld – anklicken, ändern, Enter. Daneben stehen die Zahl der Ergebnisse, ein Kreuz zum Leeren und die Lupe; darunter die Reiter „Alle“, „Produkte“, „Seiten“, „Beiträge“ und am Computer in derselben Zeile die Sortierung. Ohne Treffer und auf der 404-Seite bleibt das gewohnte Feld.

**Passender Beitrag:** Zeigt die Suche nur Produkte, erscheint hinter der ersten Reihe der beste Blogbeitrag zum Suchwort als breite Karte. Sie brauchen dafür nichts einzustellen; der Beitrag braucht ein **Bild** (Blogbeiträge → Beitrag → „Bild“). Ohne passenden Beitrag oder bei weniger als einer Reihe Produkte bleibt die Liste, wie sie ist.

**Kein Treffer:** Gibt es das Gesuchte nicht, entfallen Reiter, Filter und Anzahl. Stattdessen steht ein Regal da: Das Suchwort ist die gestrichelte Lücke („nicht im Regal“), daneben stehen Ihre Vorschläge, darunter die Rubriken und der Knopf zu allen Produkten. Unter **„Keine Treffer“** stellen Sie ein:

| Einstellung | Wirkung |
| --- | --- |
| „Vorschläge, wenn leer“ | Die Kollektion für das Regal, am Computer fünf Produkte, am Handy zwei. Leer: statt des Regals ein Hinweis zur Schreibweise. |
| „Vorschläge ohne Treffer (Menü)“ | Die Rubriken darunter, höchstens acht. Leer: die Kollektionen aus Ihrem Hauptmenü, sonst die Ihres Shops. |
| „Seite für Wünsche“ | Wählen Sie Ihre Kontaktseite. Die Suche fragt dann zum Beispiel „Soll „Guarana“ ins Regal?“, und der Link nimmt das Wort mit: Im Kontaktformular steht es schon in der Nachricht. So erfahren Sie, was Ihren Kunden fehlt. Leer: keine Frage. |

Durchsucht Ihr Shop von sich aus nur Produkte und gibt es zum Wort eine Seite oder einen Blogbeitrag, wechselt die Suche zum Reiter „Alle“. Lassen nur die gewählten Filter nichts übrig, bleiben Reiter und Filter stehen.

## Produktvergleich

Kundinnen und Kunden stellen zwei bis vier Produkte nebeneinander: Preis, Grundpreis, Preis pro Tag oder Portion, Reichweite, Werte aus der Datentafel, beliebige Metafelder, Profil, Bewertung, Verfügbarkeit, Abo und „In den Warenkorb“.

1. **Häkchen „Vergleichen“ einschalten:** Theme-Einstellungen → **„Produktdaten“** → **„Häkchen ‚Vergleichen‘ auf Produktkarten“** (in den Stilvarianten Mortar und Pumice an, in Refill und ohne Stilvariante aus; die Refill-Vorlage hat das Häkchen auf der Produktseite). Auf der Produktseite fügen Sie den Block **Häkchen „Vergleichen“** hinzu, z. B. unter den Kauf-Buttons. In einzelnen Blöcken mit Produktkarten blenden Sie das Häkchen mit **„Karten-Detail“** → „Kompakt“ aus (siehe [Produktkarten](#produktkarten)).
2. **Vergleichsansicht gestalten:** Theme-Editor → Vorlagen → Suche → **compare**. Der Block **„Produktvergleich“** enthält die Zeilen als Blöcke (**„Vergleichszeile“**): Inhalt wählen, Bezeichnung optional. „Preis pro Tag oder Portion“ nutzt die Portionen-Metafelder aus Theme-Einstellungen → „Produktdaten“ (nur bei Produkten mit einem Preis).
3. **Seite „Vergleich“ (optional):** Legen Sie eine Seite mit der Vorlage **compare** an. Oben stehen vier Plätze für die eigene Auswahl: Das Plus in einem leeren Platz führt zu allen Produkten; dort zeigt jede Karte das Häkchen „Vergleichen“, auch wenn es sonst auf den Karten aus ist; ein gewähltes Produkt steht mit Name, Bild und Kreuz im Platz. Ab zwei Produkten kommt der Knopf „Vergleichen“ dazu. Darunter stehen Ihre **„Vorgeschlagenen Vergleiche“** als Kacheln mit den Produktbildern: eine Zeile je Vergleich im Format „Titel | handle-a, handle-b, handle-c“ (2–4 Produkt-Handles). Shopify liefert Bilder für bis zu 20 verschiedene Produkte je Seite; darüber hinaus bleibt die Kachel ohne Bilder. Ohne JavaScript stehen nur die Kacheln da. Die Seite eignet sich fürs Menü.

**Gut zu wissen:**

- Die Auswahl gilt für die Sitzung im Browser, höchstens vier Produkte. Eine Leiste am unteren Rand zeigt sie und führt zur Vergleichsansicht. Im Stil „Etikett“ ist die Leiste eine Tintenfläche mit den Produkten als kleinen Kacheln und „Vergleichen“ in der Leitfarbe; das Häkchen auf der Karte steht unter dem Namen.
- **Am Handy** passen bis zu drei Produkte ohne Wischen nebeneinander: Die Bezeichnung steht über den Werten, der beste Wert ist farbig hinterlegt. Bei vier Produkten sind zwei ganz zu sehen, die übrigen folgen beim Wischen. Die Verfügbarkeit erscheint dort nur, wenn nicht alles auf Lager ist.
- Das Kreuz in der Ecke des Bildes nimmt ein Produkt aus dem Vergleich.
- Das Häkchen braucht JavaScript; ohne JavaScript ist es ausgeblendet. Die Vergleichsansicht selbst lädt auch ohne JavaScript.
- **Bester Wert:** In den Zeilen „Preis pro Tag oder Portion“ und „Grundpreis“ trägt der niedrigste Wert ein kleines Etikett **„Günstigster“**, in der Zeile **„Reichweite (Tage je Packung)“** der höchste **„Reicht am längsten“** – nur, wenn sich die Werte unterscheiden, beim Grundpreis nur bei derselben Bezugsmenge (z. B. je 100 g). Die Reichweite rechnet wie die Produktkarte: Portionen je Packung geteilt durch Portionen pro Tag.
- Zeilen ohne Wert bei allen gezeigten Produkten blendet der Shop aus. **„Unterschiede standardmäßig hervorheben“** hinterlegt Zeilen mit unterschiedlichen Werten (Fläche Karton, fett); am Handy treten stattdessen die Zeilen mit gleichen Werten zurück. Mit **„Schalter ‚Unterschiede hervorheben‘ anzeigen“** können Kunden das selbst umschalten; ohne Schalter gilt Ihre Einstellung dauerhaft.
- Die Vergleichsansicht hat eine eigene Adresse wie `/search?view=compare&type=product&q=handle:a OR handle:b`. Sie können sie selbst verlinken, z. B. aus einem Blogartikel. Suchmaschinen indexieren sie nicht.
- Es erscheinen nur veröffentlichte Produkte; unbekannte Handles fallen weg.
- **„Spaltenabstand“** und **„Zeilenabstand“** (Bereich „Gestaltung“) stellen den Abstand zwischen den Zellen ein; „Standard“ wird am Handy etwas enger. Dieselben Einstellungen hat der Block **„Vergleichstabelle“**.

## Merkliste

Refill enthält keine eigene Merkliste: Shopify ordnet Wunschlisten in den Regeln für den Theme Store den Apps zu. Für eine Merkliste installieren Sie eine Wunschlisten-App und fügen deren App-Blöcke im Theme-Editor über **„Block hinzufügen“ → „Apps“** ein (z. B. auf der Produktseite).
