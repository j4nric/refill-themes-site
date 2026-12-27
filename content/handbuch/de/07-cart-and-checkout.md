# Warenkorb und Kasse

Refill hat einen Warenkorb als seitliches Fenster (Drawer) und eine Warenkorbseite. Beide zeigen dieselben Inhalte und werden ohne Neuladen aktualisiert. Die Kasse (Checkout) stellt Shopify bereit; sie ist nicht Teil des Themes.

## Warenkorb-Drawer

- Öffnet sich, wenn Kunden ein Produkt in den Warenkorb legen oder auf das Warenkorb-Symbol klicken.
- Aufbau von oben nach unten: Kopf „WARENKORB · 2“ mit Schließen-Kreuz, Fortschrittsbalken, Positionen, Gratisprobe und „Passt dazu“ (auf Karton), unten der Fuß mit Zwischensumme, Abo-Ersparnis, Steuerhinweis und **„Zur Kasse →“** über die ganze Breite.
- Unter „Zur Kasse“ steht eine Zeile in der Daten-Schrift: **„Liefertermin +“** und **„Geschenkoptionen +“** (wenn eingeschaltet, siehe [Wunschliefertermin](#wunschliefertermin) und [Geschenkoptionen](#geschenkoptionen)) und **„Zum Warenkorb“**. Ein Klick öffnet das Feld oben im Fuß, über der Zwischensumme; es ist immer nur eines offen. So bleibt „Zur Kasse“ am Handy bei einer Position ohne Scrollen sichtbar.
- Bei vielen Positionen scrollt nur die Liste; Zwischensumme und „Zur Kasse“ bleiben unten stehen. Lange Produkttitel stehen in höchstens drei Zeilen.
- Am Handy füllt der Drawer den Bildschirm, am Computer ist er 480 px breit.
- Legt jemand etwas in den Warenkorb, öffnet der Drawer mit dem Klick und zeigt den Artikel mit Foto und Name; Preise und Summe folgen mit der Antwort des Shops. Lehnt der Shop ab, verschwindet der Artikel wieder und die Meldung steht da.
- Entfernt jemand einen Artikel, steht acht Sekunden lang **„Rückgängig“** da. Mit Maus oder Tastatur darauf bleibt es stehen.
- Am Handy lässt sich ein Artikel auch wegwischen, siehe [Artikel wegwischen](#artikel-am-handy-wegwischen).
- Gehören Positionen aus einer App zusammen (Garantie, Gravur, Bundle), nennen sie ihr Produkt bzw. ihre Bestandteile. Sperrt die App Menge oder Entfernen, fehlen die Knöpfe dafür.
- Schließt mit Escape, Klick daneben oder dem Schließen-Button; der Fokus kehrt zum Auslöser zurück.
- Ohne JavaScript führt das Warenkorb-Symbol auf die Warenkorbseite.

Der Drawer folgt den Theme-Einstellungen unter **„Warenkorb“** und dem **„Farbschema des Seitenhintergrunds“**.

## Warenkorb nach dem Hinzufügen

Theme-Einstellungen → **„Warenkorb“** → **„Warenkorbtyp“** legt fest, was nach dem Hinzufügen passiert:

| Auswahl | Nach „In den Warenkorb“ | Warenkorb-Symbol |
|---|---|---|
| **„Seitenleiste“** (Standard) | Der Drawer öffnet sich. | öffnet den Drawer |
| **„Hinweis“** | Oben rechts unter der Kopfzeile erscheint eine Karte mit dem Etikett „In den Warenkorb gelegt“, dem Produktnamen, „Warenkorb“ und „Zur Kasse“. Kunden kaufen ohne Unterbrechung weiter; der Hinweis schließt mit Escape, Klick daneben oder dem Schließen-Button. | öffnet den Drawer |
| **„Seite“** | Die Warenkorbseite öffnet sich. | führt auf die Warenkorbseite, kein Drawer |

Screenreader hören bei „Hinweis“ „In den Warenkorb gelegt: Produktname“; der Fokus bleibt am Kaufknopf. Ohne JavaScript führt jeder Kauf auf die Warenkorbseite. Auf Landingpages (Vorlage „Landing“, Kopfzeile ohne Drawer) öffnet sich immer die Warenkorbseite.

## Anzahl im Warenkorb

Theme-Einstellungen → **„Warenkorb“** → **„Anzahl im Warenkorb“**. Die Darstellung gilt gleich in der Kopfzeile, im Titel des Drawers und auf der Warenkorbseite und aktualisiert sich beim Hinzufügen und Ändern ohne Neuladen.

| Darstellung | Kopfzeile | Drawer-Titel und Warenkorbseite |
|---|---|---|
| **„Automatisch“** (Standard) | „Warenkorb · 2“ als dunkles Feld | Drawer: „WARENKORB · 2“; Seite: Label „2 Artikel“ rechts |
| **„In Klammern (2)“** | „(2)“ hinter Wort bzw. Symbol | „Warenkorb (2)“ |
| **„Blase mit Zahl“** | farbige Blase am Symbol bzw. hinter dem Wort | Blase hinter „Warenkorb“ |
| **„Punkt ohne Zahl“** | Punkt am Symbol bzw. hinter dem Wort | Blase mit Zahl hinter „Warenkorb“ (ein Punkt im Titel wirkte wie ein Fehlerhinweis) |
| **„Nur Zahl“** | „2“ hinter Wort bzw. Symbol | „Warenkorb 2“ |

**„Farbe von Blase und Punkt“** (bei „Automatisch“, „Blase“ und „Punkt“): „Schema: Akzent“ (Standard), „Schema: Text“ oder eine der Markenfarben; die Zahl darauf ist automatisch Schwarz oder Weiß. Die Rundung folgt „Ecken“ (eckig, leicht gerundet oder rund). Ein leerer Warenkorb zeigt in der Kopfzeile keine Anzahl. Screenreader hören „Warenkorb, 2 Artikel“.

## Warenkorbseite

Vorlage „Warenkorb“ mit dem Abschnitt **„Warenkorb“** und zwei Blöcken:

- **„Warenkorb: Positionen“**: Titel „WARENKORB“ groß, darunter eine Zeile je Artikel mit Bild, Name, Variante (z. B. „30 Kapseln“), Abo-Plan, Menge, Preis und dem Kreuz zum Entfernen. **„Gratisprobe zeigen“** stellt die [Gratisproben](#gratisprobe-im-warenkorb) als Leiste über die Positionen. **„Empfohlene Produkte zeigen“** (Standard an) blendet „Passt dazu“ unter den Positionen ein.
- **„Warenkorb: Übersicht“**: Fortschrittsbalken, Zwischensumme groß unter einer kräftigen Linie, Abo-Ersparnis, Hinweis zu Steuern und Versand, **„Zur Kasse →“**. Darunter eine Zeile **„Notiz +“ · „Liefertermin +“ · „Geschenkoptionen +“**: Jede öffnet ihr Feld über der Zeile; eine schon geschriebene Notiz bleibt offen. Einstellungen: **„Bestellnotiz anzeigen“**, **„Dynamische Checkout-Buttons anzeigen“** (unter der Zeile).

Am Computer stehen die Positionen links und die Übersicht rechts als Karte mit dünnem Rahmen, die beim Scrollen stehen bleibt. Am Handy steht die Übersicht unter den Positionen; Abo-Plan und Menge teilen sich dort eine Zeile unter Bild und Name.

**Abo-Ersparnis:** Liegen Abo-Positionen im Warenkorb, zeigen Drawer und Übersicht unter der Zwischensumme eine Zeile „ABO-ERSPARNIS −1,99 €“: die Summe aus Preis ohne Abo minus Abo-Preis, mal Menge. Ohne Abo-Positionen entfällt sie.

**Hinweis zu Steuern und Versand** (Bestellübersicht und Drawer): folgt Ihren Steuereinstellungen und dem Land der Kundschaft. Bei Preisen inklusive Steuern erscheint „Inkl. MwSt. Versand wird an der Kasse berechnet.“, sonst „Steuern und Versand werden an der Kasse berechnet.“ Gibt es eine Versandrichtlinie (Einstellungen → Richtlinien), ist „Versand“ ein Link darauf. Enthält der Warenkorb nur Artikel ohne Versand (z. B. Gutscheine), entfällt der Versandteil. Die Texte ändern Sie unter Onlineshop → Themes → … → **Standard-Theme-Inhalte bearbeiten** (Suche „Steuern“). Ausschalten: Theme-Einstellungen → „Produktdaten“ → **„Hinweis zu Steuern und Versand anzeigen“**; das gilt auch für Schnellansicht und „Hervorgehobenes Produkt“, siehe [Pflichtangaben](11-compliance.md).

### Was jede Position zeigt

| Angabe | Beispiel |
|---|---|
| Zeilenpreis groß rechts, bei Rabatt oder Abo mit durchgestrichenem Normalpreis darüber | ~~19,90 €~~ 17,91 € |
| Stückpreis ab Menge 2 | „je 19,90 €“ |
| Grundpreis | „23,43 €/100 g“ |
| Abo-Plan mit der Ersparnis in der Leitfarbe; ein Klick öffnet die Auswahl | „Alle 30 Tage · −10 %“ (siehe [Abo](10-subscriptions.md#6-abo-im-warenkorb)) |
| Reichweite und nächste Lieferung bei Abo-Positionen, dazwischen ein schmaler Füllbalken (nur auf der Warenkorbseite) | „REICHT 30 TAGE · NÄCHSTE: 28.12.“ |
| Ohne Abo, wenn die Variante einen Plan hat | „IM ABO 1,99 € SPAREN“ |
| Entfernen | Kreuz am Ende der Zeile; am Handy bei Menge 1 der Papierkorb im Mengenfeld, oder die Zeile [wegwischen](#artikel-am-handy-wegwischen); in der Seitenleiste am Computer der Textlink „Entfernen“ |

Der Füllbalken zeigt, wie weit die gelieferte Menge bis zur nächsten Lieferung reicht: voll, wenn sie mindestens bis dahin reicht (Menge 2 reicht doppelt so lange). Dafür braucht das Produkt **Portionen pro Packung** (optional Portionen pro Tag, siehe [Produktdaten](09-product-data.md)); ohne diese Angaben entfallen Balken und „Reicht …“, „Nächste: …“ bleibt.

**Bestand:** Verfolgt Shopify den Bestand einer Variante und ist Überverkauf aus, lässt sich die Menge nicht über den Bestand erhöhen – statt einer Anfrage erscheint sofort „Nur noch 4 Stück verfügbar.“. Ist der Bestand inzwischen gesunken oder die Position ausverkauft, steht über der Menge „Nur noch 2 Stück verfügbar.“ bzw. „Ausverkauft – bitte entfernen, um zur Kasse zu gehen.“. In allen anderen Fällen korrigiert Shopify die Menge, und das Theme zeigt dessen Meldung.

**Mengenregeln (B2B):** Haben Varianten in einem Katalog Mindestmenge, Schrittweite oder Höchstmenge (Shopify B2B, „Mengenregeln“), zeigt die Position „Mindestmenge: 6 · Schrittweite: 6“. „+“ und „−“ zählen in dieser Schrittweite, „−“ an der Mindestmenge entfernt die Position, eine Eingabe wie 7 wird auf 6 gesetzt (mit Hinweis). Auf der Produktseite gilt dasselbe am Mengenfeld; ohne Mengenfeld legt „In den Warenkorb“ die Mindestmenge hinein. Ebenso machen es Schnellkauf, Routine, „Häufig zusammen gekauft“, Set und Geschenkverpackung. Reicht der Bestand nicht für die Mindestmenge, bietet das Theme den Kauf nicht an: Produktseite, Karten, Schnellansicht und Produktvergleich zeigen „Nicht verfügbar“, Video-Reels und „Bild mit Markierungen“ nur den Link zum Produkt, „Passt dazu“ lässt es weg, die Schnellbestellliste nennt statt des Mengenfelds die Regel. Gibt es Mengenpreise, steht unter dem Kaufknopf die Liste „Mengenpreise: ab 1 je 9,90 € · ab 10 je 8,90 €“.

Rabatte, Bestands- und Fehlermeldungen erscheinen in den Statusfarben, die sich dem Farbschema anpassen – auch im dunklen Drawer gut lesbar (siehe [Erste Schritte](01-getting-started.md#farben)).

### Artikel am Handy wegwischen

Unter 750 px Fensterbreite lässt sich jede Zeile im Drawer und auf der Warenkorbseite nach links ziehen (in Sprachen, die von rechts nach links laufen, nach rechts). Darunter erscheint die Fläche **„Entfernen“**. Ab rund einem Drittel der Breite oder mit einem schnellen Wisch ist der Artikel entfernt, sonst gleitet die Zeile zurück. Danach steht acht Sekunden lang **„Rückgängig“** da, am Handy auch auf der Warenkorbseite, dort unter dem Titel; es bringt Menge und Abo zurück. Der Papierkorb im Mengenfeld bleibt, damit es auch ohne Wischen geht. Sperrt eine App das Entfernen, bewegt sich die Zeile nicht. Eine Einstellung gibt es dafür nicht.

### Kasse-Leiste am Handy

Auf der Warenkorbseite steht am Handy eine Leiste mit Zwischensumme und **„Zur Kasse“** am unteren Bildschirmrand, solange die Positionen durchlaufen; bei einer Position steht sie direkt unter ihr, vor Empfehlungen und Gratisprobe – „Zur Kasse“ ist so ohne Scrollen zu sehen. Sobald der Kasse-Button der Übersicht ins Bild kommt, verschwindet sie – es stehen nie zwei Kasse-Buttons im Bild. Die Leiste hat keine Einstellung; auf großen Bildschirmen steht die Übersicht ohnehin neben den Positionen.

### Geschenkverpackung

1. Legen Sie ein Produkt „Geschenkverpackung“ mit Preis an – ohne Versand und ohne Kollektion, damit es nicht in Produktlisten erscheint.
2. Theme-Editor → Warenkorbseite → Block **„Warenkorb: Übersicht“** → **„Geschenkverpackung (Produkt)“**: dieses Produkt wählen.

Auf der Warenkorbseite erscheint dann ein Schalter „Als Geschenk verpacken (+2,50 €)“, der das Produkt als eigene Position hinzufügt oder entfernt. Für eine Grußkarte schalten Sie **„Bestellnotiz anzeigen“** ein; Kunden schreiben den Text in die Bestellnotiz. Geschenkverpackung und Geschenknachricht auch im Drawer: siehe [Geschenkoptionen](#geschenkoptionen).

### Leerer Warenkorb und Suche ohne Treffer

Im Block **Warenkorb: Positionen** (Warenkorbseite) und im Block **Suche: Ergebnisse** (Suchseite) gibt es die Einstellung **Vorschläge, wenn leer**. Wählen Sie eine Kollektion mit mindestens fünf Produkten, zum Beispiel „Bestseller“. Statt einer leeren Seite steht dann ein Regal da: vorn eine gestrichelte Lücke, daneben Packungen mit Namen und dem Preis pro Tag, Tasse oder Anwendung. Freigestellte Produktbilder wirken hier am besten, wie im Block [Regal](03-sections-and-blocks.md).

- **Warenkorbseite:** Die Lücke sagt „Reicht 0 Tage“, mit **„Reichweite zählen in“** „Portionen“ zum Beispiel „Ergibt 0 Tassen“. Daneben stehen die zwei Produkte, die der Besucher zuletzt angesehen hat, dahinter Ihre Vorschläge, zusammen fünf. Am Handy verteilen sie sich auf zwei Bretter. „+ Dazu“ legt die gezeigte Packung in den Warenkorb; unter dem Preis pro Tag, Tasse oder Anwendung steht klein, was sie ganz kostet, mit Grundpreis. Ist erst etwas zu entscheiden (mehrere Varianten ohne Portionen, nur im Abo, Vorbestellung, Geschenkgutschein), führt der Knopf zum Produkt. Ausverkauftes hat keinen.
- **Seitenleiste:** dasselbe Regal mit zwei Packungen, darüber der leere Balken bis zum Gratisversand mit seinen Stufen. Sie nutzt die Kollektion der Warenkorbseite, eine eigene Einstellung gibt es nicht. Das Regal lädt erst, wenn jemand den leeren Warenkorb öffnet, und erscheint auch, sobald der letzte Artikel entfernt ist.
- **Suche ohne Treffer:** Das Suchwort steht als Lücke im Regal, daneben fünf Produkte der Kollektion, siehe [Suchseite](05-collections.md#suchseite).

Über Ihren Vorschlägen steht „Bestseller“, wenn die Kollektion in Shopify nach Verkäufen sortiert ist, sonst ihr Name. Zuletzt angesehene Produkte merkt sich nur der Browser des Besuchers, und nur mit Einwilligung (siehe [Pflichtangaben](11-compliance.md)).

Ohne Kollektion bleibt es beim Hinweis mit dem Button zum Sortiment; im Warenkorb erscheint das Regal trotzdem, sobald es zuletzt angesehene Produkte gibt.

## Wunschliefertermin

Kundinnen und Kunden wählen im Warenkorb den Tag, an dem sie die Lieferung wünschen. Das Datumsfeld ist eingeklappt: In der Seitenleiste und auf der Warenkorbseite steht unter „Zur Kasse“ **„Liefertermin +“**, ein Klick öffnet das Feld. Ist das Feld Pflicht und noch leer, ist es von Anfang an offen; klickt jemand ohne Termin auf „Zur Kasse“, öffnet es sich mit der Meldung. Der Termin geht als Warenkorb-Attribut in die Bestellung und steht dort unter „Zusätzliche Details“, im Format JJJJ-MM-TT. Die Shopify-Kasse ändert sich nicht.

Theme-Einstellungen → **„Warenkorb“** → **„Wunschliefertermin anzeigen“** (Standard aus). Danach erscheinen:

| Einstellung | Wirkung |
|---|---|
| **„Name des Attributs“** | So heißt der Termin in der Bestellung (Standard „Delivery date“, auf Deutsch z. B. „Wunschliefertermin“). Ändern Sie den Namen nach dem Start nicht mehr, wenn Lieferschein-Vorlagen oder Apps ihn lesen. |
| **„Pflichtfeld“** | Siehe unten. |
| **„Vorlauf (Werktage)“** | Frühester Termin: heute plus diese Zahl an Werktagen (Montag bis Freitag ohne gesperrte Daten), danach der nächste Liefertag. |
| **„Auswahl bis (Tage ab heute)“** | Wie weit im Voraus ein Termin gewählt werden kann. |
| **„Keine Lieferung an“** | Wochentage ohne Lieferung: keine, Sonntag, Samstag und Sonntag, Sonntag und Montag oder Samstag bis Montag. |
| **„Gesperrte Daten“** | Ein Datum pro Zeile im Format JJJJ-MM-TT, z. B. Feiertage (2026-12-25). Diese Tage zählen auch nicht als Werktage. Tragen Sie sie jedes Jahr neu ein. |
| **„Hinweistext“** | Steht unter dem Feld. Leer: „Der Termin ist ein Wunsch, keine feste Zusage.“ Gesperrte Wochentage und Feiertage ergänzt das Theme automatisch, z. B. „Keine Lieferung an Sonntagen. Auch nicht an Feiertagen.“ |

Wählt jemand einen gesperrten Tag, erscheint am Feld „An diesem Tag wird nicht geliefert. Bitte einen anderen Tag wählen.“ „Zur Kasse“ geht erst mit einem gültigen Tag weiter. Der Termin ist ein Wunsch: Das Theme verspricht keine Zustellung an diesem Tag. Den Versand planen Sie selbst, z. B. mit dem Attribut in der Lieferschein-Vorlage.

**Pflichtfeld:** Ist das Feld Pflicht, blendet das Theme alle Wege zur Kasse aus, die am Feld vorbeiführen:

- die Express-Bezahlknöpfe (z. B. Shop Pay, PayPal) auf der Warenkorbseite,
- „Jetzt kaufen“ auf der Produktseite, in der Schnellansicht und im Block „Hervorgehobenes Produkt“,
- „Zur Kasse“ im Hinweis nach dem Hinzufügen (er führt dann zum Warenkorb).

Erzwingen lässt sich der Termin trotzdem nicht, denn die Kasse lässt sich direkt aufrufen. Prüfen Sie Bestellungen ohne Termin deshalb selbst.

## Geschenkoptionen

Kundinnen und Kunden markieren im Warenkorb (Seitenleiste und Warenkorbseite) eine Bestellung als Geschenk. Die Angaben gehen als Warenkorb-Attribute in die Bestellung und stehen dort unter „Zusätzliche Details“. Die Shopify-Kasse ändert sich nicht.

Theme-Einstellungen → **„Warenkorb“** → **„Geschenkoptionen anzeigen“** (Standard aus). Danach schalten Sie die einzelnen Teile ein:

- **Häkchen „Als Geschenk verpacken“:** Ohne Verpackungsprodukt speichert das Häkchen nur „Yes“ als Attribut. Das kostet nichts und ist in jeder Sprache derselbe Wert.
- **„Verpackungsprodukt“** (optional): Mit Produkt legt das Häkchen die Verpackung als eigene Position mit Preis in den Warenkorb, z. B. „Als Geschenk verpacken (+2,50 €)“. Das Produkt legen Sie an wie unter [Geschenkverpackung](#geschenkverpackung) beschrieben. Ist im Block „Warenkorb: Übersicht“ schon ein Verpackungsprodukt eingetragen, gilt auf der Warenkorbseite dieses.
- **Feld „Geschenknachricht“** mit **„Höchstzahl Zeichen“** (Standard 200). Ein Zähler unter dem Feld zeigt die geschriebenen Zeichen. Anders als die freie Bestellnotiz hat die Nachricht ein Zeichenlimit und einen festen Namen in der Bestellung.
- **Häkchen „Preise auf dem Lieferschein ausblenden“:** speichert nur den Wunsch, siehe unten.

Im Warenkorb stehen die Geschenkoptionen eingeklappt in der Zeile unter „Zur Kasse“ („Geschenkoptionen +“). Sie sind zu, solange nichts gewählt ist, und offen, sobald Verpackung, Nachricht oder „Preise ausblenden“ gesetzt sind. Ist der Schalter für das Verpackungsprodukt aus dem Block „Warenkorb: Übersicht“ aktiv, steht er auf der Warenkorbseite weiter über „Zur Kasse“.

Unter **„Name des Attributs“** legen Sie je Angabe fest, wie sie in der Bestellung heißt (Standard „Gift wrap“, „Gift message“, „Hide prices“). Ändern Sie die Namen nach dem Start nicht mehr, wenn Lieferschein-Vorlagen, Flow oder Apps sie lesen. Die Häkchen speichern immer „Yes“. Prüfen Sie in Flow und in der Lieferschein-Vorlage deshalb auf „nicht leer“, nicht auf einen bestimmten Wert.

### Preise auf dem Lieferschein ausblenden

Das Häkchen speichert nur den Wunsch als Attribut. Den Lieferschein erzeugt Shopify aus Ihrer Vorlage; das Theme kann ihn nicht ändern. Damit der Lieferschein den Wunsch befolgt, öffnen Sie **Einstellungen → Versand und Zustellung**, ganz unten unter **„Dokumente“** die Vorlage **„Packing Slip“** (Lieferschein), und setzen Sie dort die Preis-Spalten in eine Bedingung, z. B.:

```liquid
{% if order.attributes["Hide prices"] == blank %} … Preis … {% endif %}
```

Verwenden Sie den Attributnamen, den Sie eingestellt haben. Die Geschenknachricht drucken Sie dort mit `{{ order.attributes["Gift message"] }}`. Der Lieferschein liest die Attribute der Bestellung (mit einer Testbestellung geprüft). Shopifys Standard-Lieferschein zeigt keine Preise; die Bedingung brauchen Sie nur, wenn Ihre Vorlage Preise druckt. Prüfen Sie Ihre Vorlage mit einer Testbestellung: Bestellung öffnen → „Drucken“ → „Lieferscheine drucken“.

## Geschenkgutschein

Wer einen Gutschein bekommt, öffnet ihn aus der E-Mail von Shopify. Auf der Karte stehen die persönliche Nachricht aus „An jemand anderen senden“, der Betrag, der Code mit Knopf zum Kopieren, der QR-Code und, falls im Shop eingerichtet, der Knopf für Apple Wallet. Ist schon etwas ausgegeben, zeigt ein Balken den Rest: „32,10 € übrig · von 50,00 €“. Bei abgelaufenen, gesperrten und aufgebrauchten Gutscheinen steht das in einem Satz da; der Code bleibt lesbar, QR-Code und Knöpfe entfallen. Ausgedruckt passt die Karte mit dem Regal auf ein Blatt.

Unter der Karte kann ein Regal zeigen, wofür der Betrag reicht, z. B. „50,00 € reichen für: Earl Grey, 350 Tassen (7 × 100 g)“. Sie richten es unter **Theme-Einstellungen → „Geschenkgutschein“** ein:

- **„Regal unter dem Gutschein“:** Wählen Sie eine Kollektion. Die ersten fünf passenden Produkte erscheinen, am Tablet vier, am Handy drei, das mit der größten Reichweite vorn. Leer = kein Regal.
- **„Größe, mit der gerechnet wird“:** Ohne Eintrag zählt je Produkt die erste verfügbare Größe, die der Betrag bezahlt. Soll es eine andere sein, tragen Sie einen Teil des Variantentitels oder der Artikelnummer ein, z. B. „Nachfüllbeutel“.

Gerechnet wird mit ganzen Packungen zum Einmalpreis, ohne Versand. Die Einheit (Tage, Tassen, Anwendungen) folgt **„Preis pro“** unter „Produktdaten“, siehe [Kennzahlen](09-product-data.md#kennzahlen-portion-preis-pro-tag-reichweite). Produkte ohne Portionen, ausverkaufte Produkte und solche, die mehr kosten als der Betrag, fehlen.

Zum Prüfen stellen Sie in Shopify einen Gutschein an Ihre eigene Adresse aus und öffnen den Link in der E-Mail.

## Fortschrittsbalken mit Stufen

Der Balken zeigt, wie viel bis zum nächsten Vorteil fehlt – etwa Gratisversand ab 49 €, eine Probe ab 75 € und 10 % Rabatt ab 100 €.

**Theme-Einstellungen → „Warenkorb“ → „Fortschrittsbalken“:**

| Einstellung | Bedeutung |
|---|---|
| „Schwelle für kostenlosen Versand“ | Stufe 1, Betrag in Shop-Währung, z. B. `49`. `0` = aus. |
| „Schwelle der höheren Stufe“, „Vorteil der höheren Stufe“ | z. B. `75` und „Gratis-Probe“. Stufe 2 erscheint, sobald Stufe 1 über 0 liegt; „Vorteil“, sobald die eigene Schwelle über 0 liegt. |
| „Schwelle der höchsten Stufe“, „Vorteil der höchsten Stufe“ | z. B. `100` und „10 % Rabatt“. Stufe 3 erscheint, sobald Stufe 2 über 0 liegt. |

Standard aller Schwellen ist `0` (aus). Eine eingetragene Schwelle bleibt immer sichtbar.

So sieht es im Warenkorb aus: Der Balken (14 px, dünner Rahmen, Füllung in Tinte) reicht bis zur höchsten Stufe, die übrigen Stufen sind als senkrechte Marken eingezeichnet. Darüber steht in der Daten-Schrift „Noch 19,79 € bis zur nächsten Stufe: 10 % Rabatt“ (für Stufe 1 „Noch 12,10 € bis zum kostenlosen Versand“, rechts daneben die Schwelle „49,00 €“), darunter ab zwei Stufen eine Liste mit Betrag und einem Quadrat in der Leitfarbe mit Häkchen für erreichte Stufen. Sind alle erreicht, steht dort „Alle Stufen erreicht“. Mit nur einer Schwelle bleibt es beim einfachen Gratisversand-Hinweis; erreicht steht „Kostenloser Versand“ mit einem Quadrat in der Leitfarbe davor.

**Wichtig:** Das Theme zeigt den Fortschritt nur an. Jeden Vorteil legen Sie selbst in Shopify an:

1. Gratisversand: **Einstellungen → Versand und Zustellung** → Versandtarif mit Bedingung „ab 49 €“.
2. Geschenk oder Rabatt: **Rabatte → Rabatt erstellen** → automatischer Rabatt mit Mindestbestellwert (z. B. „Kaufe X, erhalte Y“ für eine Gratis-Probe oder 10 % ab 100 €).
3. Beträge in Theme und Rabatt gleich halten. Versprechen Sie im Text nur, was ein Rabatt tatsächlich einlöst.

**Andere Währungen (Märkte):** Bezahlt jemand in einer anderen Währung, rechnet der Balken die Schwellen mit dem aktuellen Kurs um und rundet auf ganze Beträge auf. Shopify rundet Preise je Markt eigenständig – der Balken ist dort eine Näherung. Kann der Browser den Kurs nicht ermitteln, bleibt der Balken ausgeblendet.

Die Schwelle für Gratisversand fließt auch in die strukturierten Daten ein, siehe [Ladezeit und SEO](14-performance-and-seo.md).

## Gratisprobe im Warenkorb

Ab einem Bestellwert wählen Kunden im Warenkorb eine Gratisprobe aus einer Kollektion – etwa einen Probierbeutel Protein, 10 g Tee oder eine Probiergröße Creme. Die Probe kommt als eigene Position in den Warenkorb (mit „Gratisprobe“ gekennzeichnet, Menge höchstens 1).

**1. Probe-Produkte anlegen.** Das Theme ändert keine Preise. Damit die Probe nichts kostet, gibt es zwei Wege:

- Probe-Produkte mit **Preis 0 €** anlegen (empfohlen). Versand nach Bedarf, Bestand verfolgen, damit leere Proben nicht erscheinen.
- Oder Probe-Produkte mit Preis und einer **automatischen Rabattaktion** (z. B. „Kaufe X, erhalte Y“ oder 100 % auf die Proben-Kollektion ab Mindestbestellwert). Der Editor weist auf Proben mit Preis hin.

Proben in keine andere Kollektion legen. Bequem: eine **automatische Kollektion** mit der Bedingung „Produkt-Tag ist gleich *probe*“. Die Einstellung **„Proben in Produktlisten ausblenden“** (Standard an) hält sie aus Kollektionsseiten, „Alle Produkte“, Suche und Schnellsuche, Produktempfehlungen, „Häufig zusammen gekauft“, „Passt dazu“ und dem Block „Produktraster“ heraus – nur die Seite der Proben-Kollektion selbst zeigt sie. Grenzen: Shopify zählt die Proben bei „24 Produkte“ und der Seitenzahl weiter mit (auf einer Seite stehen dann eine oder zwei Karten weniger), und es gelten die ersten 50 Produkte der Proben-Kollektion. Ganz aus der Suche (auch für Suchmaschinen) nehmen Sie eine Probe mit dem Metafeld `seo.hidden` = 1.

**2. Theme-Einstellungen → „Warenkorb“ → „Gratisprobe“:**

| Einstellung | Wirkung |
|---|---|
| „Kollektion mit Proben“ | Ohne Kollektion ist die Funktion aus. Es erscheinen bis zu 8 verfügbare Produkte. |
| „Ab Bestellwert“ | Betrag in Shop-Währung **ohne** Proben, z. B. `40`. `0` = ohne Mindestwert (mindestens ein anderes Produkt muss im Warenkorb liegen). |
| „Proben pro Bestellung“ | 1–3, Standard 1. |
| „Auswahl in der Seitenleiste zeigen“ | Standard an. Auf der Warenkorbseite steht die Auswahl als Leiste über den Positionen (am Handy darunter): Block **„Warenkorb: Positionen“** → **„Gratisprobe zeigen“**. Alternativ in der Übersicht unter dem Fortschrittsbalken: Block **„Warenkorb: Übersicht“** → **„Gratisprobe zeigen“**. Schalten Sie nur eine der beiden Stellen ein. |
| „Proben in Produktlisten ausblenden“ | Standard an. Siehe oben. |

**So sieht es aus:**

- **Unter der Schwelle** zeigt der [Fortschrittsbalken](#fortschrittsbalken-mit-stufen) die Stufe „Gratisprobe“ und „Noch 12,10 € bis zur Gratisprobe“ – ein eigener Hinweis entfällt, damit nichts doppelt steht. Stufe und Auswahl gibt es nur, solange mindestens eine Probe lieferbar ist.
- **Ab der Schwelle, Warenkorbseite:** Eine Leiste „Gratisprobe wählen“ zeigt die Proben mit Bild, Name und Plus; ein Klick legt die Probe in den Warenkorb. Danach steht nur noch die gewählte Probe da, „Tauschen“ öffnet die übrigen. Sind zwei oder drei Proben erlaubt, tragen gewählte einen Haken, ein weiterer Klick entfernt sie. So bleibt „Zur Kasse“ am Computer ohne Scrollen zu sehen. Beginnen alle Proben gleich bis zu einem Doppelpunkt („Probe: …“), lässt die Leiste diesen Teil weg.
- **Ab der Schwelle, Seitenleiste:** Dort erscheint auf Karton das Etikett „GRATISPROBE“ mit „Wähle deine Gratisprobe.“ und den Proben als kleine Kacheln (Bild, Titel, „Gratis“, Button „Wählen“). Eine gewählte Probe ist mit „✓ Gewählt“ und „Entfernen“ markiert. Bei einer erlaubten Probe lässt sie sich mit „Tauschen“ gegen eine andere wechseln.
- **Fällt der Warenkorb unter die Schwelle** (Menge verringert, Artikel entfernt), entfernt das Theme die Probe und zeigt „Gratisprobe entfernt: Der Bestellwert ohne Proben liegt unter 40,00 €.“ Liegen mehr Proben im Warenkorb als erlaubt oder eine Probe mehrfach, korrigiert es das ohne Hinweis.
- **Andere Währungen (Märkte):** Die Schwelle wird wie beim Fortschrittsbalken umgerechnet; ohne Kurs bleibt die Auswahl verborgen.
- **Auf der Produktseite einer Probe** (Variante zu 0 €, Produkt in der Proben-Kollektion) fehlen Mengenfeld und „Jetzt kaufen“; der Knopf legt eine Probe in den Warenkorb.
- **Ohne JavaScript** lassen sich Proben wählen (die Seite lädt neu), aber nicht tauschen, und das automatische Entfernen entfällt. Für eine harte Grenze an der Kasse legen Sie die Rabattaktion mit Mindestbestellwert an (Weg 2 oben).

## Empfohlene Produkte („Passt dazu“)

Im Warenkorb-Fenster und auf der Warenkorbseite schlägt „Passt dazu“ unter den Positionen auf Karton weitere Produkte vor, jeweils mit „Hinzufügen +“. **Theme-Einstellungen → „Warenkorb“ → „Empfohlene Produkte“:**

| Einstellung | Wirkung |
|---|---|
| „Quelle“ | „Automatisch (Shopify-Empfehlungen)“ (Standard): passende Produkte zum zuletzt hinzugefügten Artikel. „Zuletzt angesehen“: Produkte, die sich die Person zuletzt angesehen hat (nur mit Einwilligung, siehe [Pflichtangaben](11-compliance.md#8-was-das-theme-im-browser-speichert)). „Feste Auswahl“: nur Ihre Liste. |
| „Art der Empfehlung“ | nur bei „Automatisch“: „Ähnliche Produkte“ oder „Ergänzende Produkte“ (gepflegt in der App Search & Discovery; ohne Einträge nimmt das Theme ähnliche Produkte). |
| „Anzahl Produkte“ | 1–4, Standard 2. |
| „Feste Auswahl“ | Produkte, z. B. Probiergrößen oder Zubehör. Bei den anderen Quellen füllen sie fehlende Plätze auf; ohne JavaScript erscheinen nur sie. |

Produkte, die schon im Warenkorb liegen, werden nie empfohlen. Titel stehen in höchstens zwei Zeilen. Produkte mit mehreren Varianten oder nur im Abo bekommen „Optionen wählen“ (Link zur Produktseite) statt „Hinzufügen“. Auf der Warenkorbseite schalten Sie den Bereich im Block „Warenkorb: Positionen“ mit **„Empfohlene Produkte zeigen“** aus.

Für Empfehlungen auf der Produktseite gibt es den Abschnitt **„Produktempfehlungen“** („Art der Empfehlung“: „Ähnliche Produkte“ oder „Ergänzende Produkte“) und den Block **„Häufig zusammen gekauft“**, siehe [Produktseite](06-product-page.md#häufig-zusammen-gekauft).

## Set zusammenstellen

Kunden wählen aus einer Kollektion mehrere Produkte und legen sie gemeinsam in den Warenkorb – etwa „3 Tees nach Wahl, 10 % Rabatt“.

1. Legen Sie eine Kollektion mit den Produkten für das Set an.
2. Fügen Sie auf einer beliebigen Seite die Abschnitt-Vorlage **„Set zusammenstellen“** ein (oder den Block **„Set zusammenstellen“**).
3. Einstellungen:
   - **„Kollektion“**
   - **„Anzahl Produkte“** – wie viele Produkte der Kollektion zur Wahl stehen
   - **„Mindestmenge im Set (Stück)“**
   - **„Davon mindestens verschiedene Produkte“** – verhindert, dass die Mindestmenge mit einem einzigen Produkt erreicht wird
   - **„Höchstmenge pro Produkt (Stück)“**
   - **„Angebotstext“** – beschreibt den Rabatt
   - **„Rabatt als Zahl“** – steht rechts daneben in der Leitfarbe, z. B. „−10 %“. Im Angebotstext reicht dann die Bedingung, z. B. „Ab 3 Produkten“. Leer steht der Angebotstext allein.
   - **„Set im Abo anbieten“** – siehe [Set im Abo](#set-im-abo)
4. Legen Sie unter **Rabatte** einen passenden **automatischen Rabatt** an, z. B. 10 % auf Produkte dieser Kollektion ab 3 Artikeln. Das Theme gewährt selbst keinen Rabatt – der Angebotstext muss zur Rabattregel passen.

Jedes Produkt steht in einer Zeile mit fester Höhe: Bild, Name, darunter die Varianten, darunter Preis und Grundpreis, rechts die Menge (am Handy neben dem Preis). Produkte mit mehreren verfügbaren Varianten zeigen ihre Werte als Schalter in einer Zeile – ein Klick wählt, mehrere Optionen stehen nebeneinander, bei wenig Platz lässt sich die Leiste waagerecht wischen (ein Verlauf am Rand zeigt das an). Werte, die es nicht mehr gibt, sind gesperrt, Kombinationen, die es nicht gibt, durchgestrichen. Bei **mehr als zwei Optionen** oder vielen bzw. langen Werten (zusammen mehr als etwa 42 Zeichen, gezählt mit Innenabstand) steht stattdessen eine Auswahlliste mit allen Kombinationen, etwa „Vanille / 500 g“. Produkte ohne Wahl zeigen an derselben Stelle den Variantennamen („500 g“). Ohne JavaScript steht immer die Auswahlliste.

**Das Set füllt sich sichtbar:** Unten im Fenster steht, was schon im Set ist. Für jedes Stück der Mindestmenge gibt es einen Platz: Leer ist er eine gestrichelte Lücke, gewählte Produkte stehen als Packung darin. Daneben zeigt das Theme „2 von 3“ und was noch fehlt („Noch eins fehlt“, „aus mindestens 3 verschiedenen Produkten“, „Das Set ist komplett“), dazu die Summe und den Knopf. Freigestellte Bilder stehen auf einem Brett, Fotos mit Hintergrund erscheinen als Kacheln. Die Leiste bleibt unten stehen, solange Kunden durch die Liste scrollen, und endet mit dem Set. Bei mehr als acht Stück Mindestmenge zeigt ein Füllbalken den Stand.

**„Darstellung“:** **„Zeilen“** (Standard, oben) oder **„Kacheln“** – je Produkt eine Kachel mit Bild (4 : 3), Name in zwei Zeilen, Preis, festem Platz für zwei Optionen und der Menge über die ganze Breite. Alle Kacheln einer Reihe sind gleich hoch; die Spaltenzahl richtet sich nach der Breite (mindestens etwa 144 px je Kachel: am Handy und in einem Drittel der Seite zwei, in der halben Seite drei). Kacheln brauchen mehr Höhe als Zeilen – gut für wenige Produkte mit aussagekräftigen Bildern. Bereits vorhandene Positionen im Warenkorb bleiben erhalten. Lässt sich das Set mit den gerade bestellbaren Produkten nicht füllen (zu wenige Stück oder zu wenige verschiedene Produkte), blendet der Shop den Block aus; im Editor bleibt er mit einem Hinweis stehen. Mehr als der Bestand lässt sich nicht wählen, und Mengenregeln aus dem B2B-Katalog gelten auch hier.

Unter der Liste steht eine Zelle in der Leitfarbe: oben „2 / 3 gewählt“ mit einem schmalen Füllbalken, der sich mit jeder Auswahl füllt (voll ab der Mindestmenge), darunter die Summe der gewählten Produkte groß und der Knopf. Die Summe rechnet mit den Einzelpreisen; den Rabatt zieht Shopify erst im Warenkorb ab. Bis die Mindestmenge erreicht ist, ist der Knopf nur umrandet und gesperrt. Ohne JavaScript bleibt der Balken leer und die Summe entfällt; das Formular funktioniert trotzdem.

### Set im Abo

Mit **„Set im Abo anbieten“** (Standard: aus) wählen Kunden für das ganze Set zwischen „Einmalkauf“ und Ihren Abo-Plänen, etwa „Alle 30 Tage“. Die Wahl steht zwischen der Liste und der Zelle in der Leitfarbe; „Einmalkauf“ ist vorausgewählt. Mit gewähltem Abo zeigen alle Preise, die Grundpreise und die Summe den Abo-Preis, der Knopf heißt „Abo in den Warenkorb“, und jedes Produkt kommt mit diesem Plan hinein. Ab fünf Plänen steht statt der Zeilen eine Auswahlliste.

So erscheint die Wahl:

1. Ordnen Sie in Ihrer Abo-App **allen** Produkten und Varianten im Set **denselben** Plan zu. Zwei Pläne mit gleichem Namen gelten nicht als derselbe.
2. Schalten Sie im Block **„Set im Abo anbieten“** ein.
3. Fehlt die Wahl, nennt ein Hinweis im Editor das Produkt ohne gemeinsamen Plan.

Es zählen nur Pläne, bei denen jede Lieferung dasselbe kostet und einzeln bezahlt wird. Vorauszahlung, ein Preis, der sich nach einigen Lieferungen ändert, und Vorbestellungen bleiben außen vor: Die Summe des Sets würde dafür nicht stimmen.

**Produkte nur im Abo** stehen mit im Set, sobald die Wahl da ist. Beim Einmalkauf sind sie gesperrt und tragen den Hinweis „Nur im Abo erhältlich“. Das Set muss sich auch ohne sie füllen lassen, sonst blendet es sich aus.

**Rabatt:** Automatische Rabatte gelten in Shopify oft nur beim Einmalkauf. Mit „Angebotstext“ steht deshalb unter der Wahl „Der Mengenrabatt gilt beim Einmalkauf.“, und mit gewähltem Abo verschwindet der Angebotstext. Gilt Ihre Rabattaktion auch für Abos, schalten Sie **„Rabatt gilt auch im Abo“** ein.

Ohne JavaScript erscheint die Wahl nicht, das Set lässt sich dann einmalig kaufen.

## Mengenstaffel

Block **„Mengenstaffel“** auf der Produktseite, **„Art der Staffel“**:

### Packungsgrößen (Varianten)

1. Legen Sie Packungsgrößen als Varianten an, z. B. Option „Packungsgröße“ mit „1 Dose“, „3 Dosen“, „6 Dosen“.
2. Im Block **„Variantenoption“** den Optionsnamen eintragen (leer: die letzte Option).

Der Block zeigt je Größe Preis, Grundpreis und die Ersparnis gegenüber der kleinsten Packung (nur, wenn beide Grundpreise dieselbe Einheit haben, z. B. je 100 g). Ein Klick wechselt die Variante.

### Mengenrabatt

1. Legen Sie unter **Rabatte** einen automatischen Mengenrabatt an, z. B. ab 3 Stück 10 %, ab 6 Stück 15 %.
2. Tragen Sie dieselben Stufen im Block unter **„Stufen“** ein, eine Stufe pro Zeile: `Menge | Rabatt in %`, z. B.

```
1 | 0
3 | 10
6 | 15
```

Die Auswahl setzt die Menge; den Rabatt berechnet Shopify im Warenkorb („Der Mengenrabatt wird im Warenkorb berechnet.“). Halten Sie die Stufen im Block und die Rabattregel immer gleich.

**„Vorausgewählte Stufe“**: „Kleinste Stufe (Mindestmenge)“ (Standard), „Zweite Stufe“ oder „Größte Stufe“ – so ist z. B. der 3er-Pack vorgewählt; Menge und Summe im Kaufknopf folgen beim Laden der Seite. Es zählen nur Stufen, die die Mengenregel des Produkts erlaubt. „Größte Stufe“ ist die letzte Zeile der Liste; tragen Sie die Stufen aufsteigend ein.

**Wo der Rabatt gilt:** Der Block zeigt einen Rabatt nur dort, wo ihn der Warenkorb auch abzieht – stellen Sie ihn so ein wie Ihre Rabattaktion in Shopify. **„Rabatt gilt auch im Abo“** (Standard: an): Schalten Sie das aus, wenn Ihre automatische Rabattaktion nicht für Abos gilt; mit gewähltem Abo zeigt die Staffel dann die Mengen ohne Rabatt und Schild, dazu den Satz „Der Mengenrabatt gilt beim Einmalkauf.“ **„Rabatt nur für Varianten“**: Gilt die Aktion nur für bestimmte Varianten (z. B. Nachfüllbeutel, nicht die Flasche), tragen Sie Teile des Variantentitels oder der Artikelnummer ein, durch Komma getrennt, z. B. `Nachfüllbeutel` oder `-NB`. Die Artikelnummer ist in allen Sprachen gleich und deshalb in mehrsprachigen Shops die sichere Wahl. Leer: alle Varianten.

**Stufen je Produkt:** Brauchen einzelne Produkte andere Stufen, tragen Sie im Block unter **„Metafeld: Stufen je Produkt“** ein Produkt-Metafeld ein (Format `namespace.schlüssel`, z. B. `custom.mengenstaffel`):

1. **Einstellungen → Metafelder und Metaobjekte → Produkte → Definition hinzufügen**, Typ **„Mehrzeiliger Text“**. Ebenfalls lesbar: „Liste von einzeiligen Texten“ (ein Eintrag je Stufe) und „Einzeiliger Text“ (nur eine Stufe).
2. Am Produkt die Stufen wie im Feld „Stufen“ eintragen, eine Stufe pro Zeile: `Menge | Rabatt in %`, z. B. `3 | 5`. Die Menge ist eine ganze Zahl über 0, der Rabatt 0–99.
3. Hat ein Produkt das Metafeld mit mindestens einer lesbaren Menge, ersetzt es die Stufen des Blocks für dieses Produkt. Ist es leer, hat es einen anderen Typ (z. B. Zahl oder JSON) oder steht keine lesbare Menge darin, gelten die Stufen des Blocks.

Den Rabatt rechnet auch hier die automatische Rabattaktion in Shopify; sie muss zu den Stufen des Produkts passen. Beide Einstellungen erscheinen nur bei „Mengenrabatt“.

## Feste Bundles

Für Bundles, die als eigenes Produkt verkauft werden (z. B. mit der App „Shopify Bundles“), gibt es die Vorlage `product.bundle` mit dem Block **„Set-Inhalt (Bundle)“**. Er listet die enthaltenen Produkte und ihre Mengen in Zeilen wie im Set und zeigt die Ersparnis gegenüber dem Einzelkauf in einer Zelle in der Leitfarbe.

Der Block liest die Varianten-Metafelder **„Metafeld: Produkte im Bundle“** (Standard `custom.component_reference`) und **„Metafeld: Mengen“** (Standard `custom.component_quantities`). Ohne diese Daten blendet er sich aus.

## Erneut bestellen

Der Block **„Erneut bestellen“** zeigt angemeldeten Kunden ihre letzte Bestellung (**„Anzahl Positionen“**) und legt alle verfügbaren Positionen mit einem Klick erneut in den Warenkorb. Ist weniger da als damals bestellt oder gilt inzwischen eine Mindestmenge, steht die Menge, die heute geht, mit Grund in der Zeile. Für Gäste und Kunden ohne Bestellung blendet er sich aus. Voraussetzung: Kundenkonten sind aktiviert. Die Packungen stehen nebeneinander auf einem Brett, darunter Name, Menge und Variante („2 × 180 Kapseln“) und Hinweise wie „Ausverkauft“ oder „Vorbestellung: Mitte Dezember“. Am Handy lassen sich ab fünf Artikeln die Packungen seitlich wischen.

### Restreichweite

Mit **„Restreichweite zeigen“** (Standard: aus, in den Startseiten der Stile Refill und Mortar an) schätzt der Block je Artikel, wie lange er noch reicht. Die Packung ist dann so weit gefüllt, wie der Vorrat noch reicht: oben blass, unten voll, dazwischen eine Linie. Daneben steht groß „Noch etwa 8 Tage übrig“; ist der Vorrat zu Ende, steht dort „Seit etwa 5 Tagen aufgebraucht“. Das braucht ein freigestelltes Produktbild (PNG oder WebP mit Transparenz) oder, mit der Theme-Einstellung **„Produktfotos auf weißem Grund freistellen“**, ein Studiofoto auf einfarbigem hellem Grund. Andere Fotos stehen ganz da, mit einem schmalen Füllbalken darunter.

Gerechnet wird mit **Portionen pro Packung** mal Menge, geteilt durch **Portionen pro Tag** (ohne Angabe eine), siehe [Produktdaten](09-product-data.md). Gezählt wird ab dem Tag, an dem Sie den Artikel als versendet markiert haben, sonst ab der Bestellung. Zählt Ihr Shop die Reichweite in Portionen, steht dort „Noch etwa 16 Tassen übrig“; dafür braucht das Produkt „Portionen pro Tag“.

Ohne Angabe bleiben:

- Produkte ohne Portionen pro Packung
- Artikel aus einem Abo – dort steht „Im Abo bestellt“
- Gratisproben, stornierte und erstattete Bestellungen sowie Vorbestellungen, die noch nicht verschickt sind
- Artikel, die seit mehr als 90 Tagen aufgebraucht sein müssten

**„Reihenfolge“**: „Wie bestellt“ (Standard) oder „Dringendstes zuerst“. Dann steht oben, was schon aufgebraucht ist oder als Nächstes ausgeht, und **„Anzahl Positionen“** zählt in dieser Reihenfolge.

Die Angabe ist eine Schätzung, deshalb steht überall „etwa“. Das Theme sieht nur die letzte Bestellung: Wer unregelmäßig verbraucht oder anderswo nachkauft, liest eine zu hohe oder zu niedrige Zahl.

### Kurzer Hinweis

**„Darstellung“** → **„Kurzer Hinweis“** zeigt statt der Liste nur den Artikel, der als Nächstes ausgeht: Bild, Name, Restreichweite und den Knopf „Nachbestellen“, der genau diesen Artikel in der bestellten Menge in den Warenkorb legt. Ein Link führt zur ganzen Bestellung. Der Hinweis erscheint, wenn der Artikel höchstens so viele Tage reicht, wie unter **„Zeigen ab so vielen Tagen Restreichweite“** steht (Standard 14), oder schon aufgebraucht ist. Vorher ist im Shop nichts zu sehen, auch kein leerer Abschnitt. Artikel, die schon im Warenkorb liegen, lässt er aus. So steht er auf der Startseite im Stil Pumice.

Zum Gestalten hilft in beiden Fällen **„Im Editor mit Beispieldaten zeigen“**.

## Dynamische Checkout-Buttons

Buttons wie PayPal, Apple Pay oder Shop Pay schalten Sie getrennt ein:

- Produktseite: Block **„Kauf-Buttons“** → **„Dynamische Checkout-Buttons anzeigen“** (standardmäßig an; bei Produkten mit Abo immer ausgeblendet, bei Geschenkgutscheinen, solange „An jemand anderen senden“ gewählt ist).
- Warenkorbseite: Block **„Warenkorb: Übersicht“** → **„Dynamische Checkout-Buttons anzeigen“**.

Welche Zahlungsarten erscheinen, legen Sie unter **Einstellungen → Zahlungen** fest.

**Aussehen:** Im Block **„Kauf-Buttons“** wählen Sie unter **„Stil des Knopfs „Jetzt kaufen““**, wie der Knopf ohne Markenlogo aussieht: **„Umriss (wie Sekundär-Buttons)“** (Standard, damit „In den Warenkorb“ der auffälligste Knopf bleibt), **„Fläche (wie Primär-Buttons)“** oder **„Shopify-Standard“**. Ecken und Höhe folgen in allen Fällen den Theme-Buttons (Theme-Einstellungen → „Layout“ → „Ecken“ → „Buttons“). Gebrandete Knöpfe wie Shop Pay, PayPal, Apple Pay oder Google Pay stellt Shopify in einem abgeschlossenen Bereich dar: Das Theme kann dort nur Ecken und Höhe anpassen (auch im Warenkorb), Farben, Schrift und Hover legt der Zahlungsanbieter fest.
