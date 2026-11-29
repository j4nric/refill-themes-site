# Änderungsprotokoll

Versionen nach Semantic Versioning. Ab Version 1.0.0 werden Einstellungen und Block-Typen nicht mehr umbenannt, entfernt oder in ihrer Bedeutung geändert, nur ergänzt – Ihre Anpassungen bleiben bei Updates erhalten. Bis dahin steht jede Änderung, die das Aussehen eines bestehenden Shops verändern kann, hier unter **„Bitte prüfen“** bzw. **„Geändert“**, mit dem Schritt, der das bisherige Aussehen zurückholt.

## 0.9.0 – November 2026

Erste vollständige Fassung aller Seiten und Kernfunktionen.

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
- **„Geschwindigkeit der Textanimation“** (Theme-Einstellungen → „Animation“): „Langsam“, „Normal“ (Standard, bisheriges Tempo) oder „Schnell“ für alle Text-Animationen – Überschriften, Akzente, Fließtext und Marker, überall gleich. Siehe [Theme-Einstellungen → Animation](08-animation.md#theme-einstellungen--animation).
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
- Block **„Zähler-Leiste“**: Kennzahlen ohne Produktbezug mit Wert und Beschriftung, optional hochzählend beim Erscheinen (nie bei „Bewegung reduzieren“). Siehe [Abschnitte und Blöcke](03-sections-and-blocks.md#vorteile--vergleich).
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
