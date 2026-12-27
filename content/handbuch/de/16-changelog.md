# Änderungsprotokoll

Versionen nach Semantic Versioning. Ab Version 1.0.0 werden Einstellungen und Block-Typen nicht mehr umbenannt, entfernt oder in ihrer Bedeutung geändert, nur ergänzt – Ihre Anpassungen bleiben bei Updates erhalten. Bis dahin steht jede Änderung, die das Aussehen eines bestehenden Shops verändern kann, hier unter **„Bitte prüfen“** bzw. **„Geändert“**, mit dem Schritt, der das bisherige Aussehen zurückholt.

## 1.0.0 – Dezember 2026

Erste Version für den Theme Store. Ab jetzt werden Einstellungen und Block-Typen nur noch ergänzt, nicht mehr umbenannt, entfernt oder in ihrer Bedeutung geändert.

### 27. Dezember 2026 – Besondere Momente

**Bitte prüfen**
- **Ausverkaufte Größe:** Statt des gesperrten Knopfs steht dort, was es stattdessen gibt, mit Preis, Reichweite und eigenem Knopf. Vorgeschlagen wird nur, was auf Lager ist: dieselbe Menge in kleineren Packungen, eine andere Sorte oder ein Produkt mit demselben Hauptinhaltsstoff. Kaufart, Menge, Lieferdatum und Versandkosten-Fortschritt entfallen dort. Ausschalten: Block „Kauf-Buttons“ → **„Ersatz anbieten, wenn ausverkauft“**. Siehe [Produktseite](06-product-page.md#ausverkaufte-varianten-ersatz-und-benachrichtigung).
- **Nach dem Absenden eines Formulars** steht eine Quittung statt des leeren Formulars: was wann gesendet wurde und wann die Antwort kommt. Tragen Sie dafür am Block „Kontaktformular“ **„Überschrift nach dem Absenden“** und **„Wann die Antwort kommt“** ein. Beim Drucken kommt nur die Quittung aufs Blatt. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#formulare).
- **Suche ohne Treffer:** Reiter, Filter und „0 Treffer“ entfallen. Das Suchwort steht als Lücke in einem Regal, daneben Ihre Vorschläge. Siehe [Suchseite](05-collections.md#suchseite).
- **Leerer Warenkorb:** In der Seitenleiste und auf der Warenkorbseite steht ein Regal mit einer Lücke („Reicht 0 Tage“), daneben die zuletzt angesehenen Produkte und Ihre Vorschläge, jedes mit einem Plus zum Hineinlegen und dem Preis der ganzen Packung samt Grundpreis. Siehe [Leerer Warenkorb](07-cart-and-checkout.md#leerer-warenkorb-und-suche-ohne-treffer).

**Neu**
- **Kein Treffer im Filter:** Passt zu mehreren Filtern zusammen nichts, zeigt die Liste je Filter, was ohne ihn im Regal stünde. Ein Tipp nimmt ihn heraus. Siehe [Produktliste](05-collections.md#produktliste).
- **Ende der Liste:** Nach dem letzten Produkt einer Kollektion steht auf Wunsch ein Regal mit dem, was jemand dort geöffnet hat, und Platz für Wünsche. Einzuschalten mit **„Mit einem Regal abschließen“** im Block „Kollektion: Produktliste“. Siehe [Ende der Liste](05-collections.md#ende-der-liste).
- **Seite für Wünsche:** Unter dem Ende der Liste und unter einer Suche ohne Treffer führt ein Link zu Ihrem Kontaktformular, das Suchwort steht dort schon im Text.
- **Seite nicht gefunden:** Der Block „Regal“ kann auf der 404-Seite mitraten: Er zeigt Produkte, deren Name Wörter aus der Adresse enthält. Einzuschalten mit **„Nach der Adresse suchen“**. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#produkte-kollektionen).
- **„Benachrichtigen“ antwortet deutlich:** Nach dem Absenden steht die Packung blass in ihrer Lücke, daneben, was jetzt passiert, darunter, was bis dahin auf Lager ist. Die Anfrage kommt wie bisher per E-Mail zu Ihnen.
- **Geschenkgutschein:** Die Seite zeigt die persönliche Nachricht, den Rest mit einem Balken und auf Wunsch, wofür der Betrag reicht, z. B. 350 Tassen. Die Kollektion wählen Sie unter Theme-Einstellungen → **„Geschenkgutschein“**. Siehe [Geschenkgutschein](07-cart-and-checkout.md#geschenkgutschein).
- **Geteilte Links:** Schickt jemand ein Produkt weiter, zeigt die Vorschau die ganze Packung auf der Farbe Ihres Shops, darunter Reichweite und Preis pro Tag oder Tasse. Schon verschickte Links behalten oft ihr altes Bild. Siehe [Geteilte Links](14-performance-and-seo.md#geteilte-links).
- **Aktionen mit Ende:** Abschnitte, Ankündigungen, „Bild mit Text“ und Brecher-Kacheln haben **„Sichtbar ab“** und **„Sichtbar bis“**. Legen Sie die Fassung für danach gleich mit an; die Seite wechselt dann von selbst. Siehe [Aktionen mit Ende](03-sections-and-blocks.md#aktionen-mit-ende).
- **Countdown mit „Beginn“:** Nach dem Ende bleibt der Balken leer stehen, mit Beginn und Ende darunter.
- **Termine:** Steht keiner an, bleibt der letzte als Rückblick stehen, daneben trägt man sich für den nächsten ein. Überschrift, Text, Link und Kunden-Tags stellen Sie am Block ein. Siehe [Termine](09-product-data.md#termine).
- **Kauf ohne Verbindung:** Reißt das Internet ab, wartet die Packung am Knopf und liegt im Warenkorb, sobald die Verbindung wieder steht, genau einmal. Einzustellen gibt es nichts.
- **Newsletter-Anmeldung:** Der Button hat eine eigene Beschriftung.
- **Regal mit Namen:** Sind Größen verschieden teuer, steht hinter dem Preis, für welche er gilt, z. B. „8,90 € / 40 g“.

### 27. Dezember 2026 – Handy, volle Reihen, Logo in der Mitte

**Bitte prüfen**
- **Kollektion am Handy:** Lange Beschreibungen stehen in einer Zeile mit „Mehr“, die Zahl der Produkte steht im Feld „Filter“, und mit „In der Überschrift“ sind die anderen Kollektionen eine Reihe zum Wischen. Ihre Produkte beginnen dadurch höher. Den ganzen Text zeigt weiter **„Beschreibung am Handy“** → „Ganzer Text“. Siehe [Kopfbereich gestalten](05-collections.md#kopfbereich-gestalten).
- **Fixierte Kaufleiste am Handy:** Preis und Kaufknopf stehen von Anfang an am unteren Rand, nicht erst nach dem ersten Scrollen. Kommt der Kaufknopf der Seite ins Bild, macht die Leiste Platz.
- **Fußzeile am Handy:** Jedes Menü mit Überschrift zeigt nur seine Überschrift und klappt beim Antippen auf; mehrere können offen bleiben. Das Symbol (Plus oder Pfeil) folgt „Aufklapper-Symbol“.
- **„Menü links, Logo mittig“:** Das Logo steht erst in der Mitte, wenn das Menü links daneben in eine Zeile passt. Auf schmaleren Fenstern steht es links. Vorher brachen längere Menüs dort in zwei Zeilen um, und die Kopfzeile wurde höher. Siehe [Kopfzeile und Navigation](04-header.md#darstellung-am-desktop).
- **Kollektionen mit Aktionskachel:** Am Ende steht keine Reihe mit einem einzelnen Produkt mehr. Es erscheint mit „Mehr laden“, die Anzeige zählt mit.
- **Aufklapper sind wieder schlicht:** Jede Zeile zeigt nur Titel und Symbol. Ergebnisse, Bezeichnung und Hersteller stehen im Inhalt; die „Kurzantwort“ an FAQ und aufklappbaren Einträgen entfällt.
- **Mengenfeld:** Wie lange die Menge reicht, steht nur noch mit **„Reichweite im Mengenfeld“** darin (Theme-Einstellungen → „Produktdaten“). Im Stil Pumice ist es aus.
- **Knopf direkt in einem Abschnitt:** Er ist so breit wie sein Text. Vorher war er so breit wie die Seite; das erreichen Sie weiter mit **„Breite“**.
- **Kopfzeile auf kleinen iPads und in schmalen Fenstern:** Passt Ihr Menü nicht neben Logo und Aktionen in eine Zeile, steht dort bis höchstens 1.200 px Fensterbreite der Menü-Knopf. Vorher brach das Menü in zwei Zeilen um. Siehe [Kopfzeile](04-header.md#darstellung-am-desktop).
- **Unterkollektionen „In der Überschrift“:** Am Computer stehen die anderen Kollektionen rechts neben dem Titel statt darunter. Ihre Produkte beginnen dadurch höher.
- **Seitentitel** von Blog, „Alle Kollektionen“, Produktvergleich und Rechtstexten sind so groß wie auf Ihren anderen Seiten und stehen links.

**Neu**
- **Filter und Sortierung kommen am Handy mit:** Ist die Leiste aus dem Bild, schweben „Filter“ und „Sortieren“ am unteren Rand, bis das Ende der Liste erreicht ist. Nach einer Wahl steht die neue Liste von oben da.
- **Leiste unten am Handy:** Menü, Suche, Konto und Warenkorb stehen am unteren Bildschirmrand, in Reichweite des Daumens, und bleiben beim Scrollen da. Oben steht nur noch das Logo. Einzuschalten unter Theme-Einstellungen → „Layout“. Siehe [Leiste unten am Handy](04-header.md#leiste-unten-am-handy).
- **Mobiles Menü „Regal“:** Mit **„Ersten Reiter gleich öffnen“** im Block „Menü“ stehen die Kategorien schon da, wenn das Menü aufgeht.
- **Kacheln oder Liste am Handy:** ein kleiner Schalter über den Produkten, einzuschalten mit **„Kacheln oder Liste am Handy“** im Block „Kollektion: Produktliste“.
- **Kürzere Karten am Handy** und **Zweites Bild am Handy durch Wischen:** zwei neue Einstellungen unter Theme-Einstellungen → „Produktdaten“ → „Produktkarten“. Siehe [Kürzere Karten am Handy](05-collections.md#kürzere-karten-am-handy).
- **Produktbilder am Handy:** Der Block „Produktbilder“ hat die neue Einstellung **„Darstellung am Handy“**. „Nächstes Bild schaut hervor“ zeigt am rechten Rand schon den Anfang des nächsten Bilds; „Bis an den Rand“ füllt die ganze Breite direkt unter der Kopfzeile, der Pfeil zurück sitzt dann in der Ecke des Bilds.
- **Kollektionsliste am Handy:** **„Darstellung am Handy“** → „Wischreihe“ stellt die Kacheln in eine Zeile zum seitlichen Wischen. Wischreihen, die direkt in einem Abschnitt liegen, laufen bis an beide Bildschirmränder.
- **Warenkorb am Handy:** Ein Artikel lässt sich zur Seite wegwischen, darunter erscheint „Entfernen“. „Rückgängig“ gibt es am Handy jetzt auch auf der Warenkorbseite.
- **Vorlagen aller drei Stile:** Startseiten, Produktseiten, „Über uns“ und Abo-Seiten sind kürzer und führen früher zu Produkten. Die Unterschiede der Stile bei Kopfzeile, Karten, Warenkorb und Fuß stehen unter [Stile](02-presets.md#überblick). In bestehenden Shops ändert sich nichts.
- **Datentabelle:** neue Einstellung **„Ebene der Überschrift“**.

**Behoben**
- **Seite hinter dem Ende einer Kollektion:** Ein alter Link zeigt den Weg zur ersten Seite. Vorher stand dort „Keine Produkte passen zu diesen Filtern“.
- **Gutscheinseite und Passwortseite:** Mit großer Eckenrundung ragt der QR-Code nicht mehr aus einem Kreis, und die farbige Fläche der Passwortseite füllt das ganze Fenster.
- **„Vergleichen“ auf der Karte** schiebt auf sehr schmalen Handys den Inhalt nicht mehr über den Rahmen der Karte.
- **Zahl am Warenkorb:** Als Blase oder Punkt ist sie auf dem gefüllten Knopf zu sehen, in der Leitfarbe Ihres Shops. Vorher hatte sie die Farbe des Knopfs.
- **Profil-Skalen auf Produktkarten:** Lange Namen wie „Intensität“ brechen am Handy nicht mehr mitten im Wort, und die Zahl stößt nicht mehr an die Karte daneben.
- **Soziale Netzwerke** mit Symbol und Namen stehen nebeneinander.
- **Füllbalken am Handy:** „30 Tage bis zur nächsten Packung“ ist in keiner Sprache mehr angeschnitten.
- **Etikett-Tafel:** Lange Wörter wie „Magnesiumbisglycinat“ zerteilen am Handy die Bezeichnung nicht mehr.
- **Regal über die ganze Breite:** Preise brechen auch mit sieben oder acht Packungen nicht um. Am Handy stehen drei Packungen nebeneinander.
- **Karussell, Steuerung auf den Folien:** Haben die Bilder eine Unterschrift, steht die Steuerung oben und verdeckt sie nicht mehr.
- **Popup, Schnellansicht und Info-Fenster:** Nur noch der Inhalt scrollt. Kreuz, Rand und Griff stehen fest, auch wenn das iPhone am Ende nachfedert.
- **Große Überschriften** werden in schmalen Spalten etwas kleiner, statt mitten im Wort umzubrechen.
- **Produktlisten mit vier oder acht Karten** stehen am Tablet zu viert nebeneinander. Vorher blieb eine Karte allein in der letzten Reihe.
- **Leerer Warenkorb und Regal mit Studiofotos:** Der Hintergrund des Fotos verdeckt das Preisschild nicht mehr.
- **Kaufknopf am Handy:** Ist die Reichweite im Mengenfeld an und das Abo gewählt, steht der Knopf unter der Menge über die ganze Breite.
- **Warenkorb am Handy:** „Gerade hinzugefügt“ liegt beim Scrollen nicht mehr über der Leiste „Rückgängig“.
- **„Häufig zusammen gekauft“ als Regal:** Die gewählte Größe steht vollständig da, bei Bedarf in zwei Zeilen.
- **Set zusammenstellen, Zeilen:** Kleine Packungen sind größer zu sehen, in der Liste und in den Plätzen darunter.
- **Zähler-Leiste mit Zellen:** Die Werte stehen auf einer Höhe, auch wenn eine Beschriftung zwei Zeilen braucht.
- **Abholung im Geschäft:** Die Zeit steht kurz da („in 1 Stunde“), jetzt auch auf Deutsch, Französisch, Spanisch, Italienisch, Niederländisch und Polnisch.
- **Terminkalender:** Lange Namen sind ganz zu lesen.
- **Gutschein an jemand anderen und Passwortseite:** Bezeichnungen stehen wieder über den Feldern, und alle Felder sind gleich breit.
- **Kategorie-Leiste:** Die aktuelle Kollektion ist am Handy beim Laden ganz zu sehen, auch wenn sie weit hinten steht.
- **Produktkarten einer Reihe** lesen sich wie eine Tabelle: Größe, Preis pro Einheit, Abo und Preis stehen je auf einer Höhe. Der Grundpreis steht am Handy und auf dem iPad immer unter dem Preis.
- **Varianten auf der Karte:** Am Computer öffnet sich die Auswahl als Streifen unten am Bild. Das Produkt bleibt zu sehen, während Ihre Kundschaft wählt.
- **Brecher-Kachel am Handy:** Neben ihr oder neben dem letzten Produkt bleibt kein Platz mehr leer. Gehen die Reihen nicht auf, reicht sie über beide Spalten.
- **Leerer Warenkorb:** Die Packungen beginnen links unter der Überschrift.

### 26. Dezember 2026 – Neunzig Verbesserungen an Blöcken und Abschnitten

**Bitte prüfen**
- **Abstand zwischen Abschnitten:** Haben zwei Abschnitte denselben Hintergrund, zählt zwischen ihnen nur noch der größere Abstand, Seiten werden etwas kürzer. Zurück: Theme-Einstellungen → „Layout“ →
  **„Einfacher Abstand zwischen Abschnitten mit gleichem Hintergrund“** ausschalten.
- **Neue Darstellungen** gelten nur für neu eingefügte Blöcke und die Vorlagen des Themes. Ihre vorhandenen Blöcke bleiben, wie sie sind, bis Sie die „Darstellung“ umstellen.
- **Produktbilder:** Fotos im Querformat füllen jetzt ihre Kachel, statt zwischen zwei leeren Streifen zu stehen. Packungen bleiben ganz. Welcher Teil zu sehen ist, bestimmt der Fokuspunkt in Shopify (Inhalte → Dateien). Siehe [Produktbilder](06-product-page.md#produktbilder).
- **Zitate** stehen größer in der Überschriften-Schrift, in Shops mit kursiver Hervorhebung kursiv. Zu groß oder zu fett? Im Block „Zitat“ bzw. „Karussell“ gelten **„Schriftgröße“** und **„Schriftdicke“** wie bisher.
- **Block „Video“:** Auch Videos aus Shopify zeigen zuerst ihr Vorschaubild mit einem großen Startknopf. Der **„Text neben dem Startknopf“** (vorher „Beschriftung des Buttons“) steht jetzt sichtbar daneben.

**Produktseite und Abo**
- **Abo oder Einmalkauf als Reiter:** Der Block „Kaufoptionen“ und „Hervorgehobenes Produkt“ haben die neue Darstellung „Reiter“. Beide Kaufarten stehen mit Preis und Grundpreis nebeneinander, darunter wählt Ihre Kundschaft den Lieferabstand. In den Vorlagen ist sie an; in bestehenden Shops bleiben die Zeilen, bis Sie umstellen.
- **Kennzahlen:** Die Zahl steht groß, die Einheit klein daneben, die Bezeichnung darunter.
- **Variantenauswahl:** In der Darstellung „Zeilen“ steht je Packungsgröße, wie lange sie reicht und was ein Tag kostet. Bildkacheln zeigen auf Wunsch Preis, Grundpreis und Zahl der Portionen („Preise zeigen“).
- **Menge:** Unter der Zahl steht, wie lange die gewählte Menge reicht.
- **Verwandte Produkte:** neue Darstellung „Farbkarten“ mit großen Farbflächen.
- **Fixierte Kaufleiste:** auf großen Bildschirmen mit Bild, Namen und Grundpreis.
- **Hervorgehobenes Produkt:** neue Darstellung „Karte“, die Packung, Kennzahlen, Größe, Kaufart und Knopf auf einen Bildschirm bringt.
- **Füllbalken mit Reserve:** Der Balken unter den Kaufoptionen, im Warenkorb, in der Etikett-Tafel und im Block „Füllbalken“ zeigt jetzt die ganze Packung: dunkel bis zur nächsten Lieferung, hell, was dann noch übrig ist. Sie müssen nichts einstellen; bei eigenen Werten gibt es das Feld „Text der Reserve“.
- **Rechner, die man liest:** „Bei 2 Tassen pro Tag reicht eine Packung 25 Tage.“ Ihre Kunden ändern die Zahl im Satz. Der Ersparnisrechner zeigt eine große Zahl und darunter zwei Balken. Mit „Packung im Satz“ schreiben Sie „eine Dose“ oder „ein Beutel“.
- **Anwendung, Profil-Skalen, Abo in Schritten und Nachhaltigkeits-Bilanz** sind neu gestaltet: eine Karte statt zwei Tafeln, eine Zeile je Eigenschaft, der Kalender als Hauptsache, die Ersparnis als Lücke im Balken. Ihre Inhalte bleiben, wie sie sind.
- **Countdown:** Wählen Sie „Zeile“ für eine Restzeit in einer Zeile. Tragen Sie bei „Zahlenfelder“ den Beginn Ihrer Aktion ein, zeigt ein Balken, wie viel Zeit noch bleibt.
- **Datenblatt unter dem Kaufknopf:** In den Vorlagen folgen auf den Kaufknopf nur noch Zeilen: Lieferung, Siegel, dann alles zum Aufklappen. Reichweiten- und Ersparnisrechner sowie Profil-Skalen haben dafür die Einstellung „Aufklappbar“.
- **Lieferung als Liste:** Bestand und Lieferdatum stehen in einer Zeile („Bestand anzeigen“ im Block „Lieferdatum“), darunter Versandkosten, Abholung und „Vergleichen“. Abholung an mehreren Standorten klappt auf.
- **Versandkosten-Fortschritt:** Auf Produktseiten zählt die gewählte Packung schon mit, mit Größe, Abo und Menge; was im Warenkorb liegt, steht davor.
- **Info-Popup und Gewährleistung:** neue Darstellung „Zeile“; das Info-Popup mit Kurzantwort und auf Wunsch zum Aufklappen statt mit Fenster.
- **Siegel & Zertifikate** sind kleine Schilder in der Form Ihrer Badges.
- **In bestehenden Shops:** Die Vorlagen bleiben, wie Sie sie eingerichtet haben. Für den neuen Aufbau schalten Sie „Aufklappbar“ ein und ordnen die Blöcke wie im Handbuch unter „Datenblatt unter dem Kaufknopf“.
- **Karussell:** **„Position der Steuerung“** › „In der Ecke“ setzt die Pfeile in eine freie Ecke der letzten sichtbaren Folie und zeigt Zitate auf Karten mit Namensschild.
- **Kundenstimmen:** **„Anordnung“** › „Eine groß“ stellt Ihre erste Stimme groß auf die Leitfarbe, die übrigen stehen als Zeilen daneben.
- **Produktbilder:** Die Pfeile im Slider sind immer zu sehen, nicht erst beim Überfahren. Videos und 3D-Modelle zeigen ihr Bild ganz und starten mit einem Klick irgendwo darauf.
- **Video-Reels:** Am Handy schaut das nächste Video am Rand hervor.

**Kollektionen, Karten und Suche**
- **Produktkarten:** Größe, Preis pro Tag und Abo-Ersparnis stehen als gleiche Zeilen direkt über dem Preis. Produkte mit nur einer Ausführung zeigen ihre Größe jetzt auch.
- **Kollektionsseite:** Der Kopfbereich hat die Darstellung „Flach“: Name in einer Zeile, Bild klein daneben, die ersten Produkte sind ohne Scrollen zu sehen. **Unterkollektionen** lassen sich als Karteireiter zeigen („Darstellung“ → „Reiter“).
- **Filter am Computer:** In „Kollektion: Produktliste“ und „Suche: Ergebnisse“ wählen Sie zwischen der Spalte neben den Produkten und einer Leiste darüber.
- **Suchseite:** Das Suchwort steht groß als Überschrift und ist zugleich das Suchfeld. Zeigt die Suche nur Produkte, erscheint dazwischen der beste Blogbeitrag zum Suchwort (mit Bild).
- **Inhaltsstoff-Seiten:** „Inhaltsstoff: Produkte“ zeigt Produkte auf Wunsch als Zeilen zum Vergleichen, mit Menge, Reichweite, Preis pro Tag und Preis auf einer Linie („Darstellung“ → „Zeilen“). In bestehenden Shops bleibt es bei Karten, bis Sie umstellen.
- **Häufig zusammen gekauft:** Mit „Darstellung“ → „Regal“ stehen die Packungen nebeneinander auf einem Brett, mit Kästchen und Plus dazwischen.
- **Set zusammenstellen:** Unten im Fenster sehen Kunden, wie sich das Set füllt: je Stück ein Platz, „2 von 3“, was noch fehlt, die Summe und der Knopf.
- **Erneut bestellen:** Die Packungen sind so weit gefüllt, wie der Vorrat noch reicht, daneben stehen groß die Tage. Bei Fotos mit Hintergrund bleibt der schmale Balken.
- **Kollektionsliste:** Mit „Darstellung“ → „Regal“ bekommt jede Kollektion ein Regalbrett mit Namen, Packungen und Anzahl.
- **Regal:** neu „Volle Breite nutzen“, „Namen auf den Schildern zeigen“ und bis zu sechs Produkte aus einer Kollektion. Freigestellte Packungen stehen jetzt immer auf dem Brett, auch wenn das Bild durchsichtigen Rand hat.
- **Zähler-Leiste:** Mit „Darstellung“ → „Regal“ stehen die Zahlen sehr groß auf einer Linie über die ganze Seite.
- **Zuletzt angesehen:** Mit „Darstellung“ → „Streifen“ stehen Bild, Name und Preis klein in einer Zeile. Neue Blöcke beginnen so, Ihre vorhandenen bleiben bei Karten.
- **Produktempfehlungen und „Zuletzt angesehen“:** Gibt es nur zwei oder drei Karten, steht die Überschrift ab 990 px links daneben.

**Warenkorb, Schnellbestellung und Vergleich**
- **Warenkorbseite:** Jeder Artikel steht in einer Zeile mit Bild, Menge, Preis und Kreuz zum Entfernen. Am Handy teilen sich Abo und Menge eine Zeile.
- **Gratisproben** stehen auf der Warenkorbseite als Leiste über den Artikeln, ein Klick legt die Probe in den Warenkorb; „Zur Kasse“ ist am Computer ohne Scrollen zu sehen. In bestehenden Shops: Block „Warenkorb: Positionen“ → „Gratisprobe zeigen“ einschalten, im Block „Warenkorb: Übersicht“
  ausschalten.
- **Schnellbestellliste:** Das Produkt steht einmal da, darunter alle Größen. Eine Leiste am unteren Rand zählt Artikel und Summe und legt alles zusammen in den Warenkorb.
- **Produktvergleich am Handy:** Bis zu drei Produkte passen ohne Wischen nebeneinander, die Bezeichnung steht über den Werten, der beste Wert ist hinterlegt. Ein Kreuz im Bild nimmt ein Produkt heraus.
- **Vergleichsseite:** Vier Plätze für die eigene Auswahl und Ihre vorgeschlagenen Vergleiche als Kacheln mit den Produktbildern. Das Plus führt zu allen Produkten, dort zeigt jede Karte das Häkchen „Vergleichen“.

**Inhalte und Magazin**
- **Überschrift:** Die Dachzeile kann als Reiter auf der oberen Kante des Abschnitts sitzen („Darstellung der Dachzeile“). **Gruppe:** Beginnt eine Karte mit einem Badge, steht es in einer freien Ecke, der Inhalt beginnt auf gleicher Höhe wie daneben. **Spalten:** „Kurze Spalte läuft mit“ hält eine kurze Einleitung neben einer langen Liste im Blick.
- **Button** mit Produkt zeigt den Preis groß in einem eigenen Feld. **Nummerierte Listen** in Texten erscheinen als Schritte mit großen Ziffern.
- **Neuer Block „Themenliste“:** sammelt die Überschriften Ihrer FAQ-Blöcke in einer Liste, die beim Scrollen stehen bleibt und das aktuelle Thema zeigt.
- **Team** hat die Darstellung „Ausweis“. **Blogbeiträge:** Die „Liste“ sieht aus wie ein Inhaltsverzeichnis, neu ist „Erster Beitrag groß, Liste daneben“. **Blogbeitrag:** Titel, Einleitung und Titelbild können nebeneinander stehen. **Seiten:** „Zwischentitel neben dem Text“ macht lange Seiten übersichtlicher.
- **Kollektionen:** Der Name steht jetzt in der freien Ecke des Fotos statt in einer Zeile darunter. Lange Namen werden kleiner oder rutschen unter das Bild.
- **Produktfinder:** Mit „Bilder zeigen“ sehen Ihre Kundinnen und Kunden die Antworten als Bildkacheln. Bilder kommen aus der Kollektion oder aus dem neuen Feld an der Antwort.
- **Bild:** neues Feld „Bildunterschrift“.
- **Bild mit Text:** neue Einstellung „Form des Fotos“. „Schild“ gibt dem Foto die Form Ihres Stils, zum Beispiel einen Papieranhänger mit Faden.
- **Icon mit Text:** neue Anordnung „Schild“: Die Kachel wird zum Papieranhänger, zur Etikettzeile oder zur weichen Karte.
- **Zeitleiste:** Kurze Zeitpunkte wie „Tag 30“ oder „1“ stehen groß auf der Linie. Ab 15 Zeichen bleibt es bei Punkten.
- **Routine „Nebeneinander“:** große Produktbilder mit der Schrittnummer in der Ecke. Das Bild führt zum Produkt.
- **Inhaltsstoffe im Fokus:** Mit Bild steht der Name in der Ecke des Fotos.

**Formulare, Termine, Standorte und Herkunft**
- **Formulare:** Kontakt, Widerruf, Kündigung und Kommentare stehen als ein Blatt: Die Bezeichnung steht im Feld, optionale Felder sind benannt, Fehler stehen beim Feld.
- **Lexikon:** Lange Listen laufen in Spalten wie ein Register. Auf der Seite eines Inhaltsstoffs steht der Name groß, darunter blättern Sie zum vorigen und nächsten Eintrag.
- **Termine:** Der nächste Termin steht groß mit Foto und Knopf, die weiteren als Zeilen zum Aufklappen. Neues Feld „Wenige frei“ am Termin zeigt die Plätze auf einem Schild.
- **Standorte:** Der Ort steht groß vorn, ein Knopf „Route“ öffnet Google Maps oder auf Apple-Geräten Apple Karten, am Handy steht daneben „Anrufen“. Mit einer Spalte ist jeder Standort eine Zeile.
- **Bild mit Markierungen:** „Alle Produkte in den Warenkorb“ macht aus Legende und Einkauf eine Liste mit den Nummern der Punkte. Neue Anordnung „Linien: Beschriftung links und rechts“.
- **Herkunftskarte:** Ein Ort ist immer offen, mit Bild, Höhenlage und Produkten in der freien Ecke der Karte; ein Faden führt zu seinem Punkt, Pfeile blättern. Neu: „Zuerst gezeigter Ort“ und die Landfarbe „Schema: Grundfarbe“.

**Kopf- und Fußzeile**
- **Menü am Computer:** Der geöffnete Menüpunkt wird zum Karteireiter und geht ohne Linie in das Untermenü über.
- **Packungen im Menü:** Mit **„Packungen zeigen“** im Block „Menü“ stehen in kurzen Menüs mit kleinen Bildern bis zu fünf Produkte der Kollektion in der Zeile. Die Bilder laden erst beim Öffnen.
- **Bildkacheln im Menü:** Reicht das Menü nur über den Inhalt, stehen ab sieben Punkten vier Kacheln nebeneinander; eine Hervorhebung ohne Produkt füllt die freie Stelle.
- **Ankündigungsleiste:** Mehrere Meldungen stehen in einer Zeile. Passen sie nicht, wechseln sie einander ab.
- **Brotkrumen:** Am Handy steht nur noch ein Schritt zurück zur Ebene darüber.
- **Fußzeile:** Neue Einstellung **„Position des Shopnamens“**: Unten füllt der Name als Letztes auf der Seite die ganze Breite. Lange Linklisten stehen in zwei Spalten, die untere Leiste hat drei klare Zeilen, die Zahlungssymbole keine Kästen mehr.
- **Newsletter-Anmeldung:** Neue Darstellung **„Linie“**: Die Adresse steht groß in der Überschriften-Schrift auf einer Linie.
- **Altersabfrage:** Das Mindestalter steht riesig neben der Frage.

**Bewegungen**
- **Abdunklung:** Hinter Warenkorb, Filter, Sortierung, Fenstern und der Größenwahl am Handy wird die Seite jetzt weich dunkler und wieder heller, im selben Takt wie die Bewegung davor.
- **Info-Fenster und Schnellansicht** stehen mit jeder Handschrift nach rund 0,3 Sekunden statt nach bis zu einer Sekunde. Beim Schließen klappen Fenster in ihr Kreuz zusammen.
- **Größenwahl auf der Produktkarte** rollt am Computer aus ihrer Zeile auf. Am Handy gleitet sie auch wieder hinaus, ebenso die Vergleichsleiste.
- **Seitenübergang:** Das Produktbild wandert auch auf dem Rückweg in seine Karte. Mit „Ruhig“ und „Weich“ geht erst die alte Seite, dann kommt die neue, die Kopfzeile bleibt stehen.
- **Vergleichstabelle:** Die eigene Spalte läuft in einem Zug von oben nach unten durch, auch in dunklen Farben.
- **„Portionsband“** läuft in rund 1,5 statt gut 3 Sekunden durch.
- **Handschrift „Weich“:** Flächen mit Fotos und Texten erscheinen als Ganzes. Marker in Überschriften streichen in jeder Handschrift erst über die Wörter, wenn sie stehen.
- **„Scroll-Story“:** Die Nummer der Folie rollt weiter wie bei einem Zählwerk.
- **Reiter:** Ist der neue Inhalt kürzer oder länger, gleitet die Kante darunter an ihren Platz, statt dass die Seite springt.
- **Papieranhänger** am Foto schwingen beim Überfahren einmal kurz. Abschalten: Theme-Einstellungen → „Animation“ → **„Hover und Buttons“**.
- **Warenkorb-Seitenleiste:** Sie öffnet nicht mehr leer. Der Artikel steht mit dem Klick darin, mit Foto, Name und Größe; Preise und Summe folgen, sobald der Shop geantwortet hat.
- **Warenkorb:** Zeilen klappen beim Entfernen zu und beim Hinzufügen auf, statt zu verschwinden und zu erscheinen. Der Fortschrittsbalken läuft auf seinen neuen Stand, eine erreichte Stufe färbt sich, wenn er bei ihr ankommt.
- **„Zur Kasse“** füllt sich nach dem Klick in der Leitfarbe, bis die Kasse lädt.
- **Produktkarten:** Das Foto antwortet sofort auf den Klick, bis die Produktseite da ist.
- **Filtern und Sortieren:** Karten, die bleiben, gleiten an ihren neuen Platz, neue blenden ein.
- **Knöpfe:** Beim Überfahren wechselt die Schrift an derselben Kante wie die Fläche. Abschalten: Theme-Einstellungen → „Animation“ → **„Hover und Buttons“**.
- **Kaufart:** Die gewählte Fläche wandert zwischen „Abo“ und „Einmalkauf“ und von Intervall zu Intervall.
- **Galerie:** Ein Vorschaubild führt direkt zu seinem Bild, die Bilder dazwischen rollen nicht mehr vorbei.
- **Handy-Menü:** Es rollt herunter, Ankündigungsleiste und Kopfzeile gleiten mit, statt zu springen. Im Menü „Regal“ fallen die Kacheln eines Bereichs nacheinander hinein.
- **Land und Sprache:** Die Liste klappt an ihrem Knopf auf, in 0,2 Sekunden.
- **Stil „Nordform“:** Menü und Suche rollen herunter statt überzublenden (Abschnitt „Kopfzeile“ → **„Animation“** steht auf „Aufklappen“). In bestehenden Shops bleibt Ihre Einstellung.

**Behoben**
- **Seitenübergang:** Stand dasselbe Produkt auch im Menü, wanderte sein Bild nicht mit.
- **Produktfinder am Handy:** Die Liste verschwand beim Schließen mit einem Schnitt.

### 26. Dezember 2026 – Ein Stil für alle Ecken

**Bitte prüfen**
- **Badges am Produktbild:** „Angebot“, „Ausverkauft“ und eigene Badges stehen jetzt auch am ersten Bild der Produktseite, in „Hervorgehobenes Produkt“ und in der Schnellansicht. Abschalten: Theme-Einstellungen →
  „Produktdaten“ → **„Badges auch am Produktbild“**.
- **„Badges am Foto“** (unter „Stil“) formt jetzt auch Popup, Schnellansicht, Info-Fenster, die Hervorhebung im Menü, Brecher-Kachel, Block „Badge“, Scroll-Story und Video-Reels. Mit „Bündig in der Ecke“ bleibt dort alles
  wie bisher. Siehe [Badges](05-collections.md#badges).

**Neu**
- **Warenkorb:** Abo und Rabatt stehen je Position in einer Zeile; ein Klick darauf öffnet „Abo ändern“.
- **„Set zusammenstellen“:** Das Feld **„Rabatt als Zahl“** zeigt den Vorteil rechts in der Leitfarbe, z. B. „−10 %“. Siehe [Set zusammenstellen](07-cart-and-checkout.md#set-zusammenstellen).

**Geändert**
- **Registerkarten:** Der aktive Reiter geht in seine Fläche über. **Vergleichstabelle:** Ihre Spalte liegt sichtbar oben auf. **Mengenstaffel:** Die Ersparnis steht als Feld am Rand.
- **Lange Produktnamen** in „Passt dazu“ (Warenkorbseite) und in der Schnellbestellliste stehen ganz da.

**Behoben**
- **„Jetzt kaufen“** mit dem Stil „Umriss“ war gefüllt.
- **Breite Untermenüs** verdeckten Teile von Suche und Konto.
- **Suche:** Der Reiter „Alle“ zeigt Produkte, Seiten und Beiträge.
- **Inhaltsstoff-Lexikon:** „Vitamin B2“ steht vor „Vitamin B12“.
- **„Bild mit Text“** über die volle Breite: Der Text beginnt an derselben Kante wie die übrige Seite.
- **Kollektionsliste** im Kartenstil „Rahmen“: kein Streifen mehr unter dem Foto, Kacheln einer Reihe gleich hoch.
- **Abholung** mit nur einem Standort steht einmal da, über Zutatenlisten stehen keine Portionen mehr.
- **Popup, Info-Fenster und Schnellansicht** sprangen beim Schließen in die linke obere Ecke.
- **Handy:** Ein Tipp neben Filter, Sortierung oder Größenwahl schließt nur noch das Fenster und öffnet nicht mehr das Produkt darunter.

### 25. Dezember 2026 – Badges, Abo, verwandte Produkte, EU-Pflichten

**Bitte prüfen**
- **Badges auf Produktkarten:** Der Abo-Rabatt und Angaben aus Metafeldern stehen jetzt unten beim Preis statt am Foto. Für „Angebot“, „Ausverkauft“ und
  eigene Badges macht das Foto Platz. So sah es vorher aus: **„Badges am Foto“** (unter „Stil“) auf „Bündig in der Ecke“ und **„Ort des Etiketts“**
  (unter „Produktdaten“) auf „Am Foto“. Siehe [Badges](05-collections.md#badges).
- **„Abo vorauswählen“** ist in neuen Shops und beim Wechsel des Stils aus; Shopify empfiehlt, beim ersten Aufruf den Einmalkauf zu zeigen. Ihr
  gespeicherter Wert ändert sich nicht. Zurück: Theme-Einstellungen → „Produktdaten“ → **„Abo vorauswählen“**.
- **Bedienhilfen-Panel entfällt:** Shopify erlaubt in Themes keine Funktionen mehr, die eine App nachbilden. War das Panel bei Ihnen eingeschaltet,
  verschwindet der Knopf; eine App aus dem Shopify App Store kann ihn ersetzen. Unabhängig davon folgt das Theme den Einstellungen des Geräts, siehe
  [Barrierefreiheit](13-accessibility.md).

**Neu**
- **Verwandte Produkte:** Legen Sie jede Sorte (Duft, Geschmack, Farbe) als eigenes Produkt an, verbindet ein Metafeld die Sorten wieder: auf der
  Produktseite als Auswahl vor der Packungsgröße, auf Wunsch auch als Farbfelder auf Produktkarten und in der Schnellansicht. Ohne Eintrag ändert sich
  nichts. Einrichtung: [Produktdaten](09-product-data.md#verwandte-produkte-einrichten).
- **„Erneut bestellen“ weiß, was bald ausgeht:** Mit **„Restreichweite zeigen“** steht an jedem Artikel der letzten Bestellung „Reicht noch etwa 8 Tage“
  mit Füllbalken, auf Wunsch das Dringendste zuerst. **„Kurzer Hinweis“** zeigt nur den Artikel, der als Nächstes ausgeht, mit einem Knopf zum
  Nachbestellen. Dafür brauchen Ihre Produkte „Portionen pro Packung“. Siehe [Restreichweite](07-cart-and-checkout.md#restreichweite).
- **„Set zusammenstellen“ auch im Abo:** Schalten Sie im Block **„Set im Abo anbieten“** ein, wählen Kunden für das ganze Set zwischen Einmalkauf und
  Ihren Abo-Plänen. Voraussetzung: Alle Produkte und Varianten im Set haben denselben Plan. Siehe [Set im Abo](07-cart-and-checkout.md#set-im-abo).
- **Vorausbezahlte Abos und Einstiegspreise:** Bezahlen Ihre Kunden mehrere Lieferungen auf einmal oder ändert sich der Preis nach den ersten
  Lieferungen, steht das jetzt überall da: „48,00 € für 6 Lieferungen im Voraus“, „Erste Lieferung 8,00 €, danach 9,00 €“. Verglichen wird immer der
  Preis einer Lieferung. Siehe [Vorausbezahlte Abos](10-subscriptions.md#vorausbezahlte-abos).
- **Viele Lieferintervalle:** Ab fünf Plänen in einer Gruppe steht ein Auswahlfeld statt einer langen Liste. Haben Sie mehrere Abo-Gruppen, steht ihr
  Name darüber.
- **Link „Abo-Bedingungen“** unter den Kaufoptionen, sobald unter Einstellungen → Richtlinien eine Abo-Richtlinie steht.
- **Kontaktformular mit eigenen Feldern:** Fügen Sie dem Block „Kontaktformular“ Blöcke **„Formularfeld“** hinzu: Text, Auswahlliste, Ankreuzfeld,
  Datum, Zahl oder Telefonnummer. Name, Telefon und Nachricht lassen sich einzeln zeigen und zur Pflicht machen. Einleitung, Knopf und Text nach dem
  Absenden sind frei wählbar, die Bestätigung zeigt auf Wunsch Datum, Uhrzeit und eine Kopie der Angaben. Nach einem Fehler bleiben alle Eingaben
  stehen.
- **Zwei Seitenvorlagen:** `withdrawal` („Vertrag widerrufen“) und `cancellation` („Verträge hier kündigen“).
- **Fußzeile:** zwei hervorgehobene Links und ein Knopf **„Cookie-Einstellungen“**, der Shopifys Cookie-Banner wieder öffnet. Beides stellen Sie in der
  **„Unteren Leiste“** ein.
- **Gewährleistung (EU):** Der neue Block zeigt die amtliche EU-Mitteilung zur gesetzlichen Gewährleistung in 24 Sprachen. Neue Shops haben ihn auf der
  Produktseite schon, in bestehenden fügen Sie ihn selbst hinzu.
- **Handbuch:** Was seit wann gilt, was das Theme beiträgt und was es nicht kann, steht unter
  [Pflichtangaben](11-compliance.md#9-widerruf-vertrag-widerrufen). Es ist keine Rechtsberatung.
- **Badges:** Drei Formen, Rabatt in Prozent am Badge „Angebot“ (abschaltbar) und **„Leitfarbe“** für eigene Badges.
- **Steuerhinweis abschaltbar:** Theme-Einstellungen → „Produktdaten“ → **„Hinweis zu Steuern und Versand anzeigen“** gilt für Schnellansicht, Warenkorb
  und „Hervorgehobenes Produkt“. Für die Produktseite bleibt der Schalter im Block „Preis“. In Deutschland ist der Hinweis Pflicht: Lassen Sie dort
  beide an.

**Geändert**
- **Kaufknopf:** Mit gewähltem Abo heißt er „Abo in den Warenkorb“, auch in der fixierten Kaufleiste und in der Schnellansicht.
- **Kontrast erhöhen:** Wer das am Gerät einschaltet, sieht Texte über Videos und Akzentflächen auf ruhigem Grund.
- **Schnellbestellliste:** Bei Produkten mit nur einer Variante erscheint sie nicht mehr.

**Behoben**
- **Mindestmengen (B2B):** Reicht der Bestand nicht für die Mindestmenge, bietet das Theme den Kauf auch auf Karten, in Schnellansicht, Vergleich,
  Reels, „Bild mit Markierungen“ und „Passt dazu“ nicht mehr an.
- **Nur im Abo erhältlich:** Varianten ohne Abo-Plan zeigen keinen Preis 0 mehr und stehen nicht zur Wahl. Ordnen Sie jeder Variante einen Plan zu.
- **Kaufen bei schlechter Verbindung:** Ein Klick auf „In den Warenkorb“ geht nicht mehr verloren, wenn ein Skript nicht lädt.
- **„Konto anzeigen“:** Ausgeschaltet verschwindet das Konto auch aus dem mobilen Menü.
- **Ankündigungsleiste:** Ohne Ankündigung bleibt kein leerer Streifen mehr stehen. Im Editor finden Sie die Leiste weiter, mit einem Hinweis.
- **Land und Sprache in der Ankündigungsleiste:** Der Editor zeigt nur noch Einstellungen, die dort wirken.
- **Karussell:** Texte und Formulare nutzen die ganze Folie, die Seitenzahl stimmt.
- **Links:** Strg- oder Cmd-Klick auf ein Video oder „Karte laden“ öffnet einen neuen Tab.
- Nach dem Absenden des Kontaktformulars liegen Bestätigung und Fehlermeldung nicht mehr unter der Kopfzeile, die beim Scrollen stehen bleibt.

### 25. Dezember 2026 – Durchsicht des ganzen Themes

**Bitte prüfen**
- **„Zuletzt angesehen“:** Verlangt Ihr Shop eine Einwilligung, merkt sich das Theme angesehene Produkte erst nach der Zustimmung im Cookie-Banner.
  Einträge verfallen nach 30 Tagen. Die Angaben für Ihre Datenschutzerklärung stehen unter
  [Pflichtangaben](11-compliance.md#8-was-das-theme-im-browser-speichert).
- **„Gliederungsebene (SEO)“** ändert nur noch die Gliederung, nie das Aussehen. Steht sie bei Ihnen nicht auf dem Standard, sieht der Titel jetzt wieder aus
  wie im Standard.
- **„Schnelllinks“ der Suche:** Ohne eigene Auswahl erscheint bei leerem Suchfeld Ihr Hauptmenü. Ohne Links geht es weiter: Menü aus dem Feld entfernen.
- **Leere Blöcke:** Akkordeons, Tabs, Karussells und Einträge ohne Inhalt erscheinen im Shop nicht mehr. Im Editor steht an ihrer Stelle, was fehlt.

**Neu**
- **Eigenes Liquid und Apps:** Den Block „Eigenes Liquid“ gibt es auch in Kopfzeile, Fußzeile und „Hervorgehobenes Produkt“, App-Blöcke auch in Tabs und
  Karussell.
- **Mehr Auswahl:** „Anwendung“ hat jetzt eine **„Gliederungsebene (SEO)“**, „Produktvergleich“ und „Schnellbestellliste“ bieten dort mehr Ebenen. Die
  Überschrift von „FAQ“ gibt es in sechs Größen, Blogbeiträge, Kollektionsliste und Team haben dieselben vier Bildformate.
- **Datentafel „Lebensmittel“:** **„Spaltenkopf 2“** gilt jetzt auch dort, zum Beispiel „Pro 100 ml“ für Getränke.
- **Etikett am Menüpunkt:** auch an Punkten der dritten Ebene und im Handy-Menü „Regal“.
- **Bild mit Markierungen:** Reduzierte Produkte zeigen den alten Preis.

**Geändert**
- **Titel auf Karten:** Produkt- und Beitragskarten kürzen Titel nicht mehr. Preise und Knöpfe einer Reihe bleiben auf einer Höhe. Auch in der Routine
  stehen Produktnamen ganz da.
- **Videos von YouTube und Vimeo:** Auch in den Produktbildern lädt der Player erst nach einem Klick.
- **Weniger Daten:** iPad, Safari und Firefox laden kleinere Bilddateien, die Inhaltsstoffe am Handy sind schärfer. Seiten mit vielen Varianten sind kleiner.
  Kollektion und Suche starten mit weniger JavaScript.
- **Produktseite beim Laden:** Der Kaufbereich springt nicht mehr.
- **Seiten vorab laden:** Das klappt jetzt auch in Sprachordnern wie `/de`. Richtlinien, Anmeldung und Dateien wie PDF lädt der Shop nicht mehr vorab.
- **Am Handy leichter zu treffen:** Links der senkrecht wechselnden Ankündigungsleiste und Kollektionsnamen in der Überschrift.
- **Knöpfe am Handy** behalten nach dem Antippen nicht mehr die Farbe vom Überfahren.
- **Termine und Standorte:** Der Kalender blättert nicht mehr hinter den laufenden Monat zurück. Besucher aus den USA und Großbritannien lesen Entfernungen
  in Meilen.
- **Suchmaschinen:** Grundpreis und alter Preis stehen in der Form, die Google erwartet. Versandangaben gelten nur für das Land Ihres Shops, Termine
  brauchen einen Ort, die Startseite nennt Ihre Rückgaberegel.
- **Frisch installiert:** Abschnitte der Startseite, die erst mit Ihren Inhalten etwas zeigen, sind ausgeschaltet. „Refill“ (am Handy)
  und „Pumice“ haben im Aufmacher einen Knopf zu allen Produkten.

**Behoben**
- **Warenkorb:** Ein gewähltes, noch nicht übernommenes Lieferintervall geht nicht mehr verloren, und „Rückgängig“ erscheint immer.
- **Vorbestellung:** „Du sparst … pro Lieferung“ steht nur noch am Abo.
- **Schmale Handys:** Lange Wörter, Knopftexte, große Beträge, Kundenstimmen in einer Reihe und Karussells machen die Seite nicht mehr breiter als den
  Bildschirm.
- **Popup:** Wer es in einem anderen Tab geschlossen oder sich dort angemeldet hat, sieht es nicht noch einmal.
- **Schnelles Blättern:** In Karussells, Produktbildern und Vollbild zählt jeder Klick. Der Zähler springt nicht mehr hin und her.
- **Produktbilder im Vollbild:** Der vergrößerte Ausschnitt springt am Rand nicht mehr. Beim Schließen geht es zum richtigen Bild zurück.
- **Kopfzeile beim Scrollen:** Kurz unter dem Seitenanfang wechselt sie nicht mehr ständig zwischen groß und klein.
- **Formulare:** Screenreader lesen die Bestätigung nach dem Absenden vor.
- **Menü per Klick:** Es öffnet genau unter seinem Menüpunkt.
- **Suche:** Wer nach der Pfeiltaste weitertippt, sucht mit Enter nach dem Text, nicht nach dem alten Vorschlag.
- **Zahlen und Einheiten:** „Reicht 1 Tag“ statt „1 Tage“, in allen Sprachen in der richtigen Form. Mengen stehen als „0,5 l“, „60 Stk.“ und „2 m²“ da.
- **Eigene Bezeichnung der Portion:** Die Etikett-Tafel zeigt Ihr Wort, der Reichweitenrechner schneidet lange Bezeichnungen nicht mehr ab.
- **Produktvergleich:** Eine Zeile mit Metafeld, aber ohne Bezeichnung, hat jetzt einen lesbaren Namen.
- **Kennzahlen:** Das Datum unter der Reichweite berührt den Wert nicht mehr.
- **Barrierefreiheit:** Der Fokus ist überall zu sehen, auch im Kontrastmodus von Windows, und geht nach Schnellansicht und Kopieren nicht mehr verloren.
  Das Handy-Menü „Regal“ geht ganz mit der Tastatur. Kommentar und Benachrichtigung melden wie das Kontaktformular, ob es geklappt hat. Screenreader lesen
  Verborgenes nicht mehr vor. Das Kapitel [Barrierefreiheit](13-accessibility.md) ist neu geschrieben.
- **Ältere Browser** (Safari 16, Firefox bis 124): Länder- und Sprachwahl öffnet vor dem Menü, nicht dahinter. Der Hinweis nach dem Hinzufügen lässt sich
  am Handy schließen, und Punkte der Herkunftskarte führen zu ihrer Angabe.
- **Drucken:** Kaufleiste und Kopfzeile stehen nicht mehr mitten auf der Seite.
- **Theme-Editor:** Wer **„Kopfzeile beim Scrollen“** auf „Scrollt mit“ stellt, sieht mitlaufende Spalten sofort an der richtigen Stelle, nicht erst nach
  dem Neuladen.

### 25. Dezember 2026 – Vorbestellung, Mindestmengen, Set

**Geändert**
- **Vorbestellung:** Auch Karten, Bildmarkierungen, Video-Reels und Produktvergleich sagen jetzt „Vorbestellen“. Routine, „Häufig zusammen gekauft“, Set
  und „Erneut bestellen“ nennen sie mit Termin in der Zeile. Jede dieser Bestellungen trägt die Eigenschaft „Vorbestellung“, vorher nur Käufe von der
  Produktseite und aus der Schnellansicht. Ohne Termin steht dort „Versand, sobald auf Lager“.
- **Set zusammenstellen:** Es erscheint nur, wenn genug Produkte für die Mindestmenge bestellbar sind. Mehr als der Bestand lässt sich nicht wählen.
- **Abo bei reduzierten Produkten:** Neben dem Abo-Preis ist überall der Preis des Einmalkaufs durchgestrichen. Karten, Bildmarkierungen, Video-Reels
  und Produktvergleich zeigten dort den alten, höheren Preis.
- **Seiten vorab laden:** Die Voreinstellung „Refill“ steht wie „Mortar“ und „Pumice“ auf „Vollständig vorbereiten“. Bestehende Shops behalten ihre Einstellung.

**Behoben**
- **Mindestmengen (B2B):** Set, Routine, „Häufig zusammen gekauft“ und Geschenkverpackung legen die Mindestmenge hinein, und die Summe rechnet damit.
  Vorher lehnte Shopify den Kauf ab.
- **Bestand unter der Mindestmenge:** Der Kaufknopf der Produktseite heißt „Nicht verfügbar“ und nennt darunter den Grund.

### 24. Dezember 2026 – Kaufweg und Preise

**Geändert**
- **Preis „ab“:** Karten, Suche, Menü, Vergleich und Regal nennen den niedrigsten Preis unter den lieferbaren Varianten. Regal, leerer Warenkorb
  und Termine schreiben „ab“ dazu, wenn die Größen verschieden viel kosten.
- **Grundpreis:** Er steht jetzt auch an Bildmarkierungen, Video-Reels, in der Hervorhebung im Untermenü, im Regal und im leeren Warenkorb.
- **Erneut bestellen:** Ist von einem Artikel weniger da als damals, steht die heutige Menge mit Grund in der Liste. Vorher kam nach dem Klick nur
  eine Fehlermeldung.
- **Abo beim Namen:** Routine und „Häufig zusammen gekauft“ nennen das Abo, wenn es ein Produkt nur im Abo gibt.
- **Vorbestellung und Testkauf aus Apps:** Das Theme behandelt sie nicht mehr als Abo. Ist an der Kasse weniger fällig als der Preis, steht
  „Heute fällig“ dabei.
- **„Rückgängig“ im Warenkorb:** Es bleibt stehen, solange Maus oder Tastatur darauf sind.
- **Gutschein an Empfänger:** Eine falsche E-Mail-Adresse meldet das Feld sofort, nicht erst der Warenkorb.
- **Gratisprobe und „Set zusammenstellen“:** Beides erscheint nur, wenn etwas lieferbar ist. **„Anzahl Produkte“** zählt nur bestellbare.
- **Schnellansicht:** mit Hinweis zu Steuer und Versand. „zzgl. Versand“ steht nur an Produkten, die verschickt werden.
- **Routine als Kacheln:** Die schmale Zeilenform nennt die Variante, die in den Warenkorb kommt, wenn **„Varianten wählbar“** aus ist.
- **Positionen aus Apps:** Garantien und Gravuren nennen im Warenkorb ihr Produkt, Bundles ihre Bestandteile. Was die App sperrt, hat keine Knöpfe mehr.

**Behoben**
- **Artikel doppelt im Warenkorb:** Das passierte bei „Alle in den Warenkorb“ und in der Schnellbestellung, wenn von einem Artikel zu wenig da war,
  und nach einem Verbindungsabbruch beim Kauf.
- **Mengenrabatt:** Wer im Warenkorb schnell zwei Artikel änderte, verlor die zweite Änderung.
- **Kaufknopf:** Die Summe stimmt mit Mengenpreisen aus Ihrem B2B-Katalog und sofort nach dem Wechsel zwischen Einmalkauf und Abo.
- **Lieferdatum:** Es stimmt auch, wenn jemand Stunden oder Tage später in den offenen Tab zurückkommt.
- **Meldungen:** Klappt es mit „Rückgängig“, Geschenkverpackung, Bestellnotiz oder Probentausch nicht, steht das jetzt da.
- **Rabatte mit Nachkommastelle:** „12,5 %“ steht überall in der Schreibweise der Sprache.
- **Mengenstaffel:** Die Ersparnis je Packung vergleicht nur noch Grundpreise mit derselben Einheit.
- **Nach der Bestellung:** „Zurück“ zeigt nicht mehr den alten Warenkorb.

### 24. Dezember 2026 – Karten zeigen auf Wunsch den Nachfüllbeutel

**Neu**
- **Gezeigte Variante auf der Karte:** In „Kollektion: Produktliste“ und „Produkte aus Kollektion“ legen Sie fest, welche Variante die Karten zeigen, zum
  Beispiel „Nachfüllbeutel“. Bild, Preis und Kaufknopf gehören dann zu dieser Variante. Bleibt das Feld leer, ändert sich nichts.

**Geändert**
- **Suche ohne Treffer:** Ist unter **„Vorschläge ohne Treffer (Menü)“** nichts gewählt, erscheinen die Kollektionen aus dem Hauptmenü, nicht mehr
  die Produkttypen.
- **„Passt zur Packung“:** Der Hinweis steht an einem Abo nur noch, wenn die Packung wirklich bis zur nächsten Lieferung reicht und nicht viel
  länger. Das vorausgewählte Abo bleibt dasselbe.
- **Reichweitenrechner:** Reicht eine Packung viel länger als das längste Lieferintervall, rät er zum Einmalkauf.
- **Ersparnisrechner:** Er erscheint erst, wenn eine Variante mit Abo gewählt ist, und sagt, wenn das Abo mehr liefert, als gebraucht wird.
- **Mengenstaffel:** Gilt der Rabatt nicht im Abo, steht das jetzt dabei.
- **Schnellbestellliste am Handy:** Packungsgröße und Artikelnummer stehen vollständig da, die Zeilen sind dafür etwas höher.
- **Datentafel:** Die Zeile „Portionen pro Packung“ verwendet Ihre Bezeichnung, zum Beispiel „Anwendungen pro Packung“.
- **Erstes Bild:** „Alle Kollektionen“, Blog und Ihre eigenen Seiten zeigen das erste Bild früher, auch ohne **„Sofort laden“**. Haben Sie die
  Einstellung an einem Bild eingeschaltet, gilt weiterhin dieses.
- **Filter, Sortierung und „Mehr laden“:** Der Shop lädt nur noch die Produktliste neu, nicht mehr die ganze Seite.
- **Kollektionsseite am Handy:** Das Bild hinter der Überschrift lädt in passender statt voller Größe. Mit senkrecht wechselnder Ankündigungsleiste
  oder mittiger Kopfzeile erscheint die Seite früher.

**Behoben**
- **Mikrogramm:** „µg“ wurde in Großbuchstaben zu „MG“. Das betraf zum Beispiel Dosierungen in kleinen Überschriften.
- **Videos:** Standbilder waren unscharf.
- **Lange Wörter am Handy:** Namen in der Routine und Titel wurden mitten im Wort oder ohne Not getrennt.
- **Standorte:** Das Beispiel im Suchfeld passt zu Ihren Standorten. Links zur Route funktionieren zuverlässig.
- **Aussehen:** randlose Bilder ohne runde Ecken, Zitate in Spalten, abgeschnittene Unterlängen in großen Titeln.
- **Mengen an der Kasse:** Wer im Warenkorb einen Artikel entfernte und sofort zur Kasse ging, konnte falsche Mengen der übrigen Artikel bekommen.
- **„Zur Kasse“ auf iPhone und Mac:** Direkt nach einer Änderung im Warenkorb führte der Knopf in Safari zurück in den Warenkorb statt zur Kasse.
- **Links auf iPhone und Mac:** Wer eine Größe, einen Filter oder eine Menge änderte und gleich einen Link antippte, kam in Safari nicht ans Ziel.
- **„Zurück“ zur Produktseite:** Die markierte Größe war danach nicht immer die, die im Warenkorb landete.
- **„Im Abo X sparen“ im Warenkorb:** Mit Mengenrabatt stand dort eine zu hohe Ersparnis. Jetzt zählt der Preis, der gerade gezahlt wird.
- **Rabatte mit Nachkommastelle:** Eine Mengenstaffel mit „12,5 %“ rechnet jetzt genau, bisher galten 12 %.
- **Zwei Kauf-Blöcke auf einer Seite:** Jeder Knopf nimmt die Menge, die neben ihm steht.
- **Vorschaubilder:** Steht die Maus oder der Finger darauf, lässt sich die Seite wieder scrollen.
- **Tastatur:** Der Kaufknopf der Karten zeigt, dass er ausgewählt ist. Im Handy-Menü in der Darstellung „Regal“ öffnet und schließt die Leertaste jeden Reiter.
- **Aktionskachel:** Der Link ändert beim Überfahren seine Farbe nicht mehr. Die Füllung im Kaufknopf der Karten sitzt genau auf dem Knopf.

### 23. Dezember 2026 – Fehlersuche im ganzen Theme, weniger JavaScript

**Geändert**
- **Konto am Handy:** Neben dem Warenkorb steht jetzt auch am Handy ein Konto-Symbol. Lange Shopnamen werden dafür kleiner,
  auf sehr schmalen Handys zeigt der Warenkorb eine Tasche statt des Wortes.
- **„Bild mit Text“:** In schmalen Spalten und im Karussell steht das Bild über dem Text statt daneben.
- **Preis ohne Kaufoptionen:** Fehlt auf einer Seite der Block **„Kaufoptionen“**, zeigt sie den Preis des Einmalkaufs, auch wenn
  ein Abo vorausgewählt ist. So steht dort derselbe Betrag wie im Warenkorb.
- **Mengenstaffel:** **„Vorausgewählte Stufe“** wirkt jetzt auch, wenn das Mengenfeld eingeschaltet ist.
- **Anzahl im Kollektionskopf:** Sie nennt immer die Größe der Kollektion, die Anzahl nach dem Filtern steht über dem Raster.
- **Weniger JavaScript beim Laden:** Die Produktseite lädt am Anfang rund 40 % weniger JavaScript. Vollbild,
  Schnellansicht, Auswahl auf der Produktkarte und Auswahl von Land und Sprache laden erst, wenn jemand sie ansteuert.
- **Warenkorb-Fenster:** Es öffnet schneller. Seinen Inhalt lädt der Shop erst beim Ansteuern oder Öffnen, bis dahin stehen
  dort kurz graue Flächen.
- **Mengenfelder:** „+“ springt überall auf die nächste gültige Menge, auch wenn die eingetippte Zahl nicht zur
  Schrittweite passt. In der Schnellbestellung ist „+“ an der Höchstmenge gesperrt.
- **Eigene Skripte:** Greift ein eigenes Skript auf die Artikel im Warenkorb-Fenster zu, findet es sie erst nach dem Öffnen.
- **Theme-Editor:** Beschriftungen und Hinweise in elf Sprachen geprüft und verbessert. Im Deutschen heißen einige
  Einstellungen jetzt anders, z. B. „Rabattcode“ statt „Gutscheincode“ und „Standbild“ statt „Vorschaubild“. Ihre Werte
  bleiben unverändert.
- **Safari:** Seiten mit Produktkarten (Kollektion, Suche, Startseite) laden, filtern und sortieren auf iPhone, iPad und
  Mac deutlich schneller. Das Aussehen bleibt gleich.
- **Kollektionen in der Überschrift mit Bild:** Am Handy lädt das Kollektionsbild jetzt vor den Produktbildern.
- **Hintergrundvideo:** Das Standbild zählt in der Messung der Ladezeit verlässlich als größtes Bild, nicht mehr das
  später startende Video.
- **Suchseite:** Screenreader unterscheiden das Suchfeld der Seite von dem in der Kopfzeile.

**Behoben**
- **Handy-Menü:** Es ließ sich nach dem Scrollen in Chrome nicht mehr schließen.
- **Warenkorb:** Schnelle Klicks auf „+“ und „−“, halb getippte Zahlen und die Notiz gehen nicht mehr verloren, wenn der Shop langsam
  antwortet. „Zur Kasse“ wartet auch auf die Geschenkverpackung.
- **Mengenrabatt:** Mengenstaffel und Kaufknopf runden auf den Cent genau wie der Warenkorb.
- **Produkte mit Abo-Pflicht:** Sie lassen sich auch ohne den Block „Kaufoptionen“ kaufen.
- **Kollektionen:** Beim Filtern reagiert die Seite sofort. Sortieren behält Filter und Marke, nachgeladene Produkte bleiben stehen.
- **Karten:** Die Schnellansicht öffnet mit der gewählten Größe. **„Produktfotos auf weißem Grund freistellen“**
  verträgt sich mit dem zweiten Bild.
- **Schmale Handys:** Warenkorbseite und lange Produktnamen machen die Seite nicht mehr breiter als den Bildschirm.
- **Abschnitte mit App-Block oder „Eigenes Liquid“:** Sie verschwinden im Shop nicht mehr.
- **Reiter:** Ein Link auf eine Frage öffnet den passenden Reiter, ein Video mit Ton hält beim Wechsel an.
- **Termine, Standorte, Reichweitenrechner, Countdown, Etikett-Tafel:** mehrere falsche Angaben in Randfällen.
- **Suchmaschinen:** Beschreibungen zeigen Zeichen wie den Apostroph wieder richtig.
- **Variantenwechsel und Mengenänderungen:** Sie laden jetzt wirklich nur noch die nötigen Abschnitte und sind spürbar
  schneller. Bisher kam trotzdem die ganze Seite.
- **Kein doppelter Kauf nach einem Verbindungsfehler:** Ein weiterer Klick auf „In den Warenkorb“ konnte denselben Artikel
  ein zweites Mal hineinlegen.

### 22. Dezember 2026 – Schnellerer Kaufweg, schnellere Seiten

**Geändert**
- **Warenkorb öffnet sofort:** Mit „In den Warenkorb“ erscheint das seitliche Fenster gleich beim Klick, mit der Zeile
  „Wird in den Warenkorb gelegt …“. Geht es nicht (z. B. ausverkauft), steht die Meldung dort und am Kaufknopf.
- **Weniger Daten:** Variantenwechsel, Hinzufügen und Mengenänderungen laden nur noch die nötigen Abschnitte statt der
  ganzen Seite.
- **Scrollen:** Seiten laufen flüssiger, vor allem wenn die Kopfzeile nicht oben stehen bleibt.
- **Früher bedienbar:** Bei langsamer Verbindung sind die Funktionen der Seite früher bereit, zum Beispiel Galerie,
  Variantenauswahl und Kaufknopf. Neben einer Kopfzeile, die beim Scrollen kleiner wird, stehen mitlaufende Spalten
  (z. B. die Galerie) etwa 7 Pixel tiefer.
- **Animationen:** Seiten laden nur noch die Bewegungen, die sie brauchen. Aussehen und Einstellungen bleiben gleich.
- **Bilder:** Produktseite und Produktkarten laden passendere Bildgrößen, vor allem am Desktop und auf iPhones. Die Suche
  lädt die ersten Treffer sofort, „Zuletzt angesehen“ erst beim Heranscrollen.
- **Zweites Bild beim Überfahren:** Es lädt nur noch auf Geräten mit Maus.
- **„Nach oben“:** Der Button erscheint jetzt auch am Desktop nur beim Hochscrollen und verdeckt beim Lesen keine Links.
- **Kundenstimmen:** Neue Einträge starten ohne Sterne. Bereits gespeicherte Werte bleiben.
- **Theme-Editor:** Dieselbe Einstellung heißt jetzt in allen Blöcken gleich. Ihre Werte bleiben, nur die Beschriftung
  ändert sich, zum Beispiel:
  - **„Bild anzeigen“** und **„Beschreibung anzeigen“** überall statt „Bild“, „Bild zeigen“ oder „Beschreibung“.
  - **Kopfzeile:** „Logo“ statt „Logo-Bild“, „Auswahl Land/Region anzeigen“ und „Sprachauswahl anzeigen“ wie in der
    Fußzeile; im Menü „Überschrift“ statt „Titel“. **Ankündigungsleiste:** „Übergang“ statt „Wechsel“.
  - **Variantenauswahl:** „Darstellung“ statt „Stil“. **Blogbeiträge** und **Kundenstimmen:** „Anordnung“ statt
    „Darstellung“. **Kollektionsliste:** „Anzahl Kollektionen“ statt „Höchstanzahl“.
  - **Scroll-Story:** „Dachzeile“ statt „Kleine Überschrift“, „Position der Medien“ statt „Bild (Desktop)“.
    **Durchblick:** „Darstellung am Handy“ statt „Am Handy“.

**Neu**
- **Abo in Schritten:** Der Beispielkalender rechnet auf Wunsch in Tagen. Für Pläne wie „alle 30 Tage“ stellen Sie
  **„Einheit des Abstands“** auf „Tage“ und **„Abstand in Tagen“** auf 30. Bestehende Blöcke rechnen weiter in Wochen.

**Behoben**
- **Hintergrundvideo am Handy:** Das Standbild erscheint gleich in voller Größe, statt erst als schmaler Streifen.
- **Menü und Warenkorb gleich nach dem Laden:** Wer sofort tippt, sieht sie nicht mehr kurz ungestaltet; sie öffnen sich,
  sobald ihre Gestaltung geladen ist. Das Suchfeld in der Kopfzeile erscheint am Desktop gleich in voller Breite.
- **Mega-Menü:** Ein Klick auf den Menüpunkt schließt das eben per Maus geöffnete Menü nicht mehr.
- **Warenkorb ohne Antwort:** Reagiert der Shop nicht, erscheint nach 20 Sekunden eine Meldung; weitere Änderungen
  bleiben möglich.
- **Variantenwechsel, Filter, Schnellansicht ohne Antwort:** Reagiert der Shop 20 Sekunden lang nicht, öffnet sich die
  normale Seite, statt dass der Bereich weiter lädt.
- **Lange Wörter in Überschriften** werden jetzt auch getrennt, wenn Ihre Schrift erst nach dem Aufbau der Seite lädt.

### 19. Dezember 2026 – Produktfinder als Satz: ältere Browser, schnelleres erstes Bild

**Verbessert**
- **Ältere Browser** (Safari und iOS 16.4 bis 16.x, Firefox 115 bis 124): Die Antwortlisten im Satz standen dort
  dauerhaft offen und ließen sich nicht bedienen. Jetzt sind sie zu und öffnen beim Klick als Fläche unter dem
  Schild – auch am Handy, wo neuere Browser ein Blatt von unten zeigen. In neueren Browsern ändert sich nichts.
- **Ohne JavaScript** zeigt jetzt auch Safari 16.4 die Fragen als Formular.
- **Schnelleres erstes Bild:** Steht der Satz als Hauptüberschrift oben auf der Seite (Überschrift-Ebene **H1**),
  laden das Bild neben dem Satz und das Bild des ersten Treffers sofort statt verzögert. Bei jeder anderen Ebene
  bleibt alles wie bisher.
- **Barrierefreiheit:** Vor den Treffern steht bei H1 eine unsichtbare Zwischenüberschrift „Treffer“, damit die
  Überschriften-Ebenen lückenlos sind.

**Behoben**
- Aufmacher aus zwei Hälften über einem Hintergrundvideo: In Firefox vor Version 121 stand der Platz für den
  Anhalten-Knopf doppelt da.

### 14. Dezember 2026 – Portionsband und Zahlen aus dem Produkt

**Neu**
- **Block „Portionsband“:** zeigt eine Packung als Reihe von Portionen – verbrauchte leer, übrige voll, die nächste
  im Rahmen „Heute“. Mit eigenen Bildern (leer und voll) oder ohne Bilder als gezeichneter Löffel. Am Ende kann ein
  Bild stehen, z. B. die nächste Packung. Beim Laden leeren sich die Portionen einmal der Reihe nach; mit „Bewegung
  reduzieren“ steht sofort der Endzustand. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md).
- **Zähler-Leiste:** Ein Zähler kann seinen Wert aus einem Produkt nehmen – Reichweite, Preis pro Tag bzw. Portion
  oder denselben Preis im Abo (**„Wert aus“**). „Spalten am Handy“ kennt jetzt auch 3.
- **Button:** Mit einem gewählten **„Produkt“** kann der Button dessen Preis oder Abo-Preis mit Lieferintervall hinter
  der Beschriftung zeigen (**„Preis hinter der Beschriftung“**). Ohne eigenen Link führt er zum Produkt.

Bestehende Zähler und Buttons bleiben unverändert.

### 14. Dezember 2026 – Produktfinder als Satz

**Neu**
- **Produktfinder → „Darstellung“: „Satz“.** Die Fragen stehen als ein Satz in der Überschrift, jede Antwort ist
  ein Schild zum Aufklappen, die passenden Produkte stehen sofort darunter. Den Satz schreiben Sie selbst und setzen
  `[1]`, `[2]`, `[3]` an die Stelle der ersten, zweiten, dritten Frage, zum Beispiel
  `Ich suche etwas [1], [2], fertig in [3].` Optional ein Bild rechts mit dem Schild „Passt am besten“.
- **Frage → „Vorausgewählte Antwort“:** Nummer der Antwort, die beim Laden gewählt ist. Leer: im Satz die erste, in
  der Darstellung „Schritte“ keine.
- Die Form der Schilder folgt **Theme-Einstellungen → Stil → Preisschild** („Schild“ oder „Anhänger“).

Bestehende Produktfinder bleiben unverändert: Standard ist „Schritte“.

### 14. Dezember 2026 – Aufmacher aus zwei Hälften, Routine als Kacheln

Neue Möglichkeiten, alle ausgeschaltet bzw. mit dem bisherigen Aussehen als Standard. Bestehende Shops ändern sich nicht.

**Neu**
- **Spalten → „Abstand zwischen Spalten“: „Keiner“.** Die Spalten stoßen aneinander, z. B. zwei farbige Hälften.
- **Gruppe → „Deckkraft der Fläche“** (mit eigenem Farbschema): Unter 100 % scheint das Hintergrundbild oder -video
  des Abschnitts in der Farbe der Gruppe durch. Prüfen Sie die Lesbarkeit des Textes über Ihrem Bild.
- **Gruppe → „Ausrichtung am Handy“** und **„Bezeichnung für Screenreader“.**
- **Überschrift → „Zusatztext für Screenreader“** und **„Vor Screenreadern verbergen“** (bei „Normaler Text“): für
  eine Schlagzeile, die über zwei Blöcke läuft und trotzdem als eine Überschrift vorgelesen wird.
- **Routine mit Produkten → Anordnung „Kacheln mit großem Bild“**, dazu **„Varianten wählbar“**, **„Text auf dem
  Knopf“**, **„Summe im Knopf zeigen“** und **„Günstigste Packung je Anwendung zeigen“**. Am Schritt ein eigenes
  **„Bild“**. Details: [Produktseite → Routine mit Produkten](06-product-page.md#routine-mit-produkten).

### 14. Dezember 2026 – Kleine Korrekturen

**Behoben**
- **Warenkorb am Handy:** Notiz, Wunschtermin und Geschenkoptionen zeigen auch geöffnet kein Zeichen mehr – wie
  geschlossen. Am Desktop bleibt es bei Plus/Minus bzw. dem Pfeil.
- **Ältere Browser:** Auf Kollektions- und Suchseiten blieb in Safari vor Version 17 das Blatt „Sortieren nach“ fest
  unten im Bild stehen; dort steht jetzt nur die gewohnte Auswahlliste. Im mobilen Menü „Regal“ zeigte Firefox vor
  Version 121 im Fuß eine zusätzliche Leiste.

### 13. Dezember 2026 – Preise, die halten, was sie zeigen

**Neu**
- **Mengenstaffel – wo der Rabatt gilt** (Block „Mengenstaffel“): „Rabatt gilt auch im Abo“ und „Rabatt nur für
  Varianten“. Der Block zeigt einen Rabatt nur noch dort, wo ihn Ihre Rabattaktion im Warenkorb auch abzieht.
  **Bitte prüfen:** Gilt Ihre automatische Rabattaktion nicht für Abos oder nur für einzelne Varianten, stellen Sie
  das hier ein. Standard: wie bisher (Rabatt überall gezeigt).

**Behoben**
- **Produktkarten:** Steht auf der Karte eine vorausgewählte Größe mit „In den Warenkorb“, zeigt die Karte den Preis
  genau dieser Größe – nicht mehr „ab …“ der kleinsten.
- **Schnellbestellung:** Mengen über dem Bestand oder der Höchstmenge werden sofort begrenzt und an der Zeile gemeldet.
- **Set zusammenstellen:** Der Fortschrittsbalken ist erst voll, wenn auch genug verschiedene Produkte gewählt sind;
  der gesperrte Knopf bleibt beim Antippen lesbar.
- **Warenkorb:** Der Rahmen um „Gerade hinzugefügt“ folgt der Kartenrundung (bei runden Ecken war er eine Ellipse);
  „Gratisprobe freigeschaltet“ wird in langen Sprachen am Handy nicht mehr abgeschnitten.
- **Kollektionen in der Überschrift (Handy):** Umlautpunkte in mehrzeiligen Titeln bleiben sichtbar.
- **Produktvergleich (Handy):** Zwei Produkte passen nebeneinander; lange Wörter trennen an der Silbe.
- **Kartenstil „Kachel“:** Die Linien der Größenwahl enden an der Karte.

### 13. Dezember 2026 – Fehlerbehebungen

**Neu**
- **Produktfotos auf weißem Grund freistellen** (Theme-Einstellungen › Produktkarten): Das Weiß Ihrer Packshots nimmt
  die Farbe des Abschnitts an, die Fotos füllen ihr Bildfeld ohne Rand – in Produktkarten, Produktzeilen („Häufig
  zusammen gekauft“, „Shop the look“) und in der Liste der Markierungen. Nur für Fotos auf weißem Grund; Szenen und
  farbige Fotos würden eingefärbt. Standard: aus.

**Behoben**
- **Schilder an Produktkarten** stehen bei runden Ecken etwas eingerückt und werden nicht mehr von der Rundung
  angeschnitten.
- **Produktzeilen am Handy:** Die Auswahl der Variante steht bei allen Produkten an derselben Stelle neben dem Namen.
- **Warenkorb:** „Gerade hinzugefügt“ ist deutlicher – gestrichelter Rahmen um die Zeile, das Schild mittig auf der
  unteren Linie. Beim Hinzufügen mehrerer Produkte auf einmal (Set, Routine, „Alle in den Warenkorb“) erscheint es nicht.

**Bitte prüfen**
- **Akkordeon:** Mehrere Einträge können jetzt gleichzeitig offen sein („Nur einer offen“ ist standardmäßig aus und in
  den mitgelieferten Vorlagen ausgeschaltet). Wollen Sie das alte Verhalten, schalten Sie im Block „Akkordeon“ „Nur
  einer offen“ ein – der angeklickte Eintrag springt dabei nicht mehr.

### 13. Dezember 2026 – Mehr Angaben für Suchmaschinen und KI-Assistenten, schnellerer Kaufbereich

- **Reichweite und Preis pro Einheit maschinenlesbar:** Die strukturierten Daten des Produkts nennen jetzt, wie lange eine Packung reicht, was sie pro Tag bzw. Portion kostet und welche Abo-Pläne es gibt. Suchmaschinen zeigen weiter den Einmalpreis.
- **Kollektionsseiten** beschreiben sich als Produktliste mit den gezeigten Produkten in der gezeigten Reihenfolge.
- **Produktvideos** erscheinen in den strukturierten Daten (bis zu drei je Produkt).
- **Beschreibung in Suchergebnissen:** Produkte und Kollektionen ohne eigene Beschreibung bekommen einen Satz aus ihren Daten statt der allgemeinen Shop-Beschreibung. Eigene Beschreibungen bleiben unverändert.
- **Ladezeit:** Auf Produkt- und Kollektionsseiten lädt das Stylesheet für Titel, Preis und Kaufknopf vorrangig; Stylesheets und Skripte für Inhalte weiter unten warten.

Nichts davon ändert das Aussehen des Shops. Es gibt keine neuen Einstellungen.

### 12. Dezember 2026 – Einstellungen geprüft: zusammengelegt, ergänzt, aufgeräumt

Wir haben die Einstellungen aller Blöcke und Abschnitte durchgesehen. Mehrere Schalter sind zu je einem Feld geworden,
Felder ohne Wirkung blendet der Editor aus, und es gibt neue Möglichkeiten für Layout, Karten und Kopfzeile. Die
mitgelieferten Vorlagen sehen aus wie bisher, und jeder neue Standardwert entspricht dem bisherigen Aussehen. Haben
Sie eine der folgenden Einstellungen in Ihrem Shop verändert, prüfen Sie bitte die Punkte unter „Bitte prüfen“.

**Bitte prüfen**
- **Ausrichtung von Überschrift, Text, Countdown und Zähler-Leiste:** „Ausrichtung der Gruppe übernehmen“ entfällt.
  **„Ausrichtung“** hat dafür den neuen Wert **„Wie die Gruppe“** (Standard). Blöcke, an denen Sie die Ausrichtung
  einmal geändert und wieder auf „Links“ gestellt hatten, stehen jetzt fest links und folgen der Gruppe nicht mehr:
  Wählen Sie dort „Wie die Gruppe“. Ebenso Blöcke **in einer Gruppe** mit eigener Ausrichtung „Mitte“ oder „Rechts“:
  Bisher folgten sie mit dem Haken (Standard) der Gruppe, jetzt stehen sie fest mittig bzw. rechts – wählen Sie „Wie
  die Gruppe“, wenn sie der Gruppe folgen sollen. Außerhalb einer Gruppe ändert sich nichts. (Ergänzt am 14.12.)
- **Fußzeile, Spaltenüberschriften:** „Schrift“, „Größe“, „Fett“ und „Versalien“ sind ein Feld **„Stil“**:
  „Etikett“ (Standard, wie bisher), „Überschrift“ oder „Schlicht“. Die Farbe bleibt ein eigenes Feld. Hatten Sie
  Schrift, Größe, Fett oder Versalien geändert, zeigt die Fußzeile wieder „Etikett“ – auch wenn Ihre Wahl genau
  „Überschrift“ entsprach: Wählen Sie den Stil neu.
- **Abschnitt → Akzent, Stärke:** „Intensität“, „Größe“ und „Deckkraft“ sind ein Feld **„Stärke“**: „Dezent“, „Mittel“
  (Standard, wie bisher) oder „Kräftig“. Abschnitte mit verstellten Reglern zeigen „Mittel“: Wählen Sie die Stärke
  neu.
- **Abschnitt → Akzent, Animation:** „Animieren“ und „Art der Animation“ sind ein Feld **„Animation“**: „Keine“
  (Standard), „Einblenden“, „Parallax“ oder „Bewegung der Elemente“. Abschnitte, an denen Sie „Animieren“ ein- oder
  ausgeschaltet hatten: Wählen Sie die Animation einmal neu.
- **Logo:** „Logo-Größe nach“, „Logo-Breite“ und „Logo-Größe beim Kleben“ entfallen. Das Logo richtet sich immer nach
  der Höhe. Stand „Logo-Größe nach“ auf „Breite (bisher)“, gelten jetzt die Höhen 32 px (Desktop) und 28 px (Handy und
  beim Kleben): Stellen Sie „Logo-Höhe Desktop“, „Logo-Höhe Handy“ und „Logo-Höhe beim Kleben“ ein.
- **Hervorhebung im Untermenü:** Die Hervorhebung legen Sie nur noch als Block **„Hervorhebung“** im Block „Menü“ an.
  Hatten Sie Inhalt, Produkt, Kollektion, Bild, Titel, Link, Dachzeile oder „Nur bei diesen Menüpunkten“ direkt im
  Block „Menü“ eingetragen, legen Sie dafür einen Block „Hervorhebung“ an (je Menüpunkt einen). Neu ist auch die
  Bedeutung eines Blocks ohne Eintrag bei „Menüpunkt“: Er gilt für alle Untermenüs ohne eigene Hervorhebung; bisher
  erschien er im Shop nicht. Im Block „Menü“ bleibt nur „Position“. Das gilt auch für die **mitgelieferte Kopfzeile**
  bis zu diesem Update: Ihr Produkt mit „Neu im Sortiment“ stand direkt im Block „Menü“ und fehlt nach dem Update,
  bis Sie einen Block „Hervorhebung“ anlegen. (Ergänzt am 14.12.)
- **Kennzahlen auf Karten:** „Kennzahlen anzeigen (Portion, Portionen)“ steht jetzt einmal unter Theme-Einstellungen →
  „Produktdaten“ und gilt für Kollektion, „Produkte aus Kollektion“ und Suche gemeinsam. Standard aus. Hatten Sie die
  Kennzahlen an einer Liste eingeschaltet oder das Feld nie angefasst, fehlt die Zeile jetzt: Schalten Sie sie in den
  Theme-Einstellungen ein. Je Liste getrennt geht es nur noch über „Karten-Detail“.
- **Produktlisten, Karten-Detail:** Ein Feld **„Karten-Detail“** ersetzt „Profil-Skalen zeigen“, „Grundpreis zeigen“,
  „Häkchen ‚Vergleichen‘ zeigen“ und „Reichweiten-Strich zeigen“: „Wie Theme-Einstellungen“ (Standard), „Kompakt“
  (ohne Profil-Skalen, „Vergleichen“ und Kennzahlen) oder „Minimal“ (nur Bild, Titel, Preis und Grundpreis). Gilt für „Kollektion: Produktliste“,
  „Produkte aus Kollektion“, „Suche: Ergebnisse“, „Produktfinder“, „Inhaltsstoff: Produkte“, „Zuletzt angesehen“ und
  „Produktempfehlungen“. Listen, an denen Sie einen der vier Schalter ausgeschaltet hatten, zeigen die Karte wieder
  vollständig: Wählen Sie dort „Kompakt“ oder „Minimal“. Der Grundpreis bleibt in jeder Stufe sichtbar (Pflichtangabe
  nach der Preisangabenverordnung), auch wo er bisher abgeschaltet war.
- **Kachel-Hintergrund:** Das Feld steht jetzt einmal am Block statt an jeder Kachel: „Vorteilsliste (USPs)“,
  „Zähler-Leiste“, „Zeitleiste“, „Routine mit Produkten“, „Inhaltsstoffe: Im Fokus“ und „Video-Reels“. Hatten Sie an
  einzelnen Kacheln einen Hintergrund gewählt, wählen Sie ihn am Block neu; er gilt dann für alle Kacheln. „Icon mit
  Text“ behält sein eigenes Feld.
- **Kollektion: Kopfbereich:** „Kollektionsbild anzeigen“ und „Bildquelle“ sind ein Feld **„Bild“**: „Kein Bild“,
  „Kollektionsbild (sonst eigenes Bild)“ (Standard) oder „Immer eigenes Bild“. **Auch die mitgelieferte Vorlage
  „Kollektion“ hatte das Bild aus:** Nach dem Update zeigen Kollektionsseiten mit Bild dieses Bild über der
  Produktliste. Soll es bleiben wie bisher, wählen Sie in der Vorlage „Kollektion“ (und in eigenen Vorlagen, in denen
  Sie es ausgeschaltet hatten) „Kein Bild“. (Berichtigt am 14.12.)
- **Produktfinder:** „Vertikale Ausrichtung“ je Antwort entfällt. Dafür steht **„Ausrichtung der Antworten
  (vertikal)“** einmal an der Frage und gilt für alle ihre Antworten. Abweichende Werte stellen Sie an der Frage neu
  ein.
- **Vorbestellung:** Das Feld „Metafeld: voraussichtlicher Versand (Vorbestellung)“ im Block „Kauf-Buttons“ entfällt.
  Das Metafeld steht nur noch unter Theme-Einstellungen → „Produktdaten“ (Standard `custom.preorder_date`) und gilt
  für Produktseite und Schnellansicht. Hatten Sie im Block ein anderes Metafeld eingetragen, tragen Sie es dort ein.
- **Neue Standards:** „Immer nur ein Eintrag offen“ ist in „Aufklappbare Inhalte“ an (am 13.12. zurückgenommen: Standard
  wieder aus). Standortnamen der Standortliste
  sind Überschriften der Ebene 2 statt 3. Blöcke, an denen Sie diese Felder nie angefasst haben, folgen dem neuen
  Standard.

**Neu**
- **Produktreihen am Handy als Wischreihe:** „Darstellung am Handy“ an „Produkte aus Kollektion“,
  „Produktempfehlungen“ und „Zuletzt angesehen“. „Wischreihe“ zeigt unter 750 px Breite eine Zeile zum seitlichen
  Wischen; die nächste Karte ist angeschnitten. Startseiten mit mehreren Produktreihen werden am Handy deutlich
  kürzer. „Spalten auf kleinen Bildschirmen“ erscheint nur bei „Raster“.
- **Anordnung der Kopfzeile:** „Anordnung“ am Abschnitt „Kopfzeile“: „Logo links, Menü daneben“ (Standard), „Logo
  links, Menü mittig“ oder „Menü links, Logo mittig“. Gilt ab 990 px Breite. „Menü links, Logo mittig“ passt zu kurzen
  Menüs (etwa vier Punkte); längere Menüs stehen dort in zwei Zeilen.
- **Produktseite:** **„Aufteilung Bild / Inhalt“** am Abschnitt „Produkt“ (50 / 50 bis 67 / 33), wie beim Block
  „Hervorgehobenes Produkt“. **„Position der Medien“** an beiden: „Rechts“ tauscht Galerie und Kaufbereich; die
  gewählte Aufteilung bleibt. Am Handy stehen die Medien weiter oben.
- **Mengenstaffel:** **„Vorausgewählte Stufe“** (kleinste, zweite oder größte Stufe); Menge und Summe im Kaufknopf
  folgen beim Laden der Seite. **„Metafeld: Stufen je Produkt“** nimmt ein Produkt-Metafeld (Text oder Liste von
  Texten) im selben Format wie „Stufen“; Produkte ohne das Metafeld behalten die Stufen des Blocks.
- **Aufklapper-Symbol:** Theme-Einstellungen → „Stil“ → „Aufklapper-Symbol“: „Plus / Minus“ (Standard) oder „Pfeil“.
  Gilt für Akkordeon, FAQ, die Aufklapper der Produktseite, die Filter und die Zusatzfelder im Warenkorb.
- **Bildformat der Produktkarten:** Theme-Einstellungen → „Produktdaten“ → „Produktkarten“: **„Bildformat“** und
  **„Bildanpassung“** gelten für alle Produktlisten ohne eigenes Feld: Suche, Empfehlungen, „Zuletzt angesehen“,
  „Inhaltsstoff: Produkte“ und Produktfinder. „Kollektion: Produktliste“ und „Produkte aus Kollektion“ behalten ihre
  eigenen Felder.
- **Spalten:** **„Aufteilung“** bei zwei Spalten (33 / 67, 40 / 60, 60 / 40, 67 / 33) und **„Vertikale Ausrichtung“**
  (gleiche Höhe, oben, Mitte, unten).
- **Abschnitt und Gruppe:** **„Sichtbarkeit“**: überall, nur Desktop und Tablet (ab 750 px) oder nur Handy. Der Inhalt
  wird nur ausgeblendet und lädt trotzdem. Im Theme-Editor bleibt er sichtbar, mit einem Hinweis.
- **Kollektion und Suche:** **„Breite“** am Abschnitt: Seitenbreite oder volle Breite. Der Seitenrand bleibt.
- **Kollektionsliste:** **„Spalten auf kleinen Bildschirmen“** (1 oder 2).
- **Blogbeiträge:** **„Bild-Seitenverhältnis“** (3 : 2, 1 : 1, 4 : 5, 16 : 9).
- **Button:** **„Breite“**: nach Text oder volle Breite der Spalte bzw. Gruppe.

**Geändert**
- **Weniger Felder:** Felder, die gerade nichts bewirken, blendet der Editor aus – z. B. die Felder des Mega-Menüs bei
  „Liste wie Auswahlfelder“, „Aufklappbar“ im Metafeld-Inhalt ohne Überschrift oder „Variantenwahl auf der Karte“ bei
  „Minimal“. Ausgeblendete Felder behalten ihren Wert.
- **Reihenfolge:** In vielen Blöcken stehen zusammengehörige Felder jetzt beieinander, z. B. „Darstellung (Desktop)“
  im Block „Menü“ direkt unter dem Menü.
- **Umbenannt:** In der Kopfzeile heißen die Farbwähler zu „Hintergrund beim Kleben“ und „Text beim Kleben“ jetzt
  „Eigene Hintergrundfarbe“ und „Eigene Textfarbe“. Im Produkttitel heißt „Position der Marke“ jetzt „Position der
  Etikett-Zeile“. Das Metafeld der Vorbestellung in den Theme-Einstellungen heißt „Metafeld: voraussichtlicher Versand
  (Vorbestellung)“; der Wert bleibt.

**Behoben**
- **Durchblick:** „Sofort laden (Abschnitt ganz oben)“ wirkt nur noch mit Bild oder Video, nicht bei Farbe oder
  Muster.
- **Countdown:** Der Text nach Ablauf erscheint nur bei einmaligem Ablauf.
- **Variantenauswahl:** „Kacheln ohne Rahmen“ wirkt nicht mehr im Stil „Zeilen“.
- **Mengenstaffel:** Die Überschrift kann hervorgehobene Wörter enthalten (`[[Wort]]`).
- **Eigenes Liquid:** Die Sprungmarke wird wie in allen Abschnitten bereinigt.

### 8. Dezember 2026 – Entscheidungen vor dem Release

**Neu**
- **Bild am Handy:** Im Durchblick und in „Bild mit Text“ können Sie ein eigenes Bild für Handys wählen, z. B. ein
  Hochformat. Am Handy lädt nur dieses Bild, am Desktop nur das bisherige. Bleibt das Feld leer, ändert sich nichts.

**Behoben**
- **Zeilenpreis im Warenkorb:** Nach einem Mengenwechsel rollt der Zeilenpreis wieder so schnell wie die übrigen
  Preise.

**Geändert**
- **Gratisproben:** Auf der Produktseite einer Probe (0 €, Produkt in der Proben-Kollektion) gibt es kein Mengenfeld
  mehr; der Knopf legt eine Probe in den Warenkorb.
- **Brotkrumen:** Ohne Metafeld und ohne Kollektion in der Adresse zeigt die Brotkrume die Kollektion mit dem
  alphabetisch ersten Handle (Kollektionen mit Bild zuerst), nicht mehr die erste nach Titel. Sie ist damit in jeder
  Sprache gleich. **Bitte prüfen:** Soll eine bestimmte Kollektion erscheinen, setzen Sie das Metafeld
  „Eltern-Kollektion“.

### 7. Dezember 2026 – Funktionstest

**Behoben**
- **Galerie ohne JavaScript:** Mit „Vorschaubilder links“ war das Produktbild ohne JavaScript am Desktop winzig. Es
  steht jetzt so groß da wie mit JavaScript.
- **Lange Kollektionsnamen:** In der Darstellung „Kollektionen in der Überschrift“ brechen lange Namen um, statt die
  Seite seitlich verschiebbar zu machen.
- **Sortierung:** Das Sortierfeld zeigt die Sortierung, nach der die Kollektion wirklich sortiert ist.
- **Bewertungen für Suchmaschinen:** Sterne stehen nur noch in den strukturierten Daten, wenn die Produktseite sie auch
  zeigt (Titel mit Bewertung oder Block „Bewertung“). So verlangt es Google.
- **Shopname und Preis für Suchmaschinen:** Ein „&“ im Shopnamen steht richtig in den strukturierten Daten; beim Teilen
  einer Produktseite zeigen Vorschauen den Preis der gezeigten Variante.

- **Abo-Produkte mit Varianten ohne Abo:** Bietet die gewählte Variante kein Abo an, fehlt der Block „Kaufoption“ mit
  nur „Einmalkauf“ und doppeltem Preis. Verlangt das Produkt ein Abo und die Variante hat keines, ist sie als „Nicht
  verfügbar“ gekennzeichnet.
- **Gratisproben:** Bei Preis 0 erscheint kein „Jetzt kaufen“ mehr, das an der Schwelle der Probe vorbeiging.
- **Theme Editor:** Ankündigungsleiste, Produktfinder und Popup reagieren nach dem Verschieben von Abschnitten und auf
  die Auswahl von Blöcken wie erwartet; die Sprachwahl in der Ankündigungsleiste erscheint nur einmal.
- **Lange Texte:** Lange Variantenwerte und Packungsgrößen (Produktseite, Produktkarte, „Häufig zusammen gekauft“)
  brechen um, statt gekürzt zu werden oder die Seite am Handy zu verbreitern. Auf Seiten in Arabisch, Hebräisch,
  Persisch und Urdu stehen Zahl und Einheit sowie Preise in der richtigen Reihenfolge.
- **Suche:** Findet sie nur ausgeblendete Gratisproben, erscheint der Hinweis „keine Treffer“ mit Vorschlägen.
- **Ohne JavaScript:** Reels zeigen ihr Standbild statt einer dunklen Fläche. Knöpfe, die ohne JavaScript nichts tun
  (Menge −/+, Auswahllisten in „Routine“ und „Häufig zusammen gekauft“), sind dann ausgeblendet.
- **Kaufleiste am Handy bei ausverkauften Produkten:** führt zum Formular „Benachrichtigen“, statt einen gesperrten
  Knopf zu zeigen. Ohne dieses Formular erscheint sie nicht.

**Bitte prüfen**
- **E-Mail-Adresse für Suchmaschinen:** Ohne Eintrag in Theme-Einstellungen › Strukturierte Daten › „E-Mail für
  Kundenanfragen“ steht keine E-Mail-Adresse mehr in den Daten für Suchmaschinen (bisher die E-Mail-Adresse des Shops,
  oft eine private). Tragen Sie die gewünschte Adresse dort ein, wenn sie erscheinen soll.

### 7. Dezember 2026 – Ladezeit der Produktseite

**Verbessert**
- **„Abo vorauswählen“ ohne Nachladen:** Produktseite und „Hervorgehobenes Produkt“ kommen mit dem vorausgewählten Abo
  schon vom Server – Preis, Knopf und Kaufleiste zeigen gleich das Abo, die Seite lädt sich nicht mehr selbst nach. Ohne
  JavaScript landet damit ebenfalls das Abo im Warenkorb (vorher der Einmalkauf).
- **Galerie:** Das Bild der gewählten Variante steht in Chrome und Edge sofort im Bild, nicht erst, wenn das Skript der
  Galerie läuft. Das Hauptbild erscheint auf langsamer Leitung mehrere Sekunden früher.
- **Schriften:** Mit der Hervorhebung „Kursiv“ setzt der Füllstand „Röhre“ seinen Text im selben kursiven Schnitt
  wie die Hervorhebung. Der Shop lädt eine Schriftdatei weniger (bei Fraunces rund 95 kB).
- **Bewertungssterne:** kommen ohne eingebettete Grafiken aus, Aussehen gleich. Kollektionsseiten werden dadurch
  rund 30 kB kleiner. Wer eigenes CSS für die Sterne geschrieben hat, das sie als SVG anspricht, muss es anpassen.
- **Galerie:** Auf Handys mit AR steht der Knopf „In deinem Raum ansehen“ sofort da, der Inhalt darunter rückt nicht
  mehr nach. Den AR-Teil lädt Shopify erst, wenn der Knopf ins Bild kommt.

### 6. Dezember 2026 – Review und Sichtprüfung der drei Demo-Shops

**Behoben**
- **Produktgalerie:** „Raster“, „Untereinander“, „Mosaik“ und Vorschaubilder „Links“ oder „Rechts“ gelten am Desktop auch bei schmaler
  Seitenbreite (1200 px). Vorher blieb dort eine Wischleiste, von mehreren Medien war nur das erste zu sehen.
- **Produktkarte:** Bei freigestellten Produktbildern schien beim Überfahren das erste Bild unter dem zweiten durch.
  Die Linie unter dem Kartenbild steht wieder auf allen Karten, auch ohne Variantenwahl im Bild. In runden Stilen folgt der Kartenfuß
  den Ecken der Karte.
- **Kollektionen in der Überschrift bzw. als Chips:** Steht die Kollektion nicht im gewählten Menü, erscheint als
  Überschrift nur der Titel; als Chips erscheinen nur die Kollektionen des Menüs (vorher alle Menüpunkte).
- **Mengenfeld:** kein eigener Rahmen um die Zahl in runden Stilen.
- **Ankündigungsleiste:** kein angeschnittener Pfeil am Handy, wenn nur ein Text läuft.
- **Suche:** kein Strich neben dem Schließen-Knopf („aufgeklappt“); lange Platzhalter enden mit „…“; die Reichweite
  steht in allen Sprachen als ganzer Satz.
- **Newsletter:** Abstand zwischen Feld und Knopf in runden Stilen.
- **Mobiles Menü:** Kacheln mit Innenabstand um Titel und Text.
- **Produktseite:** Die Summe im Kaufknopf folgt dem Wechsel zwischen Einmalkauf und Abo, wenn eine Mengenstaffel
  gewählt ist.
- **Warenkorb:** Die Seite springt beim Laden nicht mehr zur Notiz.

**Geändert** (Entscheidungen nach der Sichtprüfung)
- **Warenkorb-Seitenleiste:** kompakter – „Entfernen“ steht rechts neben dem Produktnamen, die Zeilen haben weniger
  Innenabstand; jede Zeile ist je nach Inhalt 15–50 px niedriger. Beim Ändern der Menge bleibt die Zeile gleich hoch. „Abo ändern“
  bricht nicht mehr in zwei Zeilen um. Die Warenkorbseite ist unverändert.
- **Große Überschriften:** etwas mehr Zeilenhöhe (1,08 statt 1,0) in den Schaugrößen. Die Punkte über Ä, Ö und Ü
  stoßen in mehrzeiligen Überschriften nicht mehr an die Zeile darüber. Große Überschriften werden dadurch etwas höher.
- **Produktkarte:** Ein Badge bleibt immer einzeilig und lässt rechts etwas Bild frei. Auf schmalen Karten wird es
  enger und bei langem Text kleiner (bis 11 px); erst ein sehr langer Text endet mit „…“.
- **Suche „im Kopf“:** Das Suchfeld bleibt auch bei langem Menü, gefülltem Warenkorb und längeren Übersetzungen
  sichtbar und wird dafür schmaler (mindestens 128 px). Beim Hinzufügen zum Warenkorb springt die Kopfzeile nicht mehr.
  Menüpunkte im Stil „Fläche“ rücken dafür bei wenig Platz etwas enger.
- **Demo Milde:** Überschrift des Aufmachers eine Stufe kleiner, Textspalte breiter – beide Knöpfe sind im ersten
  Bildschirm.
- **Auswahllisten als Pille:** Bei runden Feldern (Stil Flakon) rücken Wert und Bezeichnung der Sortierung und der
  Land-/Sprachwahl um die Rundung ein; vorher wurde der Anfang des Werts abgeschnitten.
- **Suche „ausklappend“ und „im Kopf“:** Die Ergebniskarte rundet ihre Ecken wie der Stil und hat bei Karten im Stil
  „Kachel“ einen weichen Schatten. Im Stil Etikett bleibt sie eckig mit versetztem Schatten.
- **Bild mit Markierungen:** Die Einträge der Liste haben seitlich Abstand; die Nummer stößt nicht mehr an den Rahmen
  des gezeigten Eintrags. Der Rahmen rundet wie der Stil.
- **Suche „ausklappend“:** Menüpunkte, die das ausgeklappte Feld überdeckt, sind ganz verborgen statt angeschnitten.
  Vorschläge, Kollektionen und Seiten haben am Desktop eine Überschrift wie am Handy. Pfeil-ab geht die Treffer in
  der sichtbaren Reihenfolge durch; ein Escape schließt die Ergebnisse und klappt das Feld ein.
- **Suchseite:** Ohne Treffer gibt es keine Sortierung mehr; unter den Reitern steht nur noch eine Linie. Tipp: Die
  Chips unter „Keine Treffer“ zeigen sonst alle Produktarten des Shops (auch „Gift card“) – im Block
  „Suche: Ergebnisse“ unter „Vorschläge ohne Treffer (Menü)“ ein eigenes Menü wählen.
- **Warenkorb:** Der Pfeil hinter „Im Abo … sparen“ bricht nicht mehr allein in die nächste Zeile. Bei den
  Gratisproben stehen die Knöpfe einer Reihe auf einer Linie, und „10 g“ bleibt zusammen. Der erreichte
  Fortschrittsbalken hat an den runden Enden keine kleinen Kanten mehr.
- **Schnellansicht:** Das Mengenfeld hat „−“ und „+“ wie auf der Produktseite.
- **Produktseite:** In „Routine mit Produkten“ und „Set-Inhalt (Bundle)“ steht der Preis jetzt hervorgehoben, mit
  Grundpreis darunter wie bei „Häufig zusammen gekauft“; in der Routine rollt der Grundpreis beim Wechsel der Größe mit. Im Set-Baukasten mit zwei Spalten
  steht die Nachbarspalte oben und bleibt beim Scrollen sichtbar. Die Überschrift von „Inhaltsstoffe: Im Fokus“ lässt
  neben einer höheren Spalte keine Lücke mehr. Die Linie unter Reitern endet bündig mit dem Inhalt. Der Zähler der
  Galerie steht bei Videos über der Bedienleiste.
- **Bewegung:** Filtergruppen, die Planauswahl im Warenkorb, Geschenkoptionen, Wunschtermin und Notiz klappen so weich auf
  wie die anderen Aufklapper. Die Bewertungssterne füllen sich schneller (höchstens 240 ms).
- **Milde (Flakon):** Unter der Brotkrume der Produktseite steht derselbe Abstand wie in den anderen Stilen; ein
  Akkordeon direkt unter Produktangaben hat keine doppelte Linie mehr. Für eigene Shops: Abschnitt „Produkt“,
  „Abstand oben und unten“ auf „Klein“ stellen.
- **Silbentrennung:** Aktionskacheln und große Überschriften trennen ein Wort nur noch, wenn es allein nicht in die
  Zeile passt. Tabellenköpfe trennen erst lange Wörter und lassen mindestens vier Buchstaben je Teil.
- **Packungsgrößen:** In „Routine mit Produkten“ steht die Auswahl unter Bild und Name über die ganze Breite. In
  Produktkarten brechen lange Werte („Flasche 300 ml“) um statt mit „…“ zu enden. In „Häufig zusammen gekauft“ steht
  die Auswahlliste am Handy unter dem Bild.
- **Zahl und Einheit:** „70–80 °C“, „2 g / 250 ml“ im Block „Anwendung“, das Datum „22. Dez.“ in den Kennzahlen und
  Variantennamen wie „300 ml“ brechen nicht mehr zwischen Zahl und Einheit um. Hat ein Produkt nur einen Wert, ist der
  Chip so breit wie sein Text.
- **Fußzeile:** Die Zahlungssymbole verteilen sich gleichmäßig auf die Reihen; keins steht allein in der letzten.
- **Produktraster:** Steht eine Aktionskachel in der Reihe, haben Karten ohne „Makes“-Zeile keine Lücke mehr. Im
  Kartenstil „Kachel“ steht der Preis bündig mit Titel und Linien, der Streichpreis hat etwas Abstand zum Preis.
- **Auswahl-Chips:** Am Handy 40 px hoch, gleich weit auseinander; der gewählte Chip ist nicht mehr fett.
- **Menü:** Im Mega-Menü steht die Produktanzahl am Ende eines umbrochenen Titels. Im Handy-Menü entfällt „Alle
  anzeigen“, wenn ein Unterpunkt dieselbe Seite öffnet; die Tab-Taste erreicht das Menü vor dem Logo.
- **Blog:** Zwischen Blogname und Datum steht ein Trenner; die Linien unter den Beitragskarten stehen auf einer Höhe.
  Die Vorzeile über dem Blogtitel entfällt, wenn sie dasselbe sagt.
- **Inhaltsstoffe:** Eine einzelne letzte Karte steht am Handy über die ganze Breite.

### 5. Dezember 2026 – Firefox 115

**Behoben**
- In Firefox 115 (ESR) fehlte am Desktop der Schließen-Knopf der Suchfläche, die Bewertung über dem Namen lag über dem
  Produktnamen, und „Unterschiede hervorheben“ im Produktvergleich, die Namen in der Schnellbestellung und das Ländermenü
  am Handy waren ohne ihre Gestaltung. Alles wieder wie in den anderen Browsern.

### 5. Dezember 2026 – Schild im Warenkorb, Überschriften, Seitenübergang

**Behoben** (nur mit einer Handschrift, außer beim Seitenübergang)
- **Schild „Gerade hinzugefügt“** steht nur noch am zuletzt hinzugefügten Artikel. Vorher trugen es mit „Hinweis“ als
  Warenkorb-Art, auf der Warenkorbseite und nach einem weiteren Artikel aus der offenen Seitenleiste alle zuvor
  hinzugefügten Artikel. Legt die Kundin bei offener Seitenleiste denselben Artikel noch einmal in den Warenkorb, erscheint
  das Schild wieder mit seiner Bewegung.
- **Überschriften:** Unterlängen (g, p, y, j) werden beim Aufbau nicht mehr bis zum Schluss abgeschnitten und springen
  am Ende nicht mehr nach; sie stehen, sobald ihre Zeile angekommen ist. Sichtbar vor allem mit „Wie eingegeben“ als
  Schreibweise und in Fraunces oder Jost.
- **Seitenübergang „Aufsteigen“ und „Seitlich schieben“:** Das „Animationstempo“ wirkt jetzt auch auf das Produktbild,
  das von der Karte in die Galerie wandert (vorher lief es immer gleich schnell).

### 4. Dezember 2026 – Animationstempo, schnelle Rückmeldungen

**Neu**
- **„Animationstempo“** (Theme-Einstellungen › Animation): „Langsam“, „Mittel“ oder „Schnell“ für alles, was beim
  Scrollen erscheint, und den Seitenübergang. „Mittel“ ist das bisherige Tempo und der Standard – Ihr Shop sieht nach dem
  Update aus wie vorher. „Schnell“ braucht etwa halb so lange, „Langsam“ etwa anderthalbmal so lange.

**Geändert** (nur mit einer Handschrift; „Standard (wie bisher)“ bleibt bis auf das Animationstempo unverändert)
- **Rückmeldungen wieder so schnell wie vor der Verdopplung,** unabhängig vom Animationstempo: Bestätigung im Kaufknopf,
  Warenkorb-Zähler, rollende Preise beim Wechsel von Plan, Größe oder Menge, Lieferangaben, Füllbalken beim Wechsel,
  Mengenstaffel, Kaufleiste und „Nach oben“, Reiter, Karussell, Rechner sowie Fehler und Erfolg in Kontaktformular und
  Newsletter.
- **„In den Warenkorb“:** Der Knopf wird beim Warten nicht mehr grau, ein kleiner Balken zeigt, dass der Shop arbeitet.
  Die Seitenleiste zeigt den Artikel sofort (die Zeilen bauen sich nicht mehr nacheinander auf), die Zwischensumme rollt
  sofort.
- **Sterne** erscheinen zusammen mit der Zahl und füllen sich gleich danach in einem Zug (vorher stand die Zahl kurz neben
  leeren oder halb gefüllten Sternen).
- **Keine Animation dauert länger als 4 Sekunden** vom Erscheinen bis zum fertigen Zustand.

**Behoben** (nur mit einer Handschrift)
- Rahmen der Etikett-Tafel und Schilder im Regal waren erst Sekunden nach dem Ende der Bewegung vollständig.
- Mehrzeilige Überschriften lagen beim Aufbau kurz über dem Inhalt darunter (z. B. dem Füllbalken der Zeitleiste); in
  Safari sprangen Überschriften außerhalb der Abschnitte beim Aufbau in der Höhe.
- Warenkorb: Nach einer Mengenänderung rückte die Zeile (das Schild „Gerade hinzugefügt“ verschwand, ab zwei Stück kam
  „je …“ dazu, in Safari sprang die Zeile am Ende des Rollens). Das Schild bleibt, solange die Seitenleiste offen ist; „je
  …“ steht jetzt rechts neben „Entfernen“.

### 3. Dezember 2026 – Kleine Texte, Marken am Füllbalken, rechts nach links

**Behoben**
- **Marken unter dem Füllbalken** ragen nicht mehr über den Balken hinaus (z. B. „Tag 21: nächster Beutel“ bei 84 % am Handy). Eine Marke steht jetzt anteilig an ihrer Stelle: am Anfang linksbündig, in der Mitte mittig, am Ende rechtsbündig.
- **Rundung „20“ (Stil Flakon):** Preisschilder im Regal, Bildkacheln der Größenwahl und die Felder des Verbrauchsrechners schneiden keinen Text mehr an. Schilder und Bildkacheln runden dafür wie Karten statt als Pille, die Felder rücken ihren Text etwas weiter ein.
- **Kennzahlen:** Bezeichnungen brechen nur noch zwischen Wörtern um, nicht mitten im Wort („APPLICATIO / N“). In schmalen Zellen am Handy steht die Bezeichnung dafür etwas kleiner (nicht unter 11 px).
- **Verbrauchsrechner:** Passt die Bezeichnung des Zahlenfelds („Anzahl Tagesdosen“) nicht neben die Auswahl des Zeitraums, stehen die beiden Felder untereinander, statt die Bezeichnung zu kürzen.
- **„Häufig zusammen gekauft“:** Der Name des angesehenen Produkts steht ganz da; „Dieser Artikel“ steht jetzt neben der Variante statt vor dem Namen.
- Mit einer Handschrift der Bewegung: Rollende Preise stehen in Sprachen mit Schreibrichtung rechts nach links in der richtigen Reihenfolge, und nach einem Klick auf eine Sprungmarke erscheinen die weiter unten liegenden Abschnitte wieder mit ihrer Bewegung.

**Geändert**
- **Fixierte Kaufleiste am Handy:** Die Kaufart („90 Kapseln · Alle 30 Tage · 10 % Rabatt“) steht jetzt über die ganze Breite der Leiste, Preis und Knopf darunter. Bisher stand sie gekürzt neben dem Knopf („90 KAPSELN · ALLE 30…“). Die Leiste wird dadurch etwa 15 px höher. Am Desktop bleibt sie unverändert.

### 3. Dezember 2026 – Kompakte Produktkarte zeigt den Abo-Preis

**Geändert**
- **Produktkarten ohne Variantenwahl** (Schalter „Variantenwahl auf der Karte“ des Abschnitts aus oder Theme-Einstellung „Varianten auf der Karte wählen“ aus) bei Produkten mit mehreren Varianten: Ist „Abo vorauswählen“ an oder gibt es das Produkt nur im Abo, zeigt die Karte jetzt den Abo-Preis (Einmalpreis durchgestrichen, Grundpreis und Preis pro Tag bzw. Portion zum Abo-Preis) – denselben Betrag, den die Schnellansicht nach „In den Warenkorb“ zeigt. Bisher stand auf der Karte der Einmalpreis (z. B. 10,90 €), in der Schnellansicht dann das vorausgewählte Abo zu 9,27 €. Der Knopf heißt weiter „In den Warenkorb“, weil er nur die Schnellansicht öffnet. Karten mit „ab …“-Preis bleiben unverändert. Bisheriges Aussehen: „Abo vorauswählen“ ausschalten (Theme-Einstellungen › Produktdaten oder Metafeld des Produkts); dann zeigen Karte und Schnellansicht den Einmalpreis.

### 3. Dezember 2026 – Rollende Preise und Kaufformular

**Behoben**
- Rollende Preise zeigten mit einer Handschrift kurz falsche Zeichen: ein doppeltes Währungszeichen („€€8.42“), wenn ein Preis eine Stelle dazubekommt, und auf Produktkarten mit Größenwahl Buchstaben statt des Preises. Auch wenn der Shop während des Rollens noch einmal antwortet, rollt der Preis jetzt sauber auf den neuen Betrag.
- Beim Wechsel des Plans brach die rollende Zahl im Kaufknopf nach einem Bruchteil einer Sekunde ab und sprang auf den neuen Preis, weil das Kaufformular bei jeder Antwort des Shops neu aufgebaut wurde. Es bleibt jetzt stehen, nur Geändertes wird nachgeführt.
- Wer direkt nach dem Wechsel von Plan oder Größe die Menge erhöhte, eine Stufe der Mengenstaffel wählte oder den Empfänger eines Gutscheins eintrug, verlor diese Eingabe, sobald der Shop antwortete (im Warenkorb landete dann die alte Menge). Die Eingaben bleiben jetzt erhalten.

### 3. Dezember 2026 – Überfahren und Schließen wieder schnell, Korrekturen

**Geändert** (nur mit einer Handschrift; „Standard (wie bisher)“ bleibt unverändert)
- **Überfahren, Schließen und Laden laufen wieder so schnell wie vor der Verdopplung:** Karten beim Überfahren und die Hover-Fläche der Knöpfe („Ruhig“ 384 ms statt 768 ms, „Weich“ 510 ms statt 1020 ms, Knöpfe bei „Schnitt“ 180 ms), das Schließen von Newsletter-Popup, Altersabfrage, Info-Popup, Schnellansicht und Land/Sprache („Schnitt“ 261 ms, „Ruhig“ 420 ms, „Weich“ 520 ms) und der Ladebalken (ein Umlauf halb so lang). Sie antworten auf eine Eingabe und werden darum nicht verdoppelt. Das Öffnen der Dialoge und alle anderen Gesten bleiben doppelt so lang.

**Behoben** (nur mit einer Handschrift)
- Drucken: Überschriften, Absätze, Bilder und Videos weiter unten auf der Seite fehlten im Ausdruck, wenn man vorher nicht bis ans Ende gescrollt hatte.
- Überschriften außerhalb der Abschnitte (z. B. Produktseite, Blogbeitrag) wurden beim Erscheinen kurz durchsichtig; sie schieben jetzt nur aus der Kante, wie in den Abschnitten.
- Land- und Sprachwahl in älteren Browsern (Safari 16.4 bis 16.x, Firefox 115 bis 124): Die geöffnete Liste blieb bei „Ruhig“ und „Weich“ unsichtbar und saß bei „Schnitt“ zu hoch. Dort öffnet sie jetzt ohne Bewegung.
- „Mehr laden“ und Knöpfe der Schnellansicht mit „Hover und Buttons“: Wer während des Ladens mit der Maus darauf stand, konnte die Beschriftung nicht lesen (Schrift in der Farbe des Grunds). Der Knopf behält jetzt seine Hover-Farbe, der Ladebalken läuft darüber.

### 3. Dezember 2026 – Schnellkauf mit Abo in Markierungen, Reels und Vergleich

**Behoben**
- **Produkte nur im Abo:** Markierungen („Bild mit Markierungen“), Video-Reels und der Produktvergleich zeigen im Schnellkauf jetzt den Abo-Preis (Einmalpreis durchgestrichen) und den Knopf „Im Abo dazu“ – wie die Produktkarte. Bisher standen dort Einmalpreis und „In den Warenkorb“, im Warenkorb lag aber das Abo zum Abo-Preis (z. B. 24,90 € angezeigt, 22,41 € im Warenkorb). Im Produktvergleich folgen Grundpreis, Preis pro Tag bzw. Portion und das Etikett „Günstigster“ dem Abo-Preis. Produkte mit Einmalkauf und Produkte mit mehreren Varianten („Optionen wählen“) bleiben unverändert.

**Geändert**
- Vorlage „Kollektion mit Kollektionsbild im Kopf“ (`collection.featured`): Standard-Sortierung „Wie in der Kollektion festgelegt“ statt „Preis, niedrig nach hoch“. Die Vorlage leitet nach der Installation nicht mehr auf eine sortierte Adresse weiter (zusätzliche Seitenanfrage, für Suchmaschinen gesperrt). Eine andere Reihenfolge stellen Sie am besten an der Kollektion in der Verwaltung ein (Produkte › Kollektionen › Kollektion › Sortieren).

### 3. Dezember 2026 – Karten und Suche zeigen dieselbe Packung

**Behoben**
- **Reichweite auf der Karte passt zum Preis:** Zeigt eine Produktkarte den Abo-Preis einer Größe (Abo vorausgewählt), stehen Reichweite und Kennzahlen jetzt ebenfalls für diese Größe. Vorher kamen sie bei Produkten mit einer günstigeren Größe ohne Abo (z. B. Reisegröße) von dieser, etwa „12 Tage“ neben dem Preis der großen Flasche.
- **Suchvorschläge folgen „Preis auf der Karte“:** Steht die Einstellung auf „Vorausgewählte Variante“, zeigen Schnellsuche und Vorschläge im Kopf deren Preis und Grundpreis wie die Karten, nicht mehr „ab …“ der günstigsten Größe (z. B. einer Probe).
- Der Knopf „In den Warenkorb“ einer Karte ohne Größenwahl zeigt in schmalen Karten jetzt auch bei vorausgewähltem Abo die Kurzform („Dazu +“), wie die anderen Karten derselben Reihe.
- Startseite nach der Installation: Beispielbeträge stehen ohne Währungszeichen („0.00 a day“ statt „$0.00 a day“).

### 3. Dezember 2026 – Preise rollen überall

**Geändert** (nur mit einer Handschrift; „Standard (wie bisher)“ bleibt unverändert)
- **Jeder Preis, der sich ändert, rollt:** nicht mehr nur auf der Produktseite und im Warenkorb, sondern auch bei „Häufig zusammen gekauft“ (auch wenn Sie oben eine andere Größe wählen), in der Routine, im Bundle, in Schnellansicht und Schnellbestellung, auf Produktkarten mit Größenwahl, im Fortschritt bis zum Gratisversand und in den Rechnern. Alle Beträge eines Wechsels rollen gleichzeitig; neu erscheinende Preise stehen sofort da. Bei „Bewegung reduzieren“ und im Theme-Editor wechseln sie ohne Bewegung, Screenreader lesen wie bisher den echten Betrag.
- Behoben: „Häufig zusammen gekauft“ folgte einer anderen Größe im Produktformular nicht immer (Preis der eigenen Zeile und Summe blieben stehen).

### 3. Dezember 2026 – Kaufbereich klappt auf, Bewegung doppelt so lang

**Bitte prüfen** (nur mit einer Handschrift; „Standard (wie bisher)“ bleibt unverändert)
- **Alle Gesten der Handschrift dauern doppelt so lang** (vorläufig, die Abnahme steht noch aus): Abschnitte, Regal, Tafel, Füllbalken, rollende Zahlen (Etikett 560 ms statt 280 ms), Zeilenwechsel, Bestätigung im Kaufknopf, Dialoge, Kaufleiste, Bilder, Videos, Karten, Reiter, Karussell und Seitenübergang. Ein Abschnitt steht bei „Schnitt“ nach etwa 1,8 s statt 0,9 s. Das Überfahren von Karten und die Hover-Fläche der Knöpfe gehören zur Handschrift und dauern ebenfalls doppelt so lang; andere Hover-Effekte (Links, Felder), Fokus und Wartezeiten (Antwort des Shops, Senden einer Mengenänderung, wie lange „Hinzugefügt“ stehen bleibt) bleiben gleich. Eine Einstellung für die bisherige Länge gibt es nicht; „Intensität: Dezent“ kürzt um gut ein Siebtel, „Standard (wie bisher)“ schaltet die Handschrift ganz ab.

**Geändert**
- Mit einer Handschrift: Beim Wechsel zwischen Einmalkauf und Plan klappen Füllbalken und Hinweis zur Reichweite direkt nach dem Klick auf bzw. zu, statt zu springen. Steht der Kaufknopf am unteren Rand, rollt die Seite mit, damit er im Bild bleibt. Bei „Bewegung reduzieren“ wechselt der Bereich sofort.

**Behoben**
- Die Kaufleiste folgt dem Kaufknopf auch auf langsamen Geräten, während der Kaufbereich auf- oder zuklappt: Sie blieb dort manchmal über dem sichtbaren Knopf stehen oder erschien nicht, obwohl der Knopf das Bild verlassen hatte.

### 3. Dezember 2026 – Planwechsel sofort

**Geändert**
- **Ein anderer Plan wirkt sofort:** Preis im Kaufknopf, Preis und Kaufart in der fixierten Kaufleiste, Preisangabe, Füllbalken und Hinweis zur Reichweite zeigen den neuen Plan direkt nach dem Klick, ohne auf den Server zu warten. Der Abgleich mit dem Shop läuft danach im Hintergrund. Klickt man schnell mehrmals, gilt der letzte Klick.
- Die fixierte Kaufleiste bleibt beim Wechsel von Plan oder Größe stehen und fährt nicht neu herein.
- Kennzahlen springen nach einem Wechsel nicht mehr kurz in eine größere Schrift.
- Mit einer Handschrift: Der Füllbalken fährt ohne Zwischenstand auf den neuen Stand. Zahlen rollen gleichmäßiger und gut sichtbar (Etikett 280 ms), auch beim Wechsel von Plan zu Plan; sie starten, sobald die neue Angabe gezeichnet ist.

### 2. Dezember 2026 – Größen- und Planwechsel ohne Stocken

**Geändert** (in jeder Animations-Einstellung, auch „Standard (wie bisher)“)
- **Wechsel von Größe oder Plan auf der Produktseite stockt kaum noch:** Die neuen Preise und Angaben werden eingesetzt, ohne dass der Browser die ganze Seite mehrmals neu berechnen muss. Auf schwächeren Handys steht die Seite dabei deutlich kürzer still als vorher.
- Der Fokus bleibt auf der gewählten Größe bzw. dem gewählten Plan (dasselbe Bedienelement); die Ansage von Preis und Verfügbarkeit bleibt unverändert. Die fixierte Kaufleiste verschwindet beim Wechsel nicht mehr kurz.
- Ersetzt werden nur noch Angaben, die sich wirklich ändern; alles andere bleibt unberührt. Geöffnete Pflichtangaben bleiben beim Wechsel geöffnet, und mit einer Animations-Handschrift rollt auch der Preis in der sichtbaren Kaufleiste.

### 2. Dezember 2026 – Zahlen und Bilder ruhiger

**Geändert** (nur mit einer Handschrift; „Standard (wie bisher)“ bleibt unverändert)
- **Größen- und Planwechsel flüssiger:** Die rollenden Zahlen kosten kaum noch Rechenzeit, die Seite stockt beim Wechsel nicht mehr wegen der Bewegung. Alle Zahlen eines Wechsels rollen gleichzeitig und stehen nach spätestens einer halben Sekunde; Zahlen außerhalb des sichtbaren Bereichs stehen sofort. Kennzahlen behalten beim Rollen ihre Größe, der Kaufbereich seine Höhe.
- **Bilder ohne Nachfedern:** Bei „Schnitt“ wird das Bild einer Produktkarte (und einer Zeile in der Warenkorb-Seitenleiste) in einem Zug von unten aufgedeckt statt hineingestellt und abgefedert. Nachladende Bilder erscheinen bei „Schnitt“ in einem Zug statt in Stufen und nur dann mit Bewegung, wenn sie beim Laden im sichtbaren Bereich liegen. Dialoge und die Packungen im Regal setzen weiter kurz auf.

### 2. Dezember 2026 – Karten, Seitenwechsel, Reiter, Rechner, Karussell und Aufmacher

**Neu**
- Mit einer Handschrift und „Hover und Buttons“ **antworten Karten und Kacheln beim Überfahren** („Schnitt“ springt in den Versatz, „Ruhig“ und „Weich“ heben sich leicht); die Hover-Fläche der Buttons läuft je Handschrift ein, die Pfeile des Karussells geben beim Drücken nach. Siehe [Animation](08-animation.md#handschrift).
- **Seitenübergang je Handschrift:** harter Schnitt („Schnitt“), die neue Seite hebt sich an („Ruhig“) oder blendet leicht vergrößert ein („Weich“). Das Produktbild wandert weiter in die Galerie.
- **Reiter, Rechner und Karussell** bewegen sich je Handschrift: Die Linie wandert zum neuen Reiter, Ergebnisse der Rechner und die Seitenzahl des Karussells rollen, bei „Schnitt“ springt das Karussell hart und stellt die Folien hinein.
- **Das Regal im Aufmacher grüßt einmal je Besuch**, kurz nach dem Laden; nichts wird dafür versteckt.

**Bitte prüfen**
- Mit „Standard (wie bisher)“ ändert sich nichts. Mit einer Handschrift zählt bei „Seitenübergang“ nur noch „Kein Übergang“; die Art (Überblenden, Aufsteigen, Seitlich schieben) bestimmt die Handschrift. Im Stil Pumice ist „Hover und Buttons“ jetzt an (gilt für neue Installationen; Ihre gespeicherte Einstellung bleibt).

### 2. Dezember 2026 – Zustände in Bewegung

**Neu**
- **Laden als Balken**, wenn eine Handschrift gewählt ist: Filtern, Sortieren, Blättern, „Mehr laden“, Schnellansicht, Produktfinder, Empfehlungen und Warenkorb zeigen einen Balken am oberen Rand; der Bereich bleibt lesbar (vorher wurde er blasser). Siehe [Animation](08-animation.md#handschrift).
- **Bilder, Dialoge, Videos, Kaufleiste, „Nach oben“ und Ankündigungsleiste** bewegen sich je Handschrift: Platzhalter weicht beim Laden, eine Geste für Öffnen und Schließen aller Dialoge, Übergang vom Standbild ins Video, Erscheinen und Verschwinden der Leisten, Meldungen wechseln als Zeile.

**Bitte prüfen**
- Mit „Standard (wie bisher)“ ändert sich nichts. Empfehlungen und Empfehlungen im Warenkorb melden ihr Nachladen jetzt Screenreadern als „wird geladen“ (aria-busy); sichtbar ist das nur mit einer Handschrift.

### 2. Dezember 2026 – Zahlen in Bewegung

**Neu**
- **Zahlen rollen**, wenn eine Handschrift gewählt ist: Preis, Grundpreis, Reichweite und Preis pro Tag beim Wechsel von Größe oder Kaufart, Summen der Mengenstaffel, Zwischensumme und Zeilenpreis im Warenkorb, der Countdown und die Zahl im Mengenfeld. Lieferdatum, Abholung und Bestand wechseln als Zeile, die gewählte Stufe der Mengenstaffel rastet ein. Siehe [Animation](08-animation.md#handschrift).
- **Mengenfeld zeigt seine Grenzen** (in jeder Handschrift): An der kleinsten Menge ist „−“ gesperrt, an der größten „+“. Im Warenkorb bleibt „−“ frei (entfernt den Artikel).

**Bitte prüfen**
- Mit einer Handschrift lädt der Wechsel der Größe ohne Überblendung der Seite (die Zahlen bewegen sich selbst). Mit „Standard (wie bisher)“ bleibt das unverändert; nur die Sperre im Mengenfeld kommt dort dazu.

### 2. Dezember 2026 – Rückmeldung beim Kaufen

**Neu**
- **Der Kaufknopf bestätigt selbst**, wenn eine Handschrift gewählt ist: Auf der Produktkarte, der Produktseite und in der Kaufleiste zeigt er nach dem Hinzufügen kurz einen Haken und „Hinzugefügt“ auf der Leitfarbe – erst, wenn der Shop den Artikel angenommen hat. Der Warenkorb-Zähler rollt auf die neue Zahl, die Seitenleiste baut ihre Zeilen auf und markiert die neue mit „Gerade hinzugefügt“, die Zwischensumme rollt. Kontaktformular und Newsletter zeigen Fehler und Erfolg in der Handschrift. Siehe [Animation](08-animation.md#handschrift).

**Bitte prüfen**
- Shops mit der Handschrift „Standard (wie bisher)“ sind nicht betroffen. Mit einer Handschrift lädt der Warenkorb nach einer Änderung ohne Überblendung der Seite neu (Zähler und Seitenleiste bewegen sich selbst). Wer die Bestätigung nicht möchte: „Handschrift“ auf „Standard (wie bisher)“.

### 2. Dezember 2026 – Leit-Bausteine in Bewegung

**Neu**
- **Regal, Etikett-Tafel, Füllbalken, Sterne und Skalen bauen sich auf**, wenn eine Handschrift gewählt ist: Das Regal setzt Brett, Packungen, Preisschilder und zuletzt die Lücke nacheinander, die Tafel wird aufgezogen und ihr Hauptwert zählt hoch, der Füllbalken wächst und fährt beim Wechsel von Plan, Größe oder Menge auf den neuen Stand, Sterne und Skalen füllen sich. Siehe [Animation](08-animation.md#handschrift).

**Geändert**
- Mit einer Handschrift erscheinen Kennzahlen, Zeitleisten, Routine-Schritte und Vorteile Eintrag für Eintrag statt eingeblendet; Fließtext und kleine Überschriften außerhalb von Abschnitten (Produktseite, Blog) kommen aus der Kante statt aufgezogen. Auf Produkt-, Warenkorb- und Blogseiten bauen sich diese Bausteine jetzt auch auf, wenn nur „Abschnitte einblenden“ an ist.

**Bitte prüfen**
- Shops mit der Handschrift „Standard (wie bisher)“ sind nicht betroffen. Wer eine Handschrift gewählt hat und auf der Produktseite keine Bewegung möchte: „Abschnitte einblenden“ ausschalten und „Text-Animation“ auf „Nur Überschriften“ oder „Aus“ stellen.

### 2. Dezember 2026 – Handschrift der Bewegung

**Neu**
- **„Handschrift“** (Theme-Einstellungen → „Animation“): gibt der Bewegung beim Scrollen den Charakter des Stils – „Schnitt – hart und schnell“ (Etikett), „Ruhig“ (Kontor) oder „Weich“ (Flakon). Abschnitte bauen sich in fester Reihenfolge auf (Überschrift, Hauptbaustein, Text und Button), Überschriften Zeile für Zeile, Text wird nie halb durchsichtig gezeigt (außer bei „Weich“), Produktkarten steigen reihenweise auf, in der Vergleichstabelle zieht nur die Markierung auf, die Fußzeile baut sich mit auf. Ein Abschnitt steht nach etwa einer Sekunde. Siehe [Animation](08-animation.md#handschrift).

**Bitte prüfen**
- Ihr Shop bleibt beim Update auf „Standard (wie bisher)“; nichts ändert sich, bis Sie eine Handschrift wählen. Die Stile (Presets) bringen ihre Handschrift mit: Wer einen Stil neu installiert, bekommt sie. Im Stil Flakon steht die „Intensität“ dafür jetzt auf „Normal“ statt „Ausdrucksstark“ (die Handschrift „Weich“ ist schon langsamer). Zurück zum bisherigen Verhalten: „Handschrift“ auf „Standard (wie bisher)“.

### 1. Dezember 2026 – Hauptmenü bei mittleren Fensterbreiten

**Behoben**
- **Hauptmenü in einer Zeile:** Zwischen etwa 1.150 und 1.440 px Fensterbreite (z. B. 1.280 px) brach ein Menü mit sechs Punkten neben Logo, Land/Sprache, Suche, Konto und Warenkorb in eine zweite Zeile um. Jetzt rücken die Punkte zuerst enger zusammen und die Schrift wird stufenlos kleiner (nie unter 14 px), bevor das Menü umbricht. Bei 1.440 px und breiter bleibt alles wie bisher. Größer als bisher wird nichts – ein Menü, das vorher in eine Zeile passte, passt weiter.
- **Aktueller Menüpunkt (Link-Stil „Unterstrichen beim Überfahren“):** Der Pfeil steht im Etikett der Leitfarbe statt rechts daneben, und die Schrift des Punkts steht auf einer Linie mit den übrigen Punkten (vorher etwas höher). Das Etikett reicht bis zur Mitte des Abstands zum Nachbarn.

### 1. Dezember 2026 – Sortierung, Ersparnisrechner, Datentafel, Menü

**Behoben**
- **Datentafel beim Größenwechsel:** „Portionen pro Packung“ folgt jetzt in jeder Datentafel der gewählten Größe, ohne dass die Seite neu lädt – auch mit mehreren Datentafeln auf einer Seite. Vorher blieb der Wert der Startgröße stehen.
- **Hervorgehobene Menüpunkte auf dunklen und gelben Farbschemata** (Schema 4 und 5 aller Stile): Ohne eigene Farbe stehen sie auf hinterlegten Flächen – Mega-Menü beim Überfahren und aktiver Link, Badge im Link-Stil „Fläche (wie Buttons)“ – jetzt in der Textfarbe der Fläche statt in der Akzentfarbe (vorher in Schema 4 Gelb auf Gelb). Eine gewählte Marken- oder eigene Farbe bleibt.
- **Theme-Editor:** Mit abweichender „Standard-Sortierung“ im Block „Kollektion: Produktliste“ lädt die Vorschau nicht mehr auf die sortierte Adresse um; sie zeigt die Sortierung der Kollektion. Im Shop bleibt alles wie bisher.

**Geändert**
- **Hinweis zur „Standard-Sortierung“:** empfiehlt jetzt, die Sortierung in der Verwaltung an der Kollektion zu setzen, und nennt den Grund: Shopify sperrt sortierte Adressen in der robots.txt für Suchmaschinen, die Kollektion kann aus den Suchergebnissen fallen. Wer eine abweichende Sortierung im Block nutzt: Sortierung an der Kollektion setzen (Produkte › Kollektionen › Kollektion › Sortieren) und im Block „Wie in der Kollektion festgelegt“ wählen.
- **Ersparnisrechner:** Der Hinweis unter dem Ergebnis („Hinweis zur Schätzung anzeigen“) sagt jetzt auch, dass Packungen über die Abo-Lieferungen hinaus zum Einzelpreis gerechnet sind. Die Rechnung selbst ist unverändert.

### 1. Dezember 2026 – Preise mit eigenem Geldformat überall

**Behoben**
- **Preise mit HTML im Geldformat** (z. B. `<span class=money>${{amount}}</span>` für Währungs-Apps): Auch Texte mit einem Betrag darin zeigen den Preis jetzt richtig – „ab …“ an Karten, in der Suche, an Hotspots, Reels und im Produktvergleich, Preis pro Tag und Grundpreis, Stückpreise (Mengenstaffel, Mengenpreise), „Sie sparen … pro Lieferung“, Set-Ersparnis, im Warenkorb „je …“, „Im Abo … sparen“, „Noch … bis zum kostenlosen Versand“ und die übrigen Stufen, Geschenkverpackung, sowie der ursprüngliche Wert auf dem Gutschein. Vorher standen die Tags dort als Text („<span class=money>…“). Produktnamen und eigene Stufen-Bezeichnungen werden weiter als Text ausgegeben.

**Bitte prüfen**
- Diese Texte haben neue Schlüssel mit der Endung `_html` (z. B. `products.card.from_price_html` statt `products.card.from_price`), Wortlaut unverändert. Haben Sie einen davon unter Onlineshop → Themes → … → **Standard-Theme-Inhalte bearbeiten** geändert, tragen Sie Ihre Fassung beim neuen Schlüssel ein. Die alten Schlüssel bleiben erhalten.

### 1. Dezember 2026 – Review: Installation, Preise mit eigenem Geldformat, Preset Mortar

**Behoben**
- **Preise mit HTML im Geldformat** (Shopify-Verwaltung: Einstellungen › Allgemein › Shop-Währung › Formatierung ändern, z. B. `<span class=money>${{amount}}</span>` für Währungs-Apps): Regal-Schilder, das Regal im leeren Warenkorb und die Fußzeile der Etikett-Tafel zeigen den Preis jetzt richtig. Vorher standen die Tags als Text im Schild („<span class=money>…“). Eigene Texte in Schild und Fußzeile werden weiter als Text ausgegeben.
- **Startseite nach der Installation** (alle drei Presets): Die Packungen im Regal haben kein festes Schild mehr – sobald Sie Produkte wählen, zeigt jede Packung ihren Preis pro Tag bzw. Preis aus den Produktdaten. Vorher hatte eine von vier Packungen einen festen Beispielpreis, der auch nach der Produktwahl stehen blieb. Beispielpreise auf der Startseite sind einheitlich Platzhalter („$0.00“).

**Geändert**
- **Preset Mortar:** „Etikett an der Karte“ steht auf „Abo-Rabatt“ statt „Metafeld“. Die Brühangabe kam aus Metafeldern (`custom.brew_temperature`, `custom.brew_time`), die ein neuer Shop nicht hat; die Karten blieben dann ohne Etikett. Wer die Brühangabe möchte: Theme-Einstellungen › Produktdaten › Etikett an der Karte: „Metafeld“, unter „Metafelder des Etiketts“ die eigenen Metafelder eintragen. Bestehende Shops behalten ihre gespeicherte Einstellung.
- **Beispieltexte neuer Blöcke ohne Währungszeichen:** Die Lücke im Regal schlägt „0,81 am Tag“ vor, eine neue Zeile der Etikett-Tafel „0,90“ (vorher „0,81 € am Tag“ und „0,90 €“, auch in Shops mit Dollar oder Pfund). Gespeicherte Texte bleiben.

### 1. Dezember 2026 – Review: Suchmaschinen-Daten, Kopfzeile, lange Werte, Ladezeit

**Behoben**
- **Produktpreis in Suchmaschinen:** Die strukturierten Daten nennen je Variante nur noch den Einmalpreis. Vorher standen Abo-Preise als gleichrangige Angebote darin, und Google konnte den Abo-Preis als Produktpreis zeigen. Reine Abo-Produkte nennen den Preis des ersten Plans.
- **Produkte mit sehr vielen Varianten:** Die strukturierten Daten nennen höchstens die ersten 25 Varianten (Reihenfolge in der Verwaltung) und stehen am Ende der Seite statt im Kopf vor den Stylesheets. Vorher ergaben 50 Varianten mit drei Abo-Plänen rund 300 kB, die vor dem ersten Bildaufbau geladen wurden.
- **Kopfzeile auf dunklen und gelben Farbschemata** (Schema 4 und 5 aller Stile): Text auf hervorgehobenen Flächen – Menüstil „Fläche (wie Buttons)“ beim Zeigen und offen, aktiver Link im Mega-Menü, Suchvorschläge, Länderwahl und „Weiter“ im mobilen Menü – ist jetzt lesbar (vorher weiß auf Gelb). Kacheln im mobilen Menü: Titel in der Leitfarbe nur, wo sie sich genug abhebt, sonst in der Schriftfarbe der Kachel; der Beschreibungstext ist besser lesbar.
- **Lange Werte in Etikett-Tafel und Regal:** Ein langer Wert in der großen Schlusszeile der Tafel (z. B. „1 234,56 Kč“) ragt nicht mehr aus der Tafel, und die Bezeichnung daneben wird nicht mehr in einzelne Buchstaben zerteilt. Werte auf Regal-Schildern und in der Lücke werden nie kleiner als 14 px (vorher bis etwa 6 px); reicht der Platz nicht, stehen sie zweizeilig.

**Bitte prüfen**
- **Regal am Handy:** Lange Schild-Werte wie „0,81 € pro Tag“ stehen jetzt in 14 px auf zwei Zeilen statt winzig in einer. Kürzere Werte („0,81 €“) bleiben einzeilig. Wer eine Zeile möchte, kürzt den Text unter „Preisschild“ › „Wert“ der Packung bzw. Lücke.
- **Lange Werte in der Schlusszeile der Tafel** erscheinen etwas kleiner als vorher, damit sie in jeder Überschriften-Schrift in die Tafel passen. Kurze Werte wie „0,81 €“ sind unverändert.

### 1. Dezember 2026 – Review: Streichpreis, Abo-Rabatt, „Zur Kasse“, Portionen je Größe

**Behoben**
- **Streichpreis bei Abo-Produkten:** Die Zeile „Einmalkauf“ der Kaufoptionen zeigt den Vergleichspreis der Variante jetzt durchgestrichen neben dem Preis. Vorher fehlte er auf der Produktseite ganz, weil die Preiszeile bei Abo-Produkten entfällt.
- **Abo-Rabatt in Prozent überall gleich:** Bei Plänen mit Preisstufen („10 %, ab der 4. Lieferung 15 %“) nennen Produktkarte, Produktseite, Warenkorb und Produktvergleich jetzt alle den Rabatt ab der ersten Lieferung (−10 %). Vorher zeigten Karte und Vergleich die höchste Stufe und der Warenkorb die letzte.
- **„Zur Kasse“ in der Warenkorb-Seitenleiste direkt nach einer Mengenänderung:** Die geänderte Menge kommt jetzt sicher an, bevor der Checkout öffnet. Vorher konnte sie verloren gehen, wenn „Zur Kasse“ in weniger als einer halben Sekunde nach „+“ oder „−“ geklickt wurde.
- **Portionen je Größe:** Datentafel, strukturierte Daten für Suchmaschinen und die Kennzahlen-Zeile der Produktkarte nennen die Portionen der gewählten Größe (Metafeld der Variante), nicht mehr die des Produkts für jede Größe. Wie überall gilt: Hat eine größere Packung kein eigenes Metafeld, steht dort keine Zahl statt einer falschen.
- **Portionen pro Tag als Dezimalzahl** (Metafeld „Dezimalzahl“, z. B. 2.0, mit „Reichweite zählen in: Portionen“): Füllbalken zeigen ganze Zahlen („40 Tassen übrig“), vorher „40.0 Tassen übrig“.

**Geändert**
- **Preis pro Tag auf Produktkarten mit „Abo vorauswählen“:** Zeigt die Karte den Abo-Preis, rechnet auch „… pro Tag“ mit ihm (auch nach einem Größenwechsel auf der Karte). Vorher stand der Abo-Preis neben einem Preis pro Tag zum Einmalpreis.

### 1. Dezember 2026 – Review: Schnellkauf, Warenkorb, Füllbalken, Textfelder

**Behoben**
- **Doppelklick auf „In den Warenkorb“** (Produktkarte, Schnellansicht, „Passt dazu“, Hotspots, Video-Reels, Produktvergleich): legt nur noch ein Stück hinein. Ein zweiter Klick, solange das Hinzufügen läuft, wird ignoriert – wie auf der Produktseite.
- **Menge im Warenkorb:** Wer nach „+“ das Mengenfeld sofort leerte, konnte die Position versehentlich entfernen. Jetzt geht nur die gezählte Menge an den Warenkorb, ein leeres Feld ändert nichts.
- **Füllbalken mit Text** (Block „Füllbalken“, Etikett-Tafel, Kaufoptionen, Zeitleiste, Rechner): Reicht die Füllung nicht für den Text, steht der überstehende Teil jetzt in der Schriftfarbe auf dem Hintergrund statt in der Leitfarbe – vorher war er kaum lesbar, auf dunklen Farbschemata unsichtbar.

**Geändert**
- **Schnellkauf auf Produktkarten mit „Abo vorauswählen“:** Legt „In den Warenkorb“ das Abo in den Warenkorb, zeigt die Karte jetzt den Abo-Preis (Einmalpreis durchgestrichen) und der Knopf heißt „Im Abo dazu“ – vorher stand dort der Einmalpreis, obwohl das Abo in den Warenkorb kam. Auch nach dem Wechsel der Größe auf der Karte. Ohne „Abo vorauswählen“ unverändert.
- **Mehrzeilige Textfelder** (Kontaktformular, Bestellnotiz, Geschenknachricht) mit „Layout“ › „Ecken“ › „Eingabefelder“: „Pille“ (Stilvariante Pumice): höchstens 20 px gerundet statt oval; einzeilige Felder bleiben Pillen. Andere Einstellungen sind unverändert.

### 1. Dezember 2026 – Zahlen nach einem Wechsel (Review M2, M3, M4, M7)

**Behoben**
- **Karte mit Größenwahl:** Nach einem Klick auf eine andere Größe zeigen Reichweiten-Strich und Preis pro Tag die Werte dieser Größe (Magnesium „180“: „Reicht 45 Tage“, 0,78 € pro Tag), nicht mehr die der Startgröße. Hat eine Größe keine Portionen, verschwinden beide Angaben, bis eine Größe mit Werten gewählt ist.
- **Etikett-Tafel und Block „Füllbalken“** rechnen mit dem Abo-Plan, den die Kundin wählt („22 Tage Vorrat“, „Tag 60: nächste Lieferung“), statt immer mit dem vorausgewählten Plan; die Zeile „Im Abo“ der Tafel zeigt den Preis des gewählten Plans. Ohne Wahl gilt wie bisher der vorausgewählte Plan; eine Tafel mit fest gewähltem Produkt bleibt dabei.
- **Füllbalken und Etikett-Tafel nach einem Größenwechsel:** erscheinen jetzt auch, wenn die Startgröße keine Werte hat (vorher erst nach dem Neuladen).
- **Warenkorb, „Reicht … Tage“ bei mehreren Packungen:** rechnet erst die ganze Menge und rundet dann ab (zwei Packungen à 45 Portionen bei 2 am Tag: 45 Tage, vorher 44).

### 1. Dezember 2026 – Code-Review: Menge, Rechner, Schnellansicht, Kopfzeile, Fokus

**Geändert**
- **Menge nach Variantenwechsel:** Hat die neue Variante eine Mindestmenge, eine Schrittweite oder nur noch wenig Bestand, passt sich die eingetragene Menge an (z. B. 4 → 6 bei Mindestmenge 6, 6 → 2 bei 2 auf Lager) und Screenreader hören den Hinweis. Vorher blieb die alte Menge stehen und der Kauf scheiterte.
- **Reichweitenrechner:** Das empfohlene Abo-Intervall wird mit ganzen Tagen gerechnet, wie die angezeigte Reichweite und die Vorauswahl in den Kaufoptionen. Beispiel 77 Portionen, 3 am Tag: Rechner und Kaufoptionen empfehlen jetzt beide 14 Tage (vorher der Rechner 4 Wochen).
- **Ersparnisrechner:** „Im Abo“ zählt nur so viele Abo-Lieferungen, wie der Plan im Jahr liefert (365 Tage ÷ Lieferintervall); was der Plan nicht liefert, zählt zum Einzelpreis. Beispiel Packung 22 Tage, Plan 30 Tage, 24,90 €, −10 %: Ersparnis 29,88 € statt 42,33 €. Der Einzelkauf rechnet weiter nach Verbrauch.
- **Schnellansicht:** Klickt man schnell nacheinander zwei Produkte an, zeigt die Schnellansicht das zuletzt geklickte, und beim Schließen kehrt der Fokus zu diesem Knopf zurück.
- **Kopfzeile „Beim Hochscrollen zeigen“:** Steht der Tastaturfokus in der Kopfzeile, versteckt sie sich beim Herunterscrollen nicht mehr; springt der Fokus in die versteckte Kopfzeile, erscheint sie.
- **Fokusring auf Leitfarben-Flächen:** In Farbschema 4 und 5 war der Fokusring auf Flächen in der Leitfarbe unsichtbar (Hervorhebung im Mega-Menü, Kopf des mobilen Menüs, Etikett-Tafel, Rechner-Ergebnis, Kopf von Popup und Altersabfrage, hervorgehobene Spalte im Vergleich). Er nimmt dort jetzt die Textfarbe der Fläche.

### 1. Dezember 2026 – Phase 10: Preis pro Einheit, Karten, Journal, Regal, „Häufig zusammen gekauft“

**Geändert**
- **Preis pro Einheit unter einem Cent:** Rundet der Preis pro Tag bzw. pro Portion auf 0,00 € (z. B. Tropfen oder Tabs in großen Packungen), entfällt die Angabe auf Karte, Regal, Kennzahlen, Etikett-Tafel und im Produktvergleich, statt „0,00 € pro Tag“ zu zeigen. Die Etikett-Tafel zeigt dann den Preis pro Tag ohne Abo-Zeile.
- **Bewertung in schmalen Karten** (zwei Spalten am Handy): Die Anzahl der Bewertungen („(128)“) ist ausgeblendet, damit Sterne und Preis pro Tag in zwei statt drei Zeilen stehen. Screenreader hören die Anzahl weiterhin.
- **Blogbeiträge „Erster Beitrag doppelt breit“:** Am Handy (eine Spalte) hat der erste Beitrag denselben Titel-Stil wie die übrigen; die große Überschrift erscheint erst, wenn er breiter ist als die anderen.
- **Datentafel in Spalten:** Endet mit ihrem Inhalt, statt sich auf die Höhe der Nachbarspalte zu strecken.
- **Regal, Lücke:** Die Zeilen über und unter dem Wert halten Abstand zum gestrichelten Rahmen; bei langen Wörtern wird ihre Schrift etwas kleiner, statt das Wort zu trennen.
- **„Häufig zusammen gekauft“ und „Shop the look“:** Passen die Varianten-Schalter einer Zeile nicht in die Breite, steht dort die Auswahlliste, statt dass Werte abgeschnitten werden. „Set zusammenstellen“ bleibt unverändert.

## 0.9.0 – November 2026

Erste vollständige Fassung aller Seiten und Kernfunktionen.

### 30. November 2026 – Sichtprüfung: Umbrüche, Etiketten, Kopfzeile

**Neu**
- **Theme-Einstellungen → „Produktdaten“ → „Preis auf der Karte“:** „Günstigste Variante“ (Standard, wie bisher) oder „Vorausgewählte Variante“ – Preis, Reichweite und Preis pro Einheit der Variante, die „In den Warenkorb“ hinzufügt. Siehe [Kollektionen](05-collections.md#preis-auf-der-karte). Die Stilvarianten Refill und Mortar nutzen „Vorausgewählte Variante“ (nur neue Installationen).

**Geändert**
- **Abo-Etikett der Karte:** Haben die Pläne verschiedene Rabatte, steht der Rabatt des vorausgewählten Plans („Abo −10 %“) bzw. ohne Vorauswahl „Abo bis −15 %“ – vorher immer der höchste („Abo −15 %“), auch wenn der vorausgewählte Plan 10 % gibt.
- **Schnellkauf in schmalen Karten:** Kurzform „Dazu +“, wenn „In den Warenkorb +“ nicht in eine Zeile passt (Screenreader hören den vollen Text).
- **Regal:** Der Text der Lücke trennt keine Wörter mehr; die Schrift richtet sich nach dem längsten Wort, und reicht der Platz nicht, wird die Lücke höher (Brett und Schilder bleiben auf einer Linie). Der Wert eines Schilds bleibt einzeilig und wird bei langen Werten kleiner.
- **Überschrift mit Link in einer Gruppe „nebeneinander“** (z. B. „Bestseller“ mit „Alle Produkte →“): Passt das längste Wort neben dem Link nicht, steht der Link darunter, statt dass das Wort getrennt wird.
- **Zeitleiste „Schritte“** am Handy: Die Spalte der Zeitpunkte ist so breit wie der längste („Jederzeit“), Wörter werden nicht getrennt.
- **Ersparnisrechner** in schmalen Spalten: Einmalkauf und Abo nebeneinander, die Ersparnis darunter über die ganze Breite.
- **Etikett-Tafel:** Der Wert der Schlusszeile bricht nie um und ist in schmalen Tafeln kleiner.
- **Kaufoptionen:** Marken unter dem Füllbalken in schmalen Spalten zweizeilig (Heute und nächste Lieferung oben, Ankunft darunter).
- **Produktseite mit Kaufoptionen:** Preis pro Einheit, Rechner-Ergebnisse und die Summe „Häufig zusammen gekauft“ auf Karton statt in der Leitfarbe – eine Leitfarben-Fläche je Bildschirm. Siehe [Produktseite](06-product-page.md#eine-leitfarben-fläche-je-bildschirm).
- **Warenkorbseite am Handy:** Die Leiste mit Summe und „Zur Kasse“ erscheint schon bei einer Position, direkt unter ihr.
- **Nach oben** am Handy: erscheint nur beim Hochscrollen und verdeckt beim Lesen keine Karten mehr. Am Desktop wie bisher.
- **Kopfzeile am Handy:** Warenkorb-Feld einzeilig und etwas schmaler, kleinere Abstände – längere Wortmarken wie „Kessel & Blatt“ bleiben einzeilig.
- **Schnellsuche am Handy:** Preis unter dem Namen statt rechts daneben (wurde abgeschnitten).

**Bitte prüfen:** Eine Lücke im Regal mit langen Texten ist jetzt höher als die Packungen. Kürzere Texte („Kommt rechtzeitig“, „0,81 € / Tag“) halten sie in der Höhe der Packungen.

### 30. November 2026 – Eine Skala für Füllbalken, eine Regel für Portionen

**Geändert**
- **Füllbalken aus Produktdaten** (Etikett-Tafel, Block „Füllbalken“ mit Quelle „Produkt“, Reichweitenrechner): dieselbe Skala wie Kaufoptionen und Warenkorb – der ganze Balken ist das Abo-Intervall, die Füllung die Reichweite. Reicht die Packung kürzer als das Intervall, bleibt eine Lücke („22 Tage Vorrat“, Marke „Tag 30: nächste Lieferung“); vorher hieß es „Nachschub an Tag 22“, obwohl erst an Tag 30 geliefert wird.
- **Portionen bei mehreren Packungsgrößen:** Alle Stellen übertragen die Portionen des Produkts nur noch auf Varianten mit gleichem Preis oder auf die erste Variante. Eine größere Packung ohne eigenes Varianten-Metafeld zeigt keine Reichweite und keinen Preis pro Tag mehr statt eines falschen Werts. Der Produktvergleich zeigt „Preis pro“ jetzt auch bei unterschiedlichen Preisen (günstigste Variante, wie die Karte).

**Bitte prüfen:** Produkte mit mehreren Größen – tragen Sie `custom.servings_per_container` bei jeder Variante ein (siehe [Produktdaten](09-product-data.md#kennzahlen-portion-preis-pro-tag-reichweite)).

### 30. November 2026 – Kursive Hervorhebung, Reichweite in Portionen, Etikett aus Metafeld, Abo je Produkt

Alle vier Einstellungen sind neu und stehen auf dem bisherigen Verhalten; bestehende Shops sehen gleich aus und rechnen gleich. Die Stilvariante Mortar nutzt sie.

**Neu**
- **Theme-Einstellungen → „Typografie“ → „Darstellung der Hervorhebung“:** „Marker“ (Standard) oder „Kursiv“ – Wörter in `[[…]]` kursiv in der Überschriften-Schrift, ohne Fläche. Siehe [Text hervorheben](03-sections-and-blocks.md#text-hervorheben).
- **Theme-Einstellungen → „Produktdaten“ → „Reichweite zählen in“:** „Tage“ (Standard) oder „Portionen“ – Karte, Mega-Menü, Etikett-Tafel, Füllbalken, Kennzahlen, Kaufoptionen und Warenkorb zeigen dann „Ergibt 50 Tassen“ statt „Reicht 30 Tage“. Siehe [Produktdaten](09-product-data.md#reichweite-in-portionen-statt-tagen).
- **„Etikett an der Karte“:** „Abo-Rabatt“ (Standard) oder „Metafeld“ mit **„Metafelder des Etiketts“**, z. B. die Brühangabe „90 °C · 3 min“. Siehe [Badges auf Produktkarten](09-product-data.md#badges-auf-produktkarten).
- **„Metafeld: Abo vorauswählen“** (Standard `custom.subscription_default`, Wahr oder falsch): „Abo vorauswählen“ je Produkt abweichend. Siehe [Abos](10-subscriptions.md#3-abo-vorauswählen).

### 30. November 2026 – Flakon: Stilvariante Pumice

Gilt für neue Installationen mit der Stilvariante Pumice; bestehende Shops behalten ihre Einstellungen und Vorlagen.

**Geändert**
- **Theme-Einstellungen:** Häkchen „Vergleichen“ und Profil-Skalen auf den Produktkarten aus (Vergleich über die Produktseite), Warenkorb als „Seitenleiste“ statt „Hinweis“, Warenkorb-Zähler „Automatisch“ („Warenkorb · 2“), Textlink-Knopf unterstrichen in Tinte statt getönter Fläche.
- **Startseite:** Regal-Aufmacher mit Lücke, Etikett-Tafel mit Füllbalken, Vorteils-Leiste, Bestseller, Produktfinder, Vergleich, Zeitleiste des Nachfüll-Plans, „Rohstoffe im Fokus“, Mengen-Aktion (ausgeschaltet), häufige Fragen, Blogbeiträge – siehe [Stile](02-presets.md).
- **Vorlagen:** Kollektion mit vier Spalten im Format 20 : 21, Kopf mit Anzahl und ohne Bild, Unterkollektionen; Produktraster im Format 20 : 21; Produktbilder quadratisch; Kennzahlen unter dem Produkttitel; keine Trennlinien zwischen Abschnitten; 404-Seite mit Regal; Kopfzeile mit Linie, Fußzeile in Tannengrün.

### 30. November 2026 – Etikett: Stilvariante Refill

Gilt für neue Installationen mit der Stilvariante Refill; bestehende Shops behalten ihre Einstellungen und Vorlagen.

**Geändert**
- **Häkchen „Vergleichen“** steht in Refill nur noch auf der Produktseite (Theme-Einstellungen → „Produktdaten“ → „Häkchen ‚Vergleichen‘ auf Produktkarten“ aus), die Karten bleiben kurz. **Warenkorb-Zähler** „Automatisch“ („Warenkorb · 2“).
- **Vorlagen:** Kollektion mit vier Spalten im Format 20 : 21, Kopf mit Anzahl und ohne Bild; Produktraster im Format 20 : 21; keine Trennlinien zwischen den Abschnitten der Produktseite; 404-Seite auf Papier mit Regal; geklebte Kopfzeile in den Farben des Farbschemas; Kennzahlen der Abo-Seite als Zellen.

### 30. November 2026 – Etikett: Suche, Blog, Seiten

**Neu**
- **„Suche: Kopfbereich“:** großes Suchfeld mit Knopf, nach einer Suche Reiter „Alle“, „Produkte“, „Seiten“, „Beiträge“; ohne Treffer der Titel „Keine Treffer für …“ in groß. Neue Einstellung **„Titel zeigen“** (Standard an) – aus zeigt nur das Suchfeld, z. B. auf der 404-Seite.
- **„Suche: Ergebnisse“:** ohne Treffer Vorschläge als Chips; neue Einstellung **„Vorschläge ohne Treffer (Menü)“** (leer: die Produktarten des Shops).
- **„Blogbeiträge“ → „Darstellung“ „Erster Beitrag doppelt breit“.** Standard bleibt „Raster“.
- **„Blogbeitrag: Inhalt“ → „Lesezeit zeigen“** (Standard aus). **„FAQ“ → „Größe“** der Überschrift (Standard „Mittel“ wie bisher). **„Regal“ → „Kollektion“:** ohne eigene Packungen die ersten drei Produkte einer Kollektion.

**Geändert**
- **Suchergebnisse:** Produkte stehen als Karten oben, Seiten und Beiträge darunter als Zeilen (vorher gemischt im Raster).
- **Blogkarten** mit feinem Rahmen, Datum und Kategorie (erstes Tag) in der Daten-Schrift, Titel fett in der Fließtext-Schrift; der erste Beitrag bei „Erster Beitrag groß“ mit großem Titel in der Überschriften-Schrift. Themen-Filter als Chips, das aktuelle Thema in Tinte.
- **Blogbeitrag und Seite:** großer Titel, Zeile mit Blog, Datum und Autor darüber; Zwischenüberschriften im Text fett in der Fließtext-Schrift statt in der Überschriften-Schrift; Zitate mit Balken links; Tabellen mit kräftiger Linie oben.
- **Kontaktformular:** Name und E-Mail immer untereinander; Bestätigung als Zeile mit gefülltem Quadrat.
- **Geschenkgutschein** als Etikett-Tafel in der Leitfarbe (folgt Theme-Einstellungen › Stil › „Etikett“), Betrag groß, QR-Code auf hellem Feld.

**Bitte prüfen**
- **Passwortseite:** Die „Überschrift“ des Blocks steht jetzt als kleines Etikett über dem Shopnamen; der Shopname ist groß die Hauptüberschrift (mit Logo nur für Screenreader). Lange Überschriften kürzen Sie am besten auf zwei, drei Wörter („Bald geöffnet“).

### 30. November 2026 – Etikett: Sonderfunktionen

**Neu**
- **„Vergleichszeile“ → Inhalt „Reichweite (Tage je Packung)“.** Im Produktvergleich trägt der beste Wert je Zeile ein kleines Etikett: „Günstigster“ beim Preis pro Tag bzw. Portion und beim Grundpreis, „Reicht am längsten“ bei der Reichweite. Siehe [Produktvergleich](05-collections.md#produktvergleich).

**Geändert**
- **Produktfinder:** Etikett-Zeile, „Frage 1 von 3“ mit schmalem Füllbalken und die Überschrift groß links, die Antworten als Zeilen mit Kästchen rechts (Beschreibung als Stichworte rechts); gewählt in der Leitfarbe mit gefülltem Kästchen. Die Abschnitt-Vorlage „Produktfinder“ beginnt auf Farbschema 2 (Karton).
- **Produktvergleich:** starke Linie über der Tabelle, Zeilen mit Linien in Tinte; hervorgehobene Unterschiede in Karton und fett statt in der Auswahlfarbe; der Schalter „Unterschiede hervorheben“ ist ein eckiges Kästchen.
- **Standorte:** Suchfeld und „In meiner Nähe“ in einer Zeile, gewählte Merkmale in Tinte, Standorte als Zeilen mit der Entfernung groß rechts, Karte mit Rahmen. **Termine:** Datum als Zelle links (Tag groß, Monat klein), Kalender mit Linien, heute mit kräftigem Rand, Tage mit Termin mit einem Quadrat in der Leitfarbe; gewählte Ansicht und Art in Tinte.
- **Herkunftskarte:** Umriss als Linie auf Karton, Punkte eckig, der gewählte Punkt in der Leitfarbe. **Video-Reels:** Kacheln mit Rahmen, Start-Knopf und Vollbild-Knöpfe als Felder in Tinte. **Schnellbestellung:** Summe als klebende Zeile mit großem Betrag, Mengenfelder kompakt. **Scroll-Story:** Überschriften der Folien groß (5xl).
- **Bedienhilfen-Panel:** Knopf als Feld in Tinte, Schalter als Zeilen mit Kästchen. **„Hoher Kontrast“** zeigt Knöpfe in Schwarz und Auswahl in Gelb (vorher Blau) und gilt jetzt auch für Leitfarbe, Linien und Fließtext dunkler Farbschemata.
- **Bild mit Markierungen:** Text des gezeigten Eintrags auf der Leitfarbe in der passenden Textfarbe.

**Bitte prüfen**
- **„Durchblick“ → „Platzierter Inhalt“ → „Fläche hinter dem Text“:** Neuer Standard ist **„Deckend“** (vorher „Keine“), damit Text nicht frei auf dem Bild steht. Er gilt für Inhalte ohne gespeicherten Wert; wählen Sie „Keine“, um das bisherige Aussehen zu behalten (z. B. auf einem Farb- oder Musterhintergrund).

### 30. November 2026 – Etikett: Datenbausteine

**Geändert**
- **Datentafel** in der Leitfarbe wie die Etikett-Tafel: großer Titel über einem Balken, Werte groß rechts, kräftige Linie unten. Neue Einstellung **„Fläche“** („Etikett (Leitfarbe)“ oder „Papier mit Rahmen“). Siehe [Produktdaten](09-product-data.md#datentafel-einrichten).
- **Zähler-Leiste:** Werte in der Überschriften-Schrift. Neue Einstellung **„Darstellung“**: „Linien“ wie bisher oder „Zellen mit Rahmen“, dazu „Letzte Zelle in der Leitfarbe“. Neu hinzugefügte Zähler-Leisten beginnen mit Zellen.
- **Anwendung:** Kennwerte (Temperatur, Zeit, Menge) und Schritte als Spalten mit großer Zahl. **Reichweitenrechner:** Reichweite als Zelle in der Leitfarbe und darunter ein Füllbalken. **Ersparnisrechner:** Ersparnis als Zelle in der Leitfarbe; die Beträge bleiben in schmalen Spalten groß.
- **Pflichtangaben** und **Produktsicherheit:** Bezeichnung links, Angabe rechts, feine Linien dazwischen (Inhalt und Logik unverändert). **Inhaltsstoff-Lexikon:** Buchstabenleiste als Zellen, Einträge als Zeilen mit großem Namen; **Steckbrief** als Liste wie die Pflichtangaben. **Profil-Skalen:** Linien in Tinte.

**Bitte prüfen**
- **Datentafel:** Bestehende Tafeln erscheinen jetzt in der Leitfarbe. Das frühere Aussehen (heller Grund mit Rahmen) holen Sie mit „Fläche“ → „Papier mit Rahmen“ zurück; das empfiehlt sich auch, wenn eine Seite mehrere Tafeln hat.
- **Zähler-Leiste:** Neuer Standard für „Beschriftung“ ist **„Über dem Wert“** (vorher „Unter dem Wert“). Er gilt für Leisten ohne gespeicherten Wert; wählen Sie „Unter dem Wert“, um das bisherige Aussehen zu behalten.

### 30. November 2026 – Etikett: Abschnitts-Bausteine der Startseite

**Neu**
- **„Vorteilsliste (USPs)“ → „Darstellung“:** „Leiste mit Quadraten“ und „Leiste mit Icons“ – alle Vorteile in einer Zeile zwischen Linien, am Handy zwei mal zwei. Standard bleibt „Liste“.
- **„Zeitleiste“ → „Darstellung“ „Schritte“** (Zeitpunkt groß, Schritte nebeneinander) und **„Füllbalken über den Einträgen zeigen“** mit Füllung, Höchstwert, Text und zwei Marken. Standard bleibt „Linie mit Punkten“ ohne Balken.
- **„Inhaltsstoffe: Im Fokus“ → „Spalten“** (Automatisch, 2, 3, 4) und **„Countdown“ → „Darstellung“ „Zahlenfelder“.** Standards wie bisher.
- **Abschnitt-Vorlage „Etikett-Tafel“** (Titel und Text links, Tafel rechts). Die Vorlagen „Einleitung“, „Vorteile mit Icons“, „Häufige Fragen“, „Vergleichstabelle“, „Zeitleiste“, „Countdown“, „Inhaltsstoffe im Fokus“, „Produktraster“, „Laufband“, „Logo-Leiste“ und „Durchblick: Bild“ sind neu aufgebaut, siehe [Abschnitt-Vorlagen](03-sections-and-blocks.md#abschnitt-vorlagen). Vorhandene Abschnitte ändern sich dadurch nicht.

**Geändert**
- **„Inhaltsstoffe: Im Fokus“:** Form und Herkunft stehen über dem Namen, der Name groß in der Überschriften-Schrift.
- **„Vergleichstabelle“:** Zellen linksbündig, Werte in der Fließtext-Schrift. **„Siegel & Zertifikate“:** Siegel als aneinanderstoßende Zellen.
- **„Kollektionsliste“:** Name der Kollektion in der Überschriften-Schrift. **„Erneut bestellen“:** Titel als kleine Etikett-Zeile mit Bestellnummer und Datum.
- **„Video“:** Start-Knopf als Feld in Tinte mit dem Dreieck in der Leitfarbe. **„Bild mit Markierungen“:** Zahl im Punkt in der Leitfarbe, Karte ohne Schatten. **„Logo-Leiste“:** Linie über und unter den Logos. **„Newsletter“:** Feld und Knopf ohne Abstand in einer Zeile.
- **Gruppe „untereinander“ in „Spalten“:** „Vertikale Ausrichtung“ wirkt jetzt (mittig bzw. unten in der Zeile).
- **Füllbalken auf Schema 5 (Leitfarbe):** Der Text im Balken steht in der Leitfarbe statt in Tinte (war auf der Tinten-Füllung nicht lesbar).

**Bitte prüfen**
- **„Laufband“** steht jetzt groß in der Überschriften-Schrift in Versalien mit „●“ zwischen den Meldungen (vorher klein in der Daten-Schrift). Eine Einstellung für das alte Aussehen gibt es nicht; kürzere Meldungen wirken am besten.
- **„Zitat“:** Fließtext-Schrift statt Überschriften-Schrift, ohne Linie links; die Größen S bis XL sind je eine Stufe größer (M entspricht dem früheren L).
- **„Popup“:** Ist der erste Block eine „Überschrift“, steht sie als Kopf in der Leitfarbe über die ganze Breite. Soll das nicht sein, setzen Sie einen „Text“ an die erste Stelle. **„Altersabfrage“:** Kopf in der Leitfarbe, „Ja“ und „Nein“ gleich breit.

### 30. November 2026 – Etikett: Warenkorb

**Geändert**
- **Warenkorb-Drawer und Warenkorbseite:** Kopf „WARENKORB · 2“ groß, Positionen mit Abo-Etikett, „Abo ändern“ daneben und einer Zeile „Reicht 30 Tage · Nächste: 28.12.“ mit schmalem Füllbalken (statt der kurzen Lieferzeitleiste), Preis groß neben der Menge, „Entfernen“ als Textlink. Zwischensumme groß unter einer kräftigen Linie, Abo-Ersparnis als eigene Zeile, „Zur Kasse →“ über die ganze Breite. Der Drawer ist am Computer 480 px breit. Siehe [Warenkorb und Kasse](07-cart-and-checkout.md#warenkorb-drawer).
- **Wunschliefertermin, Geschenkoptionen und Bestellnotiz** stehen eingeklappt in einer Zeile unter „Zur Kasse“ und öffnen sich auf Klick (ein Pflichttermin ist offen, solange er fehlt). Einstellungen bleiben unverändert.
- **„Im Abo sparen“** an Positionen ohne Abo nennt die Ersparnis in Geld („Im Abo 1,99 € sparen“) statt in Prozent.

**Bitte prüfen**
- **Leerer Warenkorb:** Die Kollektion unter „Vorschläge, wenn leer“ (Block „Warenkorb: Positionen“) erscheint jetzt als Regal mit drei Produkten statt als vier Produktkarten. Freigestellte Produktbilder wirken dort am besten. Die Suche ohne Treffer zeigt weiter Karten.

### 30. November 2026 – Etikett: Bausteine der Produktseite

**Geändert**
- **„Häufig zusammen gekauft“:** quadratische Kästchen; der Gesamtpreis steht groß in einer Zelle in der Leitfarbe neben bzw. unter der Liste, mit dem Knopf. Siehe [Produktseite](06-product-page.md#häufig-zusammen-gekauft).
- **„Set zusammenstellen“:** Unter der Liste eine Zelle in der Leitfarbe mit „2 / 3 gewählt“, Füllbalken, Summe der gewählten Produkte und Knopf. **„Set-Inhalt (Bundle)“:** Zeilen wie im Set, Ersparnis in der Leitfarbe. Siehe [Set zusammenstellen](07-cart-and-checkout.md#set-zusammenstellen).
- **„Routine mit Produkten“:** große Nummern in der Überschriften-Schrift, Produkte als Zeile statt als kleine Karte.
- **Schnellansicht:** am Handy ein Blatt von unten über die volle Breite, am Desktop breiter mit Galerie links.
- **„Produktempfehlungen“ und „Zuletzt angesehen“:** Überschrift als großer Abschnittstitel.

**Bitte prüfen**
- **Neue Standardwerte** (nur für neu hinzugefügte Blöcke und Abschnitte; gespeicherte Einstellungen bleiben): „Routine mit Produkten“ → „Button-Stil“ jetzt **Primär** (vorher Sekundär); Abschnitt „Produktempfehlungen“ → „Farbschema“ jetzt **Schema 2** (vorher Schema 1). Das bisherige Aussehen holen Sie zurück, indem Sie den alten Wert wählen.

### 30. November 2026 – Stil „Etikett“: Produktkarte und Kollektion

**Geändert**
- **Produktkarten** mit Rand, Name auf zwei feste Zeilen, Zeile Bewertung | Preis pro Tag und einem Fuß mit großem Preis und „In den Warenkorb +“; der ganze Fuß ist der Knopf ([Produktkarten](05-collections.md#produktkarten)). Preis pro Tag jetzt auch bei mehreren Packungsgrößen.
- **Kollektionsseite:** Kopf mit großem Titel und Anzahl als Etikett, Unterkollektionen als wischbare Chip-Zeile, Filterleiste zwischen Linien, Filterwerte als Kästchen-Zeilen, Füllbalken über „Mehr laden“, Vergleichsleiste auf Tinte.

**Bitte prüfen**
- **Neue Standards** (gelten für Blöcke ohne gespeicherten Wert): „Bild-Seitenverhältnis“ 20 : 21 statt 1 : 1 in „Kollektion: Produktliste“ und „Produkte aus Kollektion“; „Spalten auf großen Bildschirmen“ 4 statt 3 in „Kollektion: Produktliste“; Farbschema der **Brecher-Kachel** Schema 5 statt Schema 2.
- **Brecher-Kacheln:** höchstens eine je zwölf Produkte. Stehen zwei näher beieinander, ist die zweite im Shop ausgeblendet (im Editor mit Hinweis).

### 29. November 2026 – Gefüllte Akzente

**Neu**
- **„Stil“ für Kreise und Dreiecke:** Unter „Akzent“ können Kreise und Dreiecke jetzt **„Gefüllt“** statt als Linie erscheinen – als Flächen in der gewählten Farbe (mit leichten Abwandlungen oder „Einfarbig“). Standard bleibt „Linie“. Siehe [Akzente](08-animation.md#akzente).

**Geändert**
- **Neue Installationen:** In allen drei Stilvarianten ist **„Vergleichen“ auf Produktkarten** jetzt eingeschaltet (wie in den Demo-Shops). Bestehende Shops bleiben unverändert.

**Behoben**
- **Produktzeilen** (Set, „Häufig zusammen gekauft“, „Shop the look“, Schnellbestellung, „Erneut bestellen“): Der Produktname ist mindestens 24 px hoch, damit er sich auf Touch-Geräten sicher antippen lässt und nicht an die Variantenauswahl stößt (WCAG 2.5.8). Die Zeilen werden dadurch 2 px höher.

### 28. November 2026 – Akzente neu: fünf Formen am Abschnitt

**Neu**
- **Akzent am Abschnitt:** Die Gruppe **„Akzent“** jedes Abschnitts zeigt ein geometrisches Muster hinter dem Inhalt – **Wellen**, **Kreise**, **Linien**, **Topografie** oder **Dreiecke**, als Hintergrund oder am rechten bzw. linken Rand. Einstellbar sind Farbe (frei, mit leichten Abwandlungen oder „Einfarbig“), Intensität (Menge), Größe, Deckkraft und eine Animation beim Scrollen (Einblenden, Parallax, Bewegung der Elemente). Siehe [Akzente](08-animation.md#akzente).

**Bitte prüfen**
- **Entfernt:** die Gruppe „Akzent“ an Überschrift, Text, Button, Bild und „Bild mit Text“, die Blöcke **„Linien-Grafik“**, **„Linien-Animation“** und **„Freies Dekor“** sowie die Gruppe „Dekor“ des Abschnitts. Ziel: weniger Einstellungen, ein Ort für Akzente. Haben Sie diese genutzt, zeigen die Stellen kein Motiv mehr; markierte Wörter (`[[…]]`) zeigen wieder den Textmarker. Wählen Sie im betreffenden Abschnitt unter „Akzent“ eine Form.

**Demo-Shops**
- **Nordform:** Kreise am Rand beim Abo, Linien bei den Fakten. **Kessel & Blatt:** Topografie hinter der Ernte, Wellen bei den Werten. **OSTRA:** Kreise beim Nachfüll-Kreislauf, Wellen beim Newsletter.

### 27. November 2026 – Akzente

**Neu**
- **Akzente für Überschrift, Text und Button:** Neue Gruppe **„Akzent“** in den drei Blöcken – ein fertig gestaltetes Linien-Motiv ohne eigenen Block. Bei Überschrift und Text z. B. ein Kreis um ein mit `[[…]]` markiertes Wort oder ein Schwung darunter, außerdem unter, über, neben, in der Ecke oder hinter dem Text; beim Button ein Pfeil, der auf ihn zeigt, oder Funkeln beim Überfahren. Animation (Zeichnen, Schweben, Pulsieren, Leicht wackeln) einmal beim Sichtbarwerden, beim Überfahren oder dauerhaft; bei „Bewegung reduzieren“ steht das Motiv still. Standard „Kein Akzent“ – bestehende Blöcke bleiben unverändert. Siehe [Akzente](08-animation.md#akzente).

**Geändert**
- **Block „Dekor“ heißt jetzt „Freies Dekor“** (für Fortgeschrittene: frei platzierte Motive und eigene Grafiken). Einstellungen und gespeicherte Blöcke bleiben unverändert.

**Demo-Shops**
- **Nordform:** Kreis um „buying new“ in „Refill instead of buying new“, Pfeil am Button „View offer“ der Abo-Woche.
- **Kessel & Blatt:** Schwung unter „origin“ im Aufmacher, schwebender Brief an „The harvest letter“.
- **OSTRA:** Kreis um „the bottles“, Brief über „News from the bathroom“, Funkeln beim Überfahren von „Discover the range“.

### 27. November 2026 – Kompakte Produktkarten

**Neu**
- **„Variantenwahl auf der Karte“** in allen Blöcken mit Produktkarten („Produkte aus Kollektion“, auch in Tabs, „Kollektion: Produktliste“, „Suche: Ergebnisse“, „Inhaltsstoff: Produkte“, „Zuletzt angesehen“, „Produktfinder“, Abschnitt „Produktempfehlungen“; Standard an = wie bisher). Aus: Die Karten zeigen keine Optionszeilen und sind kompakter; „In den Warenkorb“ öffnet bei mehreren Varianten die Schnellansicht mit der Variantenauswahl, bei einer Variante legt er direkt in den Warenkorb. Siehe [Kompakte Karten](05-collections.md#kompakte-karten-ohne-variantenwahl).

**Geändert**
- **Theme-Einstellung „Varianten auf der Karte wählen“ aus:** Der Knopf auf Karten mit mehreren Varianten heißt jetzt „In den Warenkorb“ statt „Optionen wählen“ und öffnet wie bisher die Schnellansicht. Bei Produkten nur im Abo mit Optionszeilen bleibt „Optionen wählen“.

### 27. November 2026 – Text-Animation

**Neu**
- **„Geschwindigkeit der Textanimation“** (Theme-Einstellungen → „Animation“): „Langsam“, „Normal“ (Standard, bisheriges Tempo) oder „Schnell“ für alle Text-Animationen – Überschriften, Akzente, Fließtext und Marker, überall gleich. Siehe [Theme-Einstellungen → Animation](08-animation.md#theme-einstellungen-animation).
- **Zeitleiste: „Animationsgeschwindigkeit der Einträge“** – „Schnell“, „Wie Theme-Einstellung“ (Standard), „Langsam“ oder „Sehr langsam“ für Linie, Punkt und Text der Einträge.

**Behoben**
- **Blogbeitrag:** Mit „Alle Texte“ erschien der Beitragstext langsamer als anderswo – die Absätze warteten aufeinander, gezählt ab dem Anfang des Beitrags, und Absätze weiter unten waren schon fertig, bevor man sie sah. Jetzt erscheint jeder Absatz, sobald er selbst ins Bild kommt, im selben Tempo wie jeder andere Text.

**Bitte prüfen**
- **Mehr Überschriften bauen sich auf** (Text-Animation ab „Nur Überschriften“): Es gilt eine Regel für alle Seiten – was beim Laden schon zu sehen ist, bleibt ruhig, was später ins Bild scrollt, baut sich auf ([Was sich aufbaut](08-animation.md#was-sich-aufbaut)). Neu dabei sind Überschriften auf Produkt- und Kollektionsseiten außerhalb von „Abschnitt“-Sections (z. B. Rechner, Zeitleiste, „Passt dazu“), Überschriften der Ebene „H3“ und die kleine Überschrift (Label) über einer Überschrift, die bisher erst mit „Alle Texte“ einblendete. Text und Akzente starten jetzt an derselben Stelle wie die Überschrift (etwas früher als bisher). Wer weniger Bewegung möchte, wählt „Text-Animation“ → „Aus“ oder eine langsamere bzw. schnellere „Geschwindigkeit der Textanimation“.

### 27. November 2026 – Kleinigkeiten und Einstellungen (Händler-Rückmeldung)

**Neu**
- **Kollektion: Kopfbereich** mit mehr Layout: Bild rechts, links, über dem Text oder **als Hintergrund** (mit Überlagerung in der Hintergrundfarbe des Farbschemas, 65–95 %, damit der Text lesbar bleibt), Textausrichtung, Höhe (Nach Inhalt, Klein, Mittel, Groß), eigenes Farbschema, Anzahl der Produkte und ein eigenes Bild als Ersatz oder statt des Kollektionsbilds. Siehe [Kopfbereich gestalten](05-collections.md#kopfbereich-gestalten).
- **Countdown:** Einstellung **„Ausrichtung“** (links, mittig, rechts) mit „Ausrichtung der Gruppe übernehmen“ wie bei Überschrift und Text.
- **Vergleichstabelle** und **Produktvergleich:** **„Spaltenabstand“** und **„Zeilenabstand“**.
- **Ausverkaufte Produkte** in Rastern zeigen mit eingeschaltetem Schnellkauf einen grauen, gesperrten Knopf **„Ausverkauft“** statt keinem Knopf; die Karten einer Reihe bleiben gleich hoch.

**Behoben**
- **Wunschliefertermin am Handy (iPhone):** Das Datumsfeld ragte rechts aus dem Warenkorb. Es bleibt jetzt in der Box, der Wert steht wie in anderen Feldern links.

**Geändert**
- **Variantenwahl „Bilder (Variantenbilder)“** (Hervorgehobenes Produkt, Produktseite): Die Bildkacheln stehen in einem Raster mit etwas kleinerem Abstand; am Handy vier Bilder in einer Zeile, gleich groß. Am Desktop bleiben die Kacheln so groß wie bisher.

### 27. November 2026 – Section „Durchblick“

**Neu**
- **Section „Durchblick“** (Kategorie „Medien“, Vorlagen „Durchblick: Bild“ und „Durchblick: Muster“): ein Fenster auf einen Hintergrund – Bild, Video, Farbe oder Muster aus den Farben eines Schemas. Beim Scrollen bleibt der Hintergrund stehen oder läuft langsamer mit (Parallax), die Seite gleitet darüber; auch auf dem iPhone, ohne JavaScript. Höhe, Breite (randlos, mit Rand, Seitenbreite), Form (rechteckig, abgerundet, Bogen), Überlagerung und Farbschema für den Text einstellbar. Inhalte setzen Sie als „Platzierter Inhalt“ an eine von neun Stellen oder frei per x/y ins Fenster, am Handy wahlweise untereinander. Bei „Bewegung reduzieren“ steht der Hintergrund still. Siehe [Section „Durchblick“](08-animation.md#section-durchblick).

**Demo-Shops**
- **OSTRA:** Startseite mit einem „Durchblick“ auf die Nachfüllstation nach dem Abschnitt „Three steps to a full bottle“.

### 27. November 2026 – Gleich hohe Produktzeilen

**Geändert**
- **Produktzeilen in Set, „Häufig zusammen gekauft“, „Alle Produkte in den Warenkorb“ (Bild mit Markierungen), Schnellbestellliste (Handy) und „Erneut bestellen“** haben jetzt einen gemeinsamen Aufbau und sind alle gleich hoch: Name, darunter die Varianten, darunter Preis und Grundpreis in einer Zeile. Varianten stehen als Schalter in einer Zeile und sind mit einem Klick gewählt (vorher eine Zeile je Option mit Stift zum Aufklappen); mehrere Optionen nebeneinander, bei wenig Platz waagerecht wischbar mit Verlauf am Rand. Produkte ohne Wahl zeigen dort den Variantennamen (z. B. „500 g“). Bei mehr als zwei Optionen oder sehr vielen bzw. langen Werten erscheint stattdessen eine Auswahlliste mit allen Kombinationen. Die Produktkarte und die Schnellansicht behalten ihre Optionszeilen. Siehe [Set zusammenstellen](07-cart-and-checkout.md#set-zusammenstellen).
- **„Häufig zusammen gekauft“** und „Alle Produkte in den Warenkorb“ zeigen den Grundpreis neben dem Preis.

**Neu**
- **„Darstellung“** im Block „Set zusammenstellen“ und bei „Bild mit Markierungen“ (für „Alle Produkte in den Warenkorb“): **Zeilen** (Standard, wie bisher) oder **Kacheln** – Bild, Name (zwei Zeilen), Preis, Varianten und Menge untereinander, alle Kacheln gleich hoch, Spalten nach verfügbarer Breite (am Handy und in drei Spalten zwei nebeneinander).

**Behoben**
- **Bild mit Markierungen, „Alle Produkte in den Warenkorb“ in einer Spalte:** Das Stift-Symbol zum Wechseln der Variante stand mitten in der Zeile statt direkt hinter dem Variantennamen. Mit den neuen Schaltern gibt es das Symbol dort nicht mehr.

**Demo-Shops**
- **OSTRA:** „Everything on the shelf“ auf der Startseite zeigt die Produkte als Kacheln. Nordform (Set auf der Abo-Seite) bleibt bei Zeilen.

### 28. November 2026 – Scrollleisten, Ankündigung, Kopfzeile

**Neu**
- **Ankündigungsleiste → „Wechsel“:** „Seitlich (wischen)“ (Standard, wie bisher) oder **„Vertikal (überblenden nach oben)“** – eine Meldung auf allen Bildschirmbreiten, die nächste kommt von unten. Wahlweise **„Automatisch wechseln“** mit **„Zeit je Meldung“** (3–10 s) und Knopf zum Anhalten; hält, solange Mauszeiger oder Fokus auf der Leiste liegen, und entfällt bei „Bewegung reduzieren“. Pfeile und waagerechtes Wischen am Handy wechseln ebenso. Siehe [Ankündigungsleiste](04-header.md#ankündigungsleiste).
- **Karussell → „Fortschrittsanzeige“:** „Keine“ (Standard), „Leiste“ oder „Punkte“ – dezent unter den Folien.
- **Suche, Konto, Warenkorb → „Abstand zwischen den Aktionen“** (0–48 px, Standard 20 px wie bisher).

**Geändert**
- **Karussell:** Die Scrollleiste des Browsers ist ausgeblendet (Pfeile, Wischen, Trackpad und Tastatur bleiben). Ohne JavaScript bleibt sie.
- **Warenkorb-Drawer:** nur noch eine Scrollleiste – die Liste der Positionen scrollt mit einer schmalen, dezenten Leiste; der Drawer selbst scrollt nicht mehr. Dieselbe Leiste im mobilen Menü und im Filter.
- **Untermenüs „Liste wie Auswahlfelder“ und „Nach Inhalt, unter dem Menüpunkt“:** sitzen jetzt direkt unter dem Menüpunkt statt unter der Kopfzeile; beim Überfahren schließt nichts mehr auf dem Weg ins Untermenü.

**Behoben**
- **Mega-Menü „Nach Inhalt, unter dem Menüpunkt“** ragte auf kleinen Desktops (etwa 1024–1280 px) rechts aus dem Fenster und schnitt die Hervorhebungsspalte ab. Es bleibt jetzt im Fenster (rechts bündig, wenn ab dem Menüpunkt kein Platz ist), die Spalten werden bei Bedarf schmaler. Auch die Liste von Land/Sprache hält jetzt den Seitenrand ein.

### 27. November 2026 – Linien-Motive

**Neu**
- **14 neue Linien-Motive** für „Linien-Grafik“, „Dekor“ und die Dekor-Ebene des Abschnitts: Kreis um ein Wort, Doppelte Unterstreichung, Zickzack-Linie, Funkeln (drei Sterne), Häkchen im Kreis, Lupe, Herz, Geschenk, Sprechblase, **Brief** (für Newsletter und Kontakt), Kalenderblatt mit Häkchen, Paket mit Bewegungslinien, Füllstand (die Linie im Glas steigt beim Zeichnen) und Uhr. Die Auswahl „Motiv“ ist jetzt nach Zweck geordnet: Hervorheben, Hinweisen, Stimmung, Kommunikation, Struktur, Abo und Nachfüllen. Siehe [Motive nach Zweck](08-animation.md#akzente).

**Behoben**
- **„Pfad mit Punkten“ mit „Punkt läuft entlang“:** Der Punkt lief am Ende etwas über den letzten Kreis hinaus; er bleibt jetzt genau in dessen Mitte stehen.

**Geändert**
- **Glattere Kurven:** „Geschwungener Pfeil“ hat eine gleichmäßig gerundete Schleife ohne Dellen, die Pfeilspitze folgt der Richtung am Linienende. „Dampf-Kringel“ rollen sich ohne Knick ein (vorher setzte die Einrollung rückwärts an), „Höhenlinien“ laufen ohne kleine Ecken. Form und Größe bleiben sonst gleich.

### 27. November 2026 – Endlos-Wischen, Demo-Inhalte

**Behoben**
- **Ankündigungsleiste am Handy (iPhone):** Nach der letzten Meldung blieb die Leiste beim ersten Wischen manchmal stehen und ging erst beim zweiten Wischen zur ersten Meldung. Der unsichtbare Sprung von der Kopie auf die Meldung wartet jetzt, bis die Leiste wirklich ruht (Finger gelöst, Meldung eingerastet). Ohne sichtbare Bewegung, auch mit „Bewegung reduzieren“.

**Demo-Shops**
- **Nordform:** Der Countdown der Abo-Woche (Startseite und Aktionsseite) läuft einmalig bis 31.12.2026, 23:59 Uhr, statt jede Woche neu zu starten; die Aktionsbedingungen nennen dieses Datum. Englische Ankündigung kürzer: „Subscription week: extra 5% off“.
- **OSTRA:** Logo-Leiste „Gelesen in“ mit erfundenen Zeitschriften von Startseite und „Über uns“ entfernt. Die Hervorhebung „So funktioniert Nachfüllen“ im Mega-Menü zeigt jetzt die Pumpflasche mit Nachfüllbeutel.

### 27. November 2026 – Händler-Rückmeldungen

**Geändert**
- **Ankündigungsleiste am Handy:** Text, Pfeil, Gutscheincode und Kopierknopf stehen mittig, auch wenn die Meldung umbricht; der Code beginnt in einer neuen Zeile nicht mehr eingerückt, der Pfeil bricht nie allein um. Code und Knopf sind etwas schmaler, damit eine Meldung mit Code meist in zwei Zeilen passt. Mehrere Meldungen lassen sich endlos wischen – nach der letzten kommt wieder die erste und umgekehrt –, zwei kleine Pfeile links und rechts blättern ebenso (auch ohne Wischgeste bedienbar). Keine automatische Bewegung. Am Desktop bleibt die Leiste unverändert.
- **Theme-Editor, „Hinweise „Nur im Editor sichtbar“ zeigen“ aus:** Blöcke ohne Inhalt (z. B. „Kaufoptionen“ bei einem Produkt ohne Abo-Pläne, „Info-Popup“ ohne Inhalt, „Kennzahlen“ ohne Werte) lassen keinen leeren Abstand mehr in der Vorschau – sie sieht aus wie der Shop. Der Hinweis „Erscheint, wenn das Produkt Abo-Pläne hat“ der Kaufoptionen folgt jetzt ebenfalls dieser Einstellung.
- **Demo Nordform:** kürzere Ankündigung „Abo-Woche: 5 % extra aufs erste Abo“.

### 27. November 2026 – Abo im Warenkorb ändern, Plannamen übersetzen

**Neu**
- **Warenkorb: „Abo ändern“.** Abo-Positionen bieten unter dem Plannamen dieselbe Auswahl wie „Als Abo bestellen“: anderer Lieferrhythmus oder zurück zum Einmalkauf, mit „Übernehmen“. Siehe [Abo im Warenkorb](10-subscriptions.md#6-abo-im-warenkorb).
- **Theme-Einstellungen → Produktdaten → „Abo-Pläne mit eigenem Text benennen“** (standardmäßig aus): zeigt Plannamen in der Sprache der Seite, z. B. „Alle 3 Wochen · 15 % Rabatt“, statt des Namens aus der Abo-App. Checkout und Bestellbestätigung zeigen weiter den App-Namen; wie Sie ihn übersetzen, steht unter [Plannamen in der Sprache des Shops](10-subscriptions.md#plannamen-in-der-sprache-des-shops).

### 27. November 2026

Editor-Erlebnis und Abwärtskompatibilität (unabhängiges Review vom 27. November).

**Bitte prüfen**
- **Ausrichtung von Text, Überschrift, Linien-Grafik, Linien-Animation, Zähler-Leiste und Dekor (im Inhalt):** Die Einstellung heißt jetzt **„Ausrichtung der Gruppe übernehmen“** und wirkt nur noch, wenn der Block in einer Gruppe steht. Blöcke direkt im Abschnitt, in Spalten, Tabs oder Karussell zeigen wieder ihre eigene Ausrichtung – so wie vor dem 25. November. Eine Überschrift, die Sie früher mittig gestellt hatten, steht dort also wieder mittig. **In einer Gruppe** folgen diese Blöcke weiter der Gruppe, auch wenn sie vor dem 25. November angelegt wurden. Stand ein solcher Block bewusst anders als seine Gruppe (z. B. eine mittige Überschrift oder eine mittige Linien-Grafik in einer linksbündigen Gruppe), nehmen Sie den Haken „Ausrichtung der Gruppe übernehmen“ heraus; Ihre eigene Ausrichtung ist gespeichert und gilt dann wieder. Die eigene Ausrichtung ist jetzt immer sichtbar. Siehe [Gruppe und Spalten](03-sections-and-blocks.md#gruppe-und-spalten).
- **Linke Gruppe in einer mittigen oder rechten Gruppe:** Mehrzeiliger Text darin steht jetzt links (vorher erbte er die Mitte der äußeren Gruppe).

**Neu**
- **Zähler-Leiste:** eigene Ausrichtung auch „Am Ende“.
- **Laufband:** Geschwindigkeit „Schnell“ wie bei der Logo-Leiste.
- **Dekor:** Mit „Nur Desktop“ oder „Nur Handy“ zeigt der Theme-Editor in der anderen Vorschau einen Hinweis statt nichts. Neuer Handbuch-Abschnitt [Block „Dekor“](08-animation.md#akzente).
- **Kachel-Hintergrund mit eigener Farbe:** Die Schrift in der Kachel wird automatisch Schwarz oder Weiß, je nachdem, was besser lesbar ist.

**Geändert**
- **Konto in der Kopfzeile:** Shopifys Konto-Komponente steht jetzt auch für abgemeldete Besucher sofort in der Kopfzeile (bisher erst beim ersten Zeigen, Fokussieren oder Antippen). Aussehen und Bedienung bleiben gleich; Shopify lädt seine Anmelde-Skripte dafür schon beim Seitenaufruf. Wer das bisherige Verhalten möchte, setzt im Block „Suche, Konto, Warenkorb“ den Haken **„Konto erst bei Bedarf laden“**. Siehe [Konto, Warenkorb](04-header.md#konto-warenkorb).
- **Editor:** „Icon mit Text“ mit Überschriften Icon, Inhalt, Anordnung und Kachel; „Bild mit Markierungen“ sagt durchgehend „Legende“ („Spalten der Legende“ erscheint nur, wo es wirkt); Dekor blendet Motiv, Strichstärke, Spiegeln und Wiederholungen bei eigener Grafik aus; Gruppe „Nebeneinander“ mit „Volle Breite nutzen“ behandelt die ausgeblendete Ausrichtung als „links“. Info-Texte nennen wieder, dass ein Pflicht-Liefertermin die Express-Bezahlknöpfe und „Jetzt kaufen“ ausblendet, was „Hover und Buttons“ tut, wie das Karussell automatisch weiterblättert und dass die Sprachwahl in der Ankündigungsleiste die Section „Ankündigungsleiste“ braucht.

**Nachgetragen (seit 25./26. November, bisher nicht genannt)**
- **Scroll-Story:** Ohne eigene Einstellung wechseln die Folien jetzt „auf einmal“ statt fließend, und die Seite rastet auf ganzen Folien ein. Wer das bisherige Verhalten möchte, wählt im Abschnitt unter „Wechsel“ „Mit dem Scrollen“ und nimmt „An Folien einrasten“ heraus.
- **Tabs:** Der Abstand unter dem Text und zwischen Blöcken im Tab ist größer (Standard „mittel“ statt „klein“); einstellbar je Tab unter „Abstand nach unten“.
- **Leerraum in einer Gruppe „Nebeneinander“:** wird automatisch zum waagerechten Abstand (vorher Höhe). Für die alte Wirkung „Richtung“ auf „Vertikal (Höhe)“ stellen.

### 26. November 2026

Prüfdurchgang der Demo-Shops (Handy und Desktop, Chrome und Safari).

**Geändert**
- **Warenkorb:** Die kurze Lieferzeitleiste bei Abo-Positionen benennt die Punkte („Bestellt“, „2. Lieferung“, „3. Lieferung“) und rechnet wie die Produktseite ab dem Bestelltag. Bei mehreren Abo-Plänen stehen die Pläne als Liste untereinander, Intervall und Rabatt bleiben am Handy ganz lesbar. Siehe [Abo](10-subscriptions.md#6-abo-im-warenkorb).
- **Lieferzeitleiste der Produktseite:** 2. und 3. Lieferung ab dem Bestelltag plus Intervall (vorher ab der ersten Ankunft) – dieselben Termine wie im Warenkorb.
- **Button „Nach oben“:** auf der Produktseite am Handy erst zusammen mit der fixierten Kaufleiste, damit er im Kaufbereich keine Preise verdeckt.
- **Tabs:** Passen die Reiter nicht in die Breite, laufen sie am Rand in einem Verlauf aus – man sieht, dass die Leiste weiterscrollt.
- **Seitennavigation** (Zurück, Seitenzahlen, Weiter) jetzt überall gestaltet: Schnellbestellung, Blog, Kommentare.
- **Zahlen mit Einheit** („300 ml“, „etwa 15 g“) brechen in Kaufleiste, Vergleichstabelle, Kennzahlen und Warenkorb nicht mehr um.
- **Filter am Handy:** „Ergebnisse anzeigen“ und „Alle zurücksetzen“ einzeilig; passen sie nicht nebeneinander, steht der Link darunter.
- **Video-Reels:** Weniger Reels als Plätze je Ansicht stehen mittig statt mit leerer Spalte.
- **Suche:** In Safari kein zweites Löschsymbol neben dem Schließen-Kreuz; Einfügefeld der Schnellbestellung mit 16 px (kein Zoom auf dem iPhone).

Rückmeldungen vom Handy (Runde Z, Warenkorb und Produktlisten mit Häkchen).

**Neu**
- **Bild mit Markierungen:** **„Legende anzeigen“** (Standard an). Aus: keine nummerierte Liste, die Punkte öffnen ihre Karte auch am Handy am Bild. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md).
- **Warenkorb:** Bietet ein Produkt mehrere Abo-Pläne, wählt man den Plan vor dem Wechsel aus (kompakte Auswahl mit Ersparnis, „Übernehmen“). Siehe [Abo](10-subscriptions.md#6-abo-im-warenkorb).

**Geändert**
- **„Häufig zusammen gekauft“ und „Alle Produkte in den Warenkorb“:** größere Bilder, Bild und Titel führen zum Produkt, Preis unten rechts, kompaktere Variantenwahl.
- **Bild mit Markierungen:** Legende ohne „Ansehen“ – der ganze Eintrag ist ein Link.

Rückmeldungen vom Handy (Runde Y2, Kollektion und Produktseite).

**Neu**
- **Profil-Skalen:** **„Skalenbreite“** (Automatisch, Schmal, Volle Breite). Punkte verteilen sich über die Skala, der erste und der letzte Punkt stehen über den Beschriftungen der Enden („Mild“ – „Herb“). Siehe [Produktdaten](09-product-data.md#profil-skalen).

**Geändert**
- **Kollektion am Handy:** „Filter“ und „Sortieren nach“ stehen nebeneinander, darunter mittig die Zahl der Produkte. Auf großen Bildschirmen unverändert.
- **Brecher-Kachel:** lange Knopftexte brechen ausgewogen und zentriert um.
- **Abholung im Geschäft:** „Abholbereit in“ mit Linie und mehr Abstand zur Zeile darüber; Text und Abholzeit laufen als ein Absatz.
- **Fixierte Kaufleiste:** mehr Innenabstand unten (auch für den sicheren Bereich des iPhones).
Rückmeldungen vom Handy (Runde Y, Abstände und Darstellung).

**Geändert**
- **Hintergrundvideo:** Startet der Browser das Video nicht von selbst (z. B. iPhone im Stromsparmodus), erscheint der Knopf als Abspielknopf und startet es per Tippen. Der eigene Start-Knopf von iOS über dem Video ist ausgeblendet. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#das-prinzip).
- **Tabs:** Auf Touch-Geräten verdeckt keine Scrollleiste mehr den Balken unter dem gewählten Reiter; die Reiterleiste bleibt wischbar.
- **Seiteninhalt und Blogbeitrag:** Zwischenüberschriften im Text bleiben am Handy kleiner als der Seitentitel.
- **Aufzählungen in mittig ausgerichtetem Text** stehen linksbündig; die Liste als Ganzes bleibt mittig.
Rückmeldungen vom Handy (Runde Y, Warenkorb, Ankündigung, Laufband).

**Neu**
- **Laufband und Logo-Leiste:** Der Pause-Knopf ist jetzt ein Symbol; Theme-Einstellungen → „Animation“ → „Laufband“ → „Schalter zum Anhalten“ (Symbol oder Text).

**Behoben**
- **Laufband und Logo-Leiste** liefen nach „Anhalten“ und „Abspielen“ nicht weiter.
- **Ankündigungsleiste** ließ sich am Handy senkrecht verschieben. Mit Gutscheincode ist sie wieder zwei- statt dreizeilig: „Kopieren“ ist ein Symbol.

**Geändert**
- **Warenkorb:** Bei „Punkt ohne Zahl“ steht hinter „Warenkorb“ (Drawer, Warenkorbseite) jetzt eine Blase mit der Anzahl. Der Abo-Hinweis ist kurz mit Symbol („Als Abo bestellen“), die Geschenkoptionen sind aufklappbar.
Rückmeldungen vom Handy (Runde Y, Listen und kleine Blöcke).

**Neu**
- **Logo-Leiste:** **„Ausrichtung“** links, mittig (Standard) oder rechts.
- **Icon mit Text:** Richtung **„Icon neben Überschrift, Text darunter“**.

**Geändert**
- **Set zusammenstellen** und **Schnellbestellliste:** am Handy eine kompakte Zeile Bild – Name und Preis – Menge mit größerem Bild; die Schnellbestellliste zeigt den Preis nur einmal (auch bei Gutschein-Nennwerten).
- **Termine:** Uhrzeit auf einer Linie mit dem Datum; im Kalender ist der ganze Tag mit Termin antippbar und springt zum Eintrag.

**Behoben**
- **Schnellbestellliste** mit Quelle Kollektion: Fehlermeldung „not paginateable“ statt der Seitennavigation.
- **Logo-Leiste:** Logos am iPhone nicht mittig.

Rückmeldungen aus dem Theme-Editor (Runde X, Editor-Komfort).

**Neu**
- **„Erneut bestellen“** und **„Zuletzt angesehen“:** **„Im Editor mit Beispieldaten zeigen“** (Standard aus) – im Theme-Editor erscheinen Beispielprodukte aus Ihrem Shop, damit Sie die Gestaltung sehen. Im Shop nie.

**Geändert**
- Vorlagen im Block-Picker heißen jetzt **„Gruppe: untereinander“** / **„Gruppe: nebeneinander“** (vorher „Elemente untereinander/nebeneinander“) und **„Info-Popup: Tabelle“**, **„Info-Popup: Dosiertabelle“**, **„Info-Popup: Größentabelle“**. Die Suche nach „Gruppe“ bzw. „Info-Popup“ findet sie.
- Handbuch: [warum sich ein Block nicht in eine Gruppe ziehen lässt](03-sections-and-blocks.md#bestehenden-block-in-eine-gruppe-oder-spalte-verschieben).

Rückmeldungen aus dem Theme-Editor (Runde X, Darstellung und Layout).

**Neu**
- **Leerraum:** Einstellung **„Richtung“** – in einer Gruppe „Nebeneinander“ wird er automatisch zum waagerechten Abstand. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#gruppe-und-spalten).
- **Herkunftskarte:** **„Kartenhöhe“** (Automatisch, Niedrig, Mittel, Hoch).
- **Blogbeiträge** („Erster Beitrag groß“) und **Hervorgehobenes Produkt:** **„Aufteilung Bild / Inhalt“**, damit Bild und Text bündig mit Spalten darunter abschließen. Der Standard bleibt wie bisher.

**Geändert**
- **Parallax** läuft jetzt auch in Firefox und älterem Safari. Im Block „Bild mit Text“ wirkt „Parallax: An“ auch bei ausgeschalteten Animationen (nie bei „Bewegung reduzieren“).
- **Bild mit Markierungen:** **„Spalten der Produktliste“** (vorher „Produkte am Desktop“) mit 1, 2 oder 3 Spalten, bei jeder Anordnung und auch für „Alle Produkte in den Warenkorb“.

### 25. November 2026

Rückmeldungen aus dem Theme-Editor (Runde W).

**Neu**
- **Icons im Block „Text“:** optional ein Icon über oder links neben dem Text – aus der Icon-Bibliothek, als eigenes Bild oder als Freitext (z. B. „01“, mit Schriftgröße, Schrift, Stärke und Farbe). **„Icon mit Text“** hat dieselbe Auswahl und richtet das Icon oben, mittig oder unten zum Text aus. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#text).
- **Gruppe:** horizontale Ausrichtung als Knöpfe (links, mittig, rechts) wie bei Text und Überschrift. **„Volle Breite nutzen“** ersetzt „Verteilen“ (Ihre Einstellung bleibt erhalten).
- **„Ausrichtung wie Gruppe“** (Standard an) in „Text“, „Überschrift“, „Linien-Grafik“, „Linien-Animation“, „Zähler-Leiste“ und „Dekor“ (im Inhalt): Der Block übernimmt die Ausrichtung der Gruppe; erst ohne Haken wählen Sie eine eigene. Siehe [Gruppe und Spalten](03-sections-and-blocks.md#gruppe-und-spalten).
- **Produktfinder → Antwort:** vertikale Ausrichtung der Auswahlfelder. **Bild mit Markierungen:** Produkte am Desktop in 2 Spalten. **Vorteilsliste:** nebeneinander in 2 oder 3 Spalten, Icon und Text zentriert. **Tab:** Abstand nach unten (Standard mittel). **Logo-Leiste:** weiches automatisches Durchlaufen für lange Listen (hält beim Überfahren an, still bei „Bewegung reduzieren“).
- **Produktkarten:** Profil-Skalen (z. B. Duft, Textur), Grundpreis und „Vergleichen“ lassen sich je Block abschalten – in „Produkte aus Kollektion“ (auch in Tabs), „Kollektion: Produktliste“, Suche, „Inhaltsstoff: Produkte“, „Zuletzt angesehen“, Produktfinder und „Produktempfehlungen“. Siehe [Kollektionen](05-collections.md#produktkarten).
- **„Kachel-Hintergrund“** für Reels, Inhaltsstoffe im Fokus, Zeitleisten-Einträge, Routine-Schritte, Zähler, Vorteile der Vorteilsliste und „Icon mit Text“: „Keiner“ (Standard, wie bisher), „Wie Sektionshintergrund“ oder eigene Farbe – damit Dekor die Schrift nicht unlesbar macht. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#das-prinzip).
- **Kauf-Buttons:** Stil des Knopfs „Jetzt kaufen“ wählbar – „Umriss“ (Standard), „Fläche“ oder „Shopify-Standard“; Ecken und Höhe wie die Theme-Buttons. Siehe [Warenkorb und Checkout](07-cart-and-checkout.md#dynamische-checkout-buttons).
- **Text-Hervorhebung überall:** `[[…]]` markiert Wörter jetzt in allen Überschriften und Texten der Blöcke und Abschnitte, nicht nur in Überschrift, Text und Zitat. In Alternativtexten und Namen für Screenreader fallen die Klammern weg. Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#das-prinzip).
- Theme-Einstellung **„Hinweise „Nur im Editor sichtbar“ zeigen“** (Layout → Theme-Editor, Standard an).

**Geändert**
- „Jetzt kaufen“ erscheint ohne eigene Einstellung als Umriss statt im Shopify-Standard, damit „In den Warenkorb“ der auffälligste Knopf bleibt.
- „Hover und Buttons“ (Theme-Einstellungen → „Animation“) wirkt jetzt auch auf Primär-Buttons wie „In den Warenkorb“: Die Fläche läuft beim Überfahren ein.
- „Linien-Grafik“, „Linien-Animation“, „Zähler-Leiste“ und „Dekor“ (im Inhalt), die Sie vor diesem Update angelegt haben, folgen jetzt der Ausrichtung der Gruppe. Stand ein solcher Block bewusst anders als seine Gruppe (z. B. eine Linien-Grafik mittig in einer linksbündigen Gruppe), nehmen Sie den Haken „Ausrichtung wie Gruppe“ heraus. Die Vorlagen der Stile sind angepasst. (Seit 27. November gilt das nur noch in Gruppen, siehe dort.)
- Die Demo-Shops zeigen Beispiel-Bewertungen, damit die Sterne an Karten und Produktseite sichtbar sind.

**Entfernt**
- Effekt **„Linie zum Warenkorb“** (Theme-Einstellungen → „Animation“).

**Behoben**
- Primär-Buttons (z. B. Warenkorb im Stil Pumice) wurden beim Überfahren hell bis weiß und unlesbar. Die Fläche wird jetzt immer etwas dunkler, der Text bleibt lesbar.
- Eine Überschrift wie `[[Morgenroutine]]` zeigte in der Vorschau `Morgenroutine<!--hl-end-->`.
- Der Knopf zum Anhalten eines Hintergrundvideos steht nur noch da, wenn er etwas bewirkt (nicht, wenn der Browser das Video selbst angehalten hat oder nicht abspielen lässt).

### 24. November 2026

**Neu**
- Theme-Einstellung **„Warenkorb nach dem Hinzufügen“**: Seitenleiste (wie bisher), Hinweis unter der Kopfzeile oder Warenkorbseite. Siehe [Warenkorb](07-cart-and-checkout.md#warenkorb-nach-dem-hinzufügen).
- **„Proben in Produktlisten ausblenden“** (Standard an): Gratisproben erscheinen nicht mehr in Kollektionen, Suche und Empfehlungen.
- Mengenregeln und Mengenpreise aus Shopify B2B auf der Produktseite und im Warenkorb.
- Block **„Linien-Grafik“** und Gruppe **„Dekor“** im Abschnitt: 13 Linien-Motive, die beim Scrollen entstehen, mitlaufen, wandern, sich drehen oder einen Punkt entlangführen – ohne Layout-Sprung, bei „Bewegung reduzieren“ still. Siehe [Animation](08-animation.md#akzente).

**Verbessert**
- Warenkorb: Änderungen treffen immer die richtige Position, auch wenn der Warenkorb in einem zweiten Tab geändert wurde. Nach „Zurück“ im Browser zeigt der Warenkorb den aktuellen Stand. Abo-Wechsel im Warenkorb nimmt einen Plan der gewählten Variante; Fehler erscheinen an der Position. Fehlermeldungen ohne Text von Shopify zeigen einen verständlichen Hinweis. Die Stufe „Kostenloser Versand“ entfällt, wenn nichts versendet wird (z. B. nur Gutscheine).
- Block **„Zähler-Leiste“**: Kennzahlen ohne Produktbezug mit Wert und Beschriftung, optional hochzählend beim Erscheinen (nie bei „Bewegung reduzieren“). Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#vorteile-vergleich).
- **Countdown** mit wiederkehrendem Ende: jede Woche, jedes Monatsende oder alle N Tage ab einem Datum – Aktionen laufen nicht mehr ab.
- **Blogbeiträge**: Darstellung „Raster“, „Liste“ oder „Erster Beitrag groß“ und feste Spaltenzahl.
- **Set zusammenstellen**: bis zu 50 Produkte mit „Weitere anzeigen“; feste Variante je Produkt (erste verfügbare oder per Optionswert).
- Abschnitte: Breite **„Schmal (Lesebreite)“** und **„Sprungmarke“** (auch in „FAQ“ und „Aufklappbare Inhalte“), damit Buttons auf Abschnitte verlinken können.
- Überschriftenebene wählbar in „FAQ“, „Aufklappbare Inhalte“, „Zeitleiste“, „Produktfinder“, Tab, Scroll-Story-Folie und Inhaltsstoff im Fokus.
- Produkte aus Kollektion: **„Bilder der ersten Reihe“** (Automatisch / Sofort / Verzögert).

**Verbessert**
- Inhaltsstoff-Lexikon und „Inhaltsstoff: Produkte“ berücksichtigen bis zu 250 Einträge bzw. Produkte (vorher 50); Buchstaben mit Akzent (É, Å) stehen beim Grundbuchstaben.
- Beschreibung eines Inhaltsstoffs als Rich-Text oder mehrzeiliger Text wird überall gleich dargestellt.
- Stumme Endlos-Videos starten erst, wenn Bewegung erlaubt ist, und halten außerhalb des Sichtfelds an; Vimeo ohne Tracking (`dnt`).
- Vollbild der Produktgalerie: vergrößerten Ausschnitt mit den Pfeiltasten verschieben. Videos und 3D-Modelle halten beim Weiterblättern an.
- Leere Blöcke (FAQ, Zeitleiste, Produktfinder, Pflichtangaben) erscheinen im Shop nicht mehr; im Editor erklärt ein Hinweis, was fehlt.
- Erneut bestellen: Liste und Knopf nutzen dieselben Positionen; Produkte, die es nur im Abo gibt, sind markiert und werden nicht hinzugefügt.

### 23. November 2026

**Neu**
- Block **„Reichweitenrechner“**: Kunden tragen ihren Verbrauch pro Tag oder Woche ein und sehen, wie lange eine Packung reicht, dazu das passende Abo-Intervall mit Knopf „Dieses Intervall wählen“. Auch im Block „Hervorgehobenes Produkt“ (Schalter „Reichweitenrechner anzeigen“). Siehe [Abo](10-subscriptions.md).
- Block **„Ersparnisrechner“**: Abo gegenüber Einzelkauf, hochgerechnet auf ein Jahr, optional mit „Weniger Verpackung“ aus einem Metafeld. Teilt den Verbrauch mit dem Reichweitenrechner.
- Beide Blöcke in den Produktvorlagen der Stile Refill, Mortar und Pumice.
- Block **„Profil-Skalen“**: Eigenschaften wie Geschmack, Textur oder Löslichkeit als Kästchen, Punkte oder Balken („3/5“), aus dem Metafeld `custom.profile` (JSON oder Text) oder aus Einträgen im Editor; optional als Kurzfassung auf Produktkarten. Siehe [Produktdaten](09-product-data.md#profil-skalen).
- Block **„Routine mit Produkten“**: Schritte mit Zeitpunkt, Text und verknüpftem Produkt, Gesamtpreis und „Alle in den Warenkorb“ (ausverkaufte werden übersprungen). Siehe [Produktseite](06-product-page.md#routine-mit-produkten).
- **Gratisprobe im Warenkorb**: Ab einem Bestellwert eine Probe aus einer Kollektion wählen; neue Stufe „Gratisprobe“ im Fortschrittsbalken, automatisches Entfernen unter der Schwelle. Siehe [Warenkorb](07-cart-and-checkout.md#gratisprobe-im-warenkorb).
- Stile: Mortar zeigt ein Geschmacksprofil und ein Tee-Ritual, Pumice Textur/Duft und eine Gesichtsroutine, Refill Löslichkeit/Geschmack und eine Morgen-/Abendroutine.

### 22. November 2026

**Neu**
- Kopfzeile: Logo-Größe nach **Höhe** statt Breite (Block „Logo“ → „Logo-Größe nach“): „Logo-Höhe Desktop“ (32 px), „Logo-Höhe Handy“ (28 px) und „Logo-Höhe beim Kleben“ (28 px); die Breite folgt dem Seitenverhältnis. Quadratische Scroll-Logos werden damit nicht mehr zu groß. „Breite (bisher)“ bleibt wählbar.
- Kopfzeile: Suche, Konto und Warenkorb einzeln als „Text“, „Symbol“ oder „Symbol und Text“ (Block „Suche, Konto, Warenkorb“ → „Darstellung“, ab 990 px; am Handy Symbole).
- Warenkorb: **„Anzahl im Warenkorb“** unter Theme-Einstellungen → „Warenkorb“ – „Automatisch“ (wie bisher), „In Klammern (2)“, „Blase mit Zahl“, „Punkt ohne Zahl“, „Nur Zahl“; Farbe der Blase aus dem Farbschema oder den Markenfarben. Gleich in Kopfzeile, Drawer-Titel und Warenkorbseite.
- Markenfarben auch für „Hintergrund/Text beim Kleben“ (Kopfzeile) und „Hervorgehobene Menüpunkte“ (Menü).
- **Buttons:** neuer Stil „Tertiär“ und „Button-Größe“ („Normal“, „Klein“) im Block „Button“, in Scroll-Story-Folien und beim Link „Alle Beiträge“; Aussehen des Tertiär-Buttons (Text mit Pfeil oder getönte Fläche, Farbe aus Schema oder Markenfarben) unter Theme-Einstellungen → „Buttons“.
- Blogbeiträge: Link „Alle Beiträge“ ein/aus, eigener Text, als Button mit Stil und Größe.
- Fußzeile: Stil der Spaltenüberschriften (Farbe, Schrift, Größe, fett, Versalien) im Abschnitt „Fußzeile“.
- Button „Nach oben“: Farbe, Schrift, fett und Größe (S/M/L) unter Theme-Einstellungen → „Layout“.
- Produktkarten: „Titelfarbe beim Überfahren“ auch in den Markenfarben.
- Produktkarten: „Titel beim Überfahren unterstreichen“ und „Titelfarbe beim Überfahren“ (Akzent, Text oder Sekundärtext aus dem Farbschema) unter Theme-Einstellungen → „Produktdaten“ → „Produktkarten“. Voreinstellung wie bisher.
- Kopfzeile: Land und Sprache im neuen Stil „Knopf mit Liste“. Neue Einstellung „Darstellung“ im Block „Suche, Konto, Warenkorb“: „Ein Knopf, zwei Spalten“ (Standard, Knopf „DE · EUR / DE“), „Zwei Knöpfe“ (wie in der Fußzeile), „In der Ankündigungsleiste“ oder die bisherige Darstellung als Panel. Im mobilen Menü öffnet die Fläche „Land und Sprache“ dieselbe Liste als Blatt von unten.
- Menü: neue Einstellung „Darstellung der Untermenüs“ – „Automatisch“ (Standard: einfache Untermenüs als schlanke Liste unter dem Menüpunkt, sonst Mega-Menü), „Klassisch: Mega-Menü“ oder „Liste wie Auswahlfelder“. Im Mega-Menü haben Linkzeilen ohne große Bilder jetzt dieselbe Fläche beim Überfahren.
- Theme-Einstellungen **„Markenfarben“**: fünf feste Farben (Akzent 1, Akzent 2, Aktion / Sale, Hervorhebung, Erfolg / Siegel). Blöcke mit Farbwahl – „Badge“, Badge-Farben unter „Produktdaten“, Streichpreis im Block „Preis“ – bieten „Schema-Farbe“, die Markenfarben und „Eigene Farbe“ an.
- **Preisfarben** unter „Markenfarben“ → „Preise“: Farbe für Angebotspreis und Streichpreis auf Produktseite, Produktkarten und im Warenkorb. Die Angebotsfarbe erscheint nur, wenn ein Streichpreis daneben steht; zu schwache Kontraste gleicht das Theme je Farbschema aus.
- Abschnitt „Produktempfehlungen“: „Abstand oben und unten“ und „Breite“ wie die übrigen Abschnitte.
- Zitat und Karussell: „Schriftgröße“ (S–XL) und „Schriftdicke“ (normal/fett) der Zitate; im Karussell für alle Zitate, im Zitat einzeln.
- „Inhaltsstoffe im Fokus“: Schalter „Linie über jedem Inhaltsstoff“.
- Fußzeile: „Länder in der Auswahl“ und „Ländercodes“ im Block „Untere Leiste“ (Positiv-/Negativliste wie in der Kopfzeile).

**Verbessert**
- Optionszeilen (Karte, Set, „Häufig zusammen gekauft“, Schnellansicht): bleiben nach der Wahl offen, bis Sie sie mit × oder Escape schließen; Screenreader melden den neuen Wert. Neues Bearbeiten-Symbol, Fläche dahinter folgt „Ecken“.

**Geändert**
- Stil Refill: Farbschema 2 heißt jetzt „Fläche“ (kühles Hellgrau für Abschnittswechsel), Schema 3 „Hellblau“ (leiser Akzent). Eigene Anpassungen an den Schemata bleiben erhalten.

**Behoben**
- „Bild mit Text“ (z. B. Aufmacher der Startseite): Die Textfläche übernimmt jetzt das Farbschema des Abschnitts. Ein eigenes Schema gibt es mit „Eigenes Farbschema für die Textfläche“.
- Kennzahlen und Kennwerte der Anwendung: lange Werte wie „1 gestrichener Messlöffel“ werden schrittweise kleiner und brechen notfalls um, statt überzulaufen.
- Hinweise, die nur im Theme-Editor erscheinen, sehen überall gleich aus und tragen die Marke „Nur im Editor sichtbar“.
- Brecher-Kachel: Der Knopf steht unter der Fläche, so hoch und so gestaltet wie „In den Warenkorb“ der Produktkarten und auf einer Linie mit ihnen.

### 21. November 2026

**Neu**
- Fußzeile: Land und Sprache als kompakte Knöpfe („Deutschland · EUR €“, „Deutsch“), die eine Liste nach oben öffnen (wie in der Kopfzeile, mit Suche ab neun Ländern und Flaggen; am Handy als Blatt von unten). Kein „Übernehmen“ mehr nötig, gewechselt wird per Klick auf einen Eintrag. Neue Einstellung „Flaggen anzeigen“ im Block „Untere Leiste“.
- Auswahllisten (Sortierung, Variantenliste ohne JavaScript, Land/Sprache ohne JavaScript) im Stil der Aufklapper: Fläche mit kleinem Label im Feld und Pfeil im hellen Punkt; am Handy weiter die gewohnte Systemauswahl.
- Aufklapper in neuem Stil (Akkordeon, FAQ, aufklappbare Produkt-Blöcke): jeder Eintrag als Fläche mit Plus/Minus-Punkt, geöffnet farbig hinterlegt; Rundung folgt „Ecken“, Farben dem Farbschema; dezente Animation beim Öffnen.
- Theme-Einstellung **„Anrede der Kundschaft“** (Theme-Einstellungen → „Sprache und Texte“): Shop-Texte persönlich (du) oder förmlich (Sie); gilt für alle Sprachen mit Höflichkeitsform (u. a. Deutsch, Französisch, Italienisch, Spanisch, Niederländisch, Polnisch, Tschechisch, Portugiesisch).
- **Sieben neue Sprachen** für Shop- und Editor-Texte: Niederländisch, Dänisch, Schwedisch, Finnisch, Polnisch, Tschechisch, Portugiesisch (Portugal). Damit 12 Sprachen; vor dem Einsatz von Muttersprachlern gegenlesen lassen.
- Warenkorbseite am Handy: Kasse-Leiste mit Zwischensumme und „Zur Kasse“, solange die Positionen durchlaufen.
- Warenkorb: Abo-Positionen mit kurzer Lieferzeitleiste („Heute · 21.12. · 20.01.“) und durchgestrichenem Preis ohne Abo; Stückpreis „je …“ ab Menge 2; Bestandsgrenze direkt am Mengenfeld („Nur noch 4 Stück verfügbar.“).
- Statusfarben (Erfolg, Hinweis, Fehler) passen sich je Farbschema an und bleiben auch auf dunklen Schemata lesbar.
- „Hervorgehobenes Produkt“: Galerie als Slider mit Vorschaubildern (neuer Standard) oder Raster.
- „Blogbeiträge“: Einstellung „Blog-Titel als Überschrift“.
- 404-Seite mit Knopf „Zur Suche“.
- Neue Video-Blöcke starten mit einem Beispielvideo von Shopify; die Logo-Leiste zeigt im Editor ein Logo-Symbol als Platzhalter.

**Verbessert**
- Editor: rund 20 Einstellungen erscheinen erst, wenn sie wirken (Warenkorb-Stufen, Hervorhebung im Mega-Menü, Brecher-Kachel, Scroll-Story, Kennzahlen in Produktrastern). Produktkarten-Einstellungen neu gegliedert („Kaufen auf Produktkarten“), „Bild beim Überfahren“ heißt jetzt „Bildbewegung beim Überfahren“.
- Live-Suche: steht erst ab 1200 px fest in der Kopfzeile, darunter und bei Platzmangel klappt sie aus.
- Produktseite ab Tablet-Breite zweispaltig, ohne Leerraum unter der Galerie; „Set zusammenstellen“ am Handy übersichtlicher.
- Theme-Editor: Auswahl von Popup, Info-Popup, Menü oder Menü-Kachel öffnet sie in der Vorschau; Folien und Ankündigungen rücken ins Bild; Animationen blenden im Editor nichts aus.
- Silbentrennung in Überschriften und Kartentiteln nur noch, wenn ein Wort nicht in die Zeile passt.
- Seiten: einheitlicher Abstand oben, Blog-Titelbild nicht mehr beschnitten, Blogtitel höchstens drei Zeilen, Lexikon ohne Leerraum, Ankündigungen am Desktop bei Bedarf zweizeilig, lange Titel in Warenkorb und Empfehlungen gekürzt, Countdown zweistellig.
- Zitat ohne vorgegebenen Namen; „Passt zur Packung“ in Textfarbe statt Akzentfarbe.

**Entfernt und geändert**
- Merkliste entfernt (Herz auf Produktkarten, Button auf der Produktseite, Link in der Kopfzeile, Vorlage `wishlist`): Shopify ordnet Wunschlisten im Theme Store den Apps zu. Bitte eine Wunschlisten-App nutzen.
- Prüfhinweise im Theme-Editor entfernt; die Punkte stehen jetzt als Liste unter [Pflichtangaben](11-compliance.md#5-vor-dem-start-prüfen).
- Knopf „Follow on Shop“ in der Fußzeile ist standardmäßig aus.

**Behoben**
- Land und Sprache ließen sich am Handy nicht öffnen.
- Ankündigungsleiste mit Gutscheincodes machte die Seite am Handy zu breit.
- Doppelte Überschrift im Block „Blogbeiträge“.
- Galerie-Slider mit einem Bild, Brecher-Kachel in der letzten Spalte und am Handy, Platzhaltergrafiken im Shop bei Menü-Kacheln und Scroll-Story-Folien ohne Bild.
- Warenkorbseite: „+“ zeigt die neue Menge sofort.
- Theme-Editor: Nach dem Verschieben eines Abschnitts reagierten Galerie, Karussell und Kopfzeile doppelt oder gar nicht; „Immer nur ein Eintrag offen“ wirkt jetzt auch auf der Landingpage.

**Barrierefreiheit**
- Der Fokus liegt nie mehr unter der klebenden Kopfzeile oder der Kaufleiste und bleibt nach Änderungen im Warenkorb, beim Entfernen von Filtern und im Galerie-Slider erhalten.
- Filter am Handy als Dialog; die Suche als Panel schließt beim Verlassen per Tab und öffnet auch mit der Leertaste.
- Ansagen für Treffer im Länderfilter, Produktanzahl in Menü-Links; im Galerie-Slider nur das aktuelle Bild in der Tab-Reihenfolge.
- Formulare: ungültige Felder farbig umrandet, Fehlermeldungen mit dem Feld verbunden.
- „Bewegung reduzieren“ aus dem Bedienhilfen-Panel wirkt in allen Skripten (Karussell, Galerie, Vollbild, Zahlen, Kopfzeile, Seitenübergänge).

**Ladezeit**
- Nachrangige Funktionen (Popup, Countdown, Set, Video, Scroll-Story u. a.) laden im Leerlauf oder bei der ersten Bedienung.
- Das große Bild oben auf der Startseite lädt zuerst, Kartenbilder unter dem Kollektionsbild später; render-blockierendes CSS um rund zwei Drittel kleiner, Länderliste erst beim Öffnen.
- Lighthouse mobil (Median): Startseite 90, Produktseite 89, Kollektion 87; Desktop 98–99.

### Ergänzungen vom 20./21. November 2026

**Kopfzeile und Navigation**
- Ein gemeinsames Panel unter der Kopfzeile für Untermenüs, Suche sowie Land und Sprache – ohne Flackern beim Wechsel zwischen Menüpunkten, Animation wählbar („Keine“, „Einblenden“, „Aufklappen“).
- Mega-Menü: Breite und Spalten einstellbar, Bilder an Links (klein oder groß), Hervorhebungsspalte mit Produkt, Kollektion oder Bild mit Link, hervorgehobene Menüpunkte mit Farbe und Badge, Öffnen per Klick statt beim Überfahren.
- Mobiles Menü mit Ebenen zum Durchklicken („Zurück“) und Bildkacheln vor, zwischen oder nach den Menüpunkten.
- Land und Sprache in der Kopfzeile: Flagge oder Globus, Flaggen in der Liste, Suchfeld ab neun Ländern, Länder ein- oder ausschließen per ISO-Code.
- Suche als Panel, ausklappendes Feld oder dauerhaft sichtbare Live-Suche; Schnelllinks und Produktvorschläge bei leerem Feld.
- Ankündigungsleiste mit Gutscheincode und Knopf „Kopieren“.
- Kopfzeile beim Kleben: eigene Farben, kompaktere Höhe, kleineres oder eigenes Logo; mehr Darstellungsoptionen für Menü-Links.

**Kollektion und Produktkarten**
- Bildbewegung beim Überfahren: leichter Zoom oder Zoom mit Bewegung zur Maus, kombinierbar mit dem zweiten Bild.
- Varianten auf der Karte wählen (Geschmack, Farbe, Packungsgröße) und direkt in den Warenkorb legen.
- Brecher-Kachel im Produktraster (Bild, Text, Link, Farbschema, 1 oder 2 Spalten breit).
- Endlos-Scrollen („Automatisch beim Scrollen“), Standard-Sortierung je Liste, Bildanpassung und Seitenverhältnis 9 : 16.
- Unterkollektionen per Kollektions-Metafeld; Bewertungssterne auf Karten; eigene Badge-Farben; gleich hohe Karten mit 44 px großen Knöpfen.

**Produktseite**
- Galerie-Anordnungen „Raster gleichmäßig“, „Mosaik“ und „Slider“ mit Vorschaubildern oben, unten, links, rechts oder Punkten/Zähler.
- Vollbild-Galerie statt Bild-Zoom: Bild wächst auf den Bildschirm, Produktinfo gleitet zur Seite, Blättern, Vergrößern, Schließen per Scrollen.
- Variantenbild rückt beim Wechsel an die erste Stelle; die Seite springt nicht mehr.
- Neue Blöcke: „Bewertungssterne“ (aus den Metafeldern der Bewertungs-App), „Häufig zusammen gekauft“, „Info-Popup“ mit Vorlagen Dosier- und Größentabelle, „Vorteilsliste (USPs)“, „Metafeld-Inhalt“.
- „Lieferdatum“ als eine Zeile „Voraussichtlich geliefert bis …“ mit Lieferzeit je Produkt; die Lieferzeitleiste des Abos zeigt dasselbe Datum als „Bei dir“.
- Datentafel: Zahlen rollen beim ersten Sichtbarwerden auf.
- „Hervorgehobenes Produkt“ als eigenständiger Block mit Schaltern für jeden Teil; Brotkrumen mit Eltern-Kollektion per Metafeld oder zuletzt besuchter Kollektion.
- Variantenauswahl mit Variantenbildern, drei Größen, Kacheln ohne Rahmen und „nur Farbfeld“; Farbe des Streichpreises, Position und Link der Marke.

**Warenkorb**
- Fortschrittsbalken mit bis zu drei Stufen (z. B. Gratisversand, Probe, Rabatt), auch in anderen Währungen.
- Empfohlene Produkte automatisch (Shopify-Empfehlungen), aus „Zuletzt angesehen“ oder fest; 1–4 Produkte, auch auf der Warenkorbseite.

**Animation und Bedienhilfen**
- Theme-Einstellungen „Animation“: Hauptschalter, Intensität, Abschnitte einblenden, Produktreihen, Überschriften, Parallax, Linie zum Warenkorb, Hover-Effekte, vier Seitenübergänge.
- Section „Scroll-Story“ mit Folien, die beim Scrollen ineinander übergehen.
- Optionales Bedienhilfen-Panel (Schriftgröße, Kontrast, Abstände, lesbare Schrift, Links, Fokus, Lesemaske, Bewegung reduzieren), standardmäßig aus.

**Editor**
- Einstellungen erscheinen, sobald sie relevant sind; klare Zwischenüberschriften in allen Blöcken.
- Block-Auswahl in 13 Kategorien, empfohlene Blöcke in Produkt und Kollektion, einheitliche Namen („Warenkorb: Positionen“ …).
- Schriftgröße für Fließtext und Labels, eigene Ecken für Buttons und Eingabefelder, „Eigener Text“ als Bezeichnung der Portion.
- Strukturierte Daten für Blogbeiträge (BlogPosting) und mehr Angaben zur Organisation.

**Entfernt vor der ersten Veröffentlichung**
- Social-Media-Felder für Pinterest, Threads und LinkedIn.
- Die Einstellung „Produkt“ in einzelnen Produkt-Blöcken (dafür gibt es „Hervorgehobenes Produkt“).
- Die Einstellung „Link: Abos verwalten“ im Block „Suche, Konto, Warenkorb“ (der Link gehört ins Kundenkonto-Menü).
- Das Bild-Zoom-Fenster (ersetzt durch das Vollbild) und die dreistufige Lieferdatum-Anzeige (ersetzt durch eine Zeile).

### Erste Fassung

**Gestaltung und Grundlagen**
- Drei Stile: Refill (Nahrungsergänzung), Mortar (Gewürze, Tee, Kaffee), Pumice (Naturkosmetik, Drogerie).
- Drei Schriftrollen (Überschriften, Fließtext, Daten und Preise), fünf Farbschemata mit je neun Rollen, Linien statt Flächen.
- Vollständig block-basiert: ein Abschnitt für alle Inhalte, 27 Abschnitt-Vorlagen, Gruppe und Spalten für eigene Layouts.
- Kopfzeile mit Mega-Menü (Produktanzahl je Kollektion, Produkt-Teaser), mobilem Menü, Schnellsuche, Konto-Menü und Warenkorb-Drawer; Fußzeile mit Menüs, Newsletter, Land/Sprache, Zahlungsarten.
- Bedientexte in Deutsch, Englisch, Französisch, Italienisch und Spanisch.
- Rechts-nach-links-Sprachen (Arabisch, Hebräisch, Persisch, Urdu): Layout, Warenkorb und Pfeile spiegeln sich automatisch.
- Block „Bild mit Markierungen“: Produkte direkt im Bild zeigen (Lookbook).

**Kaufen und Wiederkaufen**
- Hervorgehobenes Produkt (Block und Abschnitt-Vorlage), 3D-Modelle mit „In deinem Raum ansehen“, Shop Pay Ratenzahlung unter dem Preis, Geschenkgutschein an Empfänger, dynamische Checkout-Buttons standardmäßig an, Videos und 3D auch in der Schnellansicht.
- Social-Media-Profile (Theme-Einstellungen, Fußzeilen-Block „Social Media“, strukturierte Daten), Knopf „Follow on Shop“, Abschnitt „Eigenes Liquid“, Steuerhinweis im Warenkorb nach Steuereinstellung, Optionen je Warenkorb-Position, Passwortseite mit Logo oder Shopname, Seitenzahlen auf „Alle Kollektionen“, Farbfelder abschaltbar, Kollektionsbild standardmäßig sichtbar.
- Kaufoptionen Einmalkauf/Abo über Selling Plans mit Ersparnis in Prozent und Betrag, Lieferzeitleiste und Option „Abo vorauswählen“.
- Abo-Wechsel je Warenkorb-Position, „Erneut bestellen“ für angemeldete Kunden, Link „Abos verwalten“ im Konto-Menü.
- Mengenstaffel (Packungsgrößen oder Mengenrabatt), „Set zusammenstellen“, Set-Inhalt für feste Bundles.
- Schnellkauf und Schnellansicht von der Produktkarte, Vorbestellung, Benachrichtigung bei Verfügbarkeit, Farbfelder (Swatches), Combined Listings.
- Warenkorb mit Gratisversand-Fortschritt, „Passt dazu“, Bestellnotiz und Geschenkverpackung.
- Abo-Empfehlung passend zur Reichweite der Packung mit Hinweis bei zu langem Intervall.

**Produktangaben**
- Kennzahlen mit Portion, Preis pro Tag bzw. Portion, Reichweite („Reicht 30 Tage – bis …“) und Skalen-Werten („3/5“).
- Branchen-Einstellungen: Bezeichnung der Portion, Preis pro, Tafeltyp der Datentafel, Produktart der Pflichtangaben.
- Datentafel für Nahrungsergänzung, Lebensmittel, Futtermittel, Fütterungstabelle und eigene Spalten.
- Pflichtangaben je Produktart mit Prüfliste im Editor, Produktsicherheit (GPSR) mit Herstellerangaben aus den Theme-Einstellungen.
- Anwendung & Zubereitung mit Kennwerten, Siegel mit Prüfbericht, Inhaltsstoffe im Fokus.
- Inhaltsstoff-Lexikon mit Seite je Inhaltsstoff, „Enthalten in“ und A–Z-Übersicht.
- Lieferdatum mit Versandschluss, Werktagen und Feiertagen; eigene Badges aus Tags und Metafeld.

**Seiten**
- Kollektion und Suche mit Filtern, Sortierung, Unterkollektionen-Leiste und „Mehr laden“.
- Vorlagen für Kontakt, FAQ, Über uns, Landingpage ohne Navigation, Inhaltsstoff-Lexikon, Barrierefreiheitserklärung, Produkt (Abo), Produkt (Bundle), Kollektion mit Bild, Blog, Beitrag, 404, Passwortseite, Geschenkgutschein.
- Popup für Newsletter oder Aktion, Altersabfrage, Button „Nach oben“, Ankündigungsleiste, Countdown, Laufband, Karussell, Video, Logo-Leiste.

**Qualität**
- Barrierefreiheit nach WCAG 2.2 AA, automatisch geprüft.
- Seiten vorab laden (Speculation Rules), Seitenübergänge, bevorzugtes Laden des ersten Produktbilds.
- Strukturierte Daten für Produktgruppen mit GTIN, Grundpreis, Abo-Angeboten, Versand- und Rückgabebedingungen, Datentafel und Bewertungen; Brotkrumen, Organisation, FAQ.
