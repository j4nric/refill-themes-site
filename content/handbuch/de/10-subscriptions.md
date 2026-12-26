# Abo

Refill arbeitet mit jeder Abo-App, die Shopify **Selling Plans** nutzt, zum Beispiel mit der App „Shopify Subscriptions“. Das Theme zeigt die Abo-Pläne an, berechnet Ersparnis, Preis pro Tag und Liefertermine. Abschluss, Abrechnung und Verwaltung der Abos übernimmt die App.

## 1. Abo-Plan anlegen

1. Installieren Sie eine Abo-App, z. B. „Shopify Subscriptions“.
2. Legen Sie in der App einen Plan an, z. B. „Spar-Abo“ mit Lieferung alle 30, 60 und 90 Tage und einem Rabatt.
3. Ordnen Sie den Plan den gewünschten Produkten zu.
4. Hinterlegen Sie unter **Einstellungen → Richtlinien** eine Kündigungsrichtlinie für Abos. Das Theme verlinkt sie dann als „Abo-Bedingungen“ unter den Kaufoptionen der Produktseite und in der Schnellansicht.

**Benennung der Lieferintervalle:** Die Lieferzeitleiste liest das Intervall aus der ersten Option bzw. dem Namen des Plans. Erkannt werden eine Zahl plus Tag, Woche oder Monat, z. B. „30 Tage“, „Alle 2 Wochen“, „1 Monat“, „Every 2 weeks“. Monate zählen 30 Tage. Ohne erkennbares Intervall entfällt die Zeitleiste; das Abo funktioniert trotzdem.

### Plannamen in der Sprache des Shops

Die Namen der Pläne kommen aus der Abo-App. „Shopify Subscriptions“ legt sie in der Sprache des Admins an, z. B. „Deliver every 3 weeks, 15% off“, und übersetzt sie selbst in die Sprachen Ihres Shops – aber nur, wenn die Sprache beim Speichern des Plans schon im Shop aktiv war. Stehen auf Ihrer deutschen Seite englische Plannamen, haben Sie zwei Wege:

**A. Im Theme benennen (Storefront):** **Theme-Einstellungen → „Produktdaten“ → „Abo-Pläne mit eigenem Text benennen“** (standardmäßig aus). Das Theme setzt den Namen dann aus Intervall und Rabatt des Plans in der Sprache der Seite zusammen, z. B. „Alle 3 Wochen · 15 % Rabatt“, auf Englisch „Every 3 weeks · 15% off“. Das gilt für Kaufoptionen, Schnellansicht, Produktkarten, fixierte Kaufleiste, „Häufig zusammen gekauft“, Rechner und Warenkorb.
- Erkennt das Theme das Intervall nicht sicher (z. B. „Monatsabo“ ohne Zahl, „alle dreizehn Tage“) oder liefert der Plan nicht wiederkehrend (Vorbestellung, Testkauf), bleibt der Name aus der App.
- Rabatt: Prozent oder fester Betrag. Bei einem Festpreis oder zwei Preisstufen („erste Lieferung −20 %, danach −10 %“) zeigt der Name nur das Intervall; den Preis zeigt die Zeile ohnehin.
- Vorausbezahlte Abos bekommen in Listen ohne Preis den Zusatz „6 Lieferungen im Voraus bezahlt“, auch hinter dem Namen aus der App.
- Zusätze im Plannamen wie „jederzeit kündbar“ entfallen dabei. Deshalb ist die Einstellung standardmäßig aus.
- **Checkout, Bestellbestätigung, Kundenkonto und E-Mails zeigen immer den Namen aus der App.** Diese Seiten rendert Shopify, nicht das Theme.

**B. In der App übersetzen (überall, auch Checkout und Bestellbestätigung):**
1. Prüfen Sie unter **Einstellungen → Sprachen**, dass alle Sprachen Ihres Shops aktiv bzw. veröffentlicht sind.
2. Öffnen Sie **Apps → Subscriptions → Pläne** und den Plan (die Abo-Gruppe, z. B. „Spar-Abo“).
3. Klicken Sie ohne Änderung auf **Speichern**. Shopify Subscriptions erzeugt dann die Übersetzungen der Plannamen für alle unterstützten Sprachen (u. a. Deutsch, Englisch, Französisch, Italienisch, Spanisch, Niederländisch, Dänisch, Schwedisch, Finnisch, Polnisch, Tschechisch, Portugiesisch). Das kann einige Minuten dauern; prüfen Sie es im Shop mit der Sprachauswahl. Nötig ist das für Pläne, die vor dem 20. März 2024 angelegt, aus einem anderen Shop importiert oder vor dem Hinzufügen einer Sprache gespeichert wurden.
4. Eigene Formulierungen (wenn der Export den Inhalt „Selling plans“ anbietet; in Shopifys Hilfe nicht ausdrücklich genannt): **Einstellungen → Sprachen → Exportieren**, Inhalt „Selling plans“ (Verkaufspläne) wählen, in der CSV-Datei die Spalte „Translated content“ ausfüllen und unter **Einstellungen → Sprachen → Importieren** wieder einlesen. Achtung: Erneutes Speichern des Plans in der App überschreibt importierte Übersetzungen der Plannamen.
5. Die App „Translate & Adapt“ führt Abo-Pläne laut Händlerberichten nicht als übersetzbaren Inhalt; technisch sind Plan- und Gruppennamen übersetzbare Ressourcen (Typen `SELLING_PLAN` mit `name`, `option1`–`option3`, `description` und `SELLING_PLAN_GROUP` mit `name`, `option1`–`option3`), andere Übersetzungs-Apps können sie also über die Shopify-Schnittstelle bearbeiten.

Quellen: Shopify-Hilfe „Translations for subscription plans“ (help.shopify.com/en/manual/products/purchase-options/shopify-subscriptions/translate-subscription-plans), Shopify-Hilfe „Übersetzungen exportieren und importieren“ (help.shopify.com/de/manual/markets/languages/translate), Admin-API `TranslatableResourceType` (shopify.dev/docs/api/admin-graphql/latest/enums/TranslatableResourceType). Stand 27.11.2026.

Mit Weg B sind die Namen schon richtig; die Theme-Einstellung brauchen Sie dann nicht.

## 2. Kaufoptionen auf der Produktseite

Der Block **„Kaufoptionen“** ist in allen Produktvorlagen enthalten. Er erscheint nur bei Produkten mit Abo-Plänen.

- Das Abo steht zuerst, der Einmalkauf danach. Mit der Einstellung **„Darstellung“** wählen Sie zwischen Reitern und Zeilen (siehe unten).
- Ein Wechsel aktualisiert Preis, Kennzahlen (Preis pro Tag mit Abo-Preis) und Zeitleiste ohne Neuladen der Seite.
- Der Kaufknopf heißt mit gewähltem Abo „Abo in den Warenkorb“, beim Einmalkauf „In den Warenkorb“ – ebenso in der fixierten Kaufleiste und in der Schnellansicht.
- Darunter steht der Link „Abo-Bedingungen“, sobald Sie unter **Einstellungen → Richtlinien** eine Abo-Richtlinie eingetragen haben. Eine Einstellung im Theme gibt es dafür nicht.

Einstellungen im Block: **„Darstellung“**, **„Füllbalken mit Lieferterminen anzeigen“** und **„Intervall passend zur Reichweite empfehlen“**.

### Reiter oder Zeilen

| Darstellung | So sieht es aus |
|---|---|
| „Reiter“ | „Abo“ und „Einmalkauf“ stehen nebeneinander, beide mit Preis und Grundpreis. Ist das Abo gewählt, erscheinen darunter die Lieferabstände als Felder mit ihrem Rabatt („30 Tage · passt zur Packung · −10 %“), der Füllbalken und der Satz „Du sparst 3,49 € pro Lieferung. Danach alle 30 Tage.“ Beim Einmalkauf nennt der Reiter „Abo“ den niedrigsten Preis mit „ab“ und alle Abstände. |
| „Zeilen“ | Eine Zeile je Kaufart untereinander, mit Ersparnis in Prozent und als Betrag. |

- Neue Blöcke und die mitgelieferten Vorlagen zeigen Reiter, bestehende Blöcke behalten nach dem Update die Zeilen.
- Ein Klick auf „Abo“ wählt den Abstand, der zur Packung passt, oder den zuletzt gewählten.
- Reiter brauchen **eine Plan-Gruppe mit höchstens vier Abständen**, die das Theme am Plannamen erkennt („Alle 30 Tage“, „Deliver every 3 weeks“). Bei mehreren Gruppen, Vorauszahlung, Einstiegsrabatt, Vorbestellungen und Plänen ohne erkennbaren Abstand („Monatsabo“) zeigt der Block von selbst die Zeilen, auch wenn „Reiter“ eingestellt ist.
- Der Block **„Hervorgehobenes Produkt“** hat dieselbe Einstellung unter „Kaufoptionen (Abo) anzeigen“. Die Schnellansicht bleibt bei Zeilen.

### Intervall passend zur Reichweite

Mit **„Intervall passend zur Reichweite empfehlen“** (standardmäßig an) vergleicht der Block die Reichweite der gewählten Packung mit den Lieferintervallen der Pläne:

- Empfohlen wird der Plan mit dem längsten Intervall, das die Packung noch abdeckt (mit etwa 10 % Spielraum). Reicht die Packung bis zur nächsten Lieferung, aber nicht viel länger (höchstens das Anderthalbfache des Intervalls), trägt er den Hinweis „Passt zur Packung · reicht 30 Tage“.
- Ist bei „Abo vorauswählen“ noch kein Plan gewählt, wird dieser Plan vorausgewählt statt des ersten.
- Ist das gewählte Intervall länger, als die Packung reicht, erscheint ein Hinweis („Diese Packung reicht etwa 30 Tage, geliefert wird alle 60 Tage. Ein kürzeres Intervall verhindert eine Lücke.“).

Dafür braucht das Produkt Portionen-Angaben (Portionen pro Packung, optional Portionen pro Tag), siehe [Produktdaten](09-product-data.md). Ohne diese Angaben verhält sich der Block wie ohne die Einstellung.

### Viele Intervalle, mehrere Abo-Gruppen

- **Bis zu vier Pläne** in einer Gruppe stehen als Felder unter dem Reiter „Abo“ bzw. als einzelne Zeilen untereinander.
- **Ab fünf Plänen** zeigt das Theme eine Zeile mit dem Namen der Gruppe (z. B. „Spar-Abo“) und darunter das Auswahlfeld „Lieferintervall“. Preis, Ersparnis und Grundpreis der Zeile gehören zum Intervall im Feld; der Vorschlag passend zur Reichweite ist schon eingestellt. Gezählt wird je Variante, denn nicht jede Größe muss jeden Plan anbieten. Ohne JavaScript steht jeder Plan als eigene Zeile da.
- **Mehrere Gruppen** an einem Produkt, z. B. „Spar-Abo“ und „Vorauszahlung“: Der Name der Gruppe steht über ihren Zeilen. Wählen Sie in der Abo-App darum Gruppennamen, die Ihre Kunden verstehen. Bei nur einer Gruppe mit bis zu vier Plänen erscheint der Name nicht.

### Vorausbezahlte Abos

Mit manchen Abo-Apps bezahlen Kunden mehrere Lieferungen auf einmal, z. B. sechs Lieferungen für 48 €. Das Theme erkennt solche Pläne selbst:

- **Verglichen wird immer eine Lieferung.** Kaufoptionen, Produktkarten, Vergleich, Grundpreis, Preis pro Tag und Ersparnis rechnen mit 8,00 € „pro Lieferung“, dazu steht „48,00 € für 6 Lieferungen im Voraus“.
- **Was heute bezahlt wird,** steht im Kaufknopf, in der Kaufleiste und im Warenkorb: 48,00 €, dazu „6 Lieferungen im Voraus bezahlt“.
- Vorausgewählt oder von den Rechnern empfohlen wird ein vorausbezahltes Abo nur, wenn das Produkt kein anderes hat.

### Der Preis ändert sich nach den ersten Lieferungen

Hat ein Plan zwei Preisstufen, z. B. 20 % auf die erste Lieferung und danach 10 %, steht in den Kaufoptionen „ab 8,00 €“ und darunter „Erste Lieferung 8,00 €, danach 9,00 €“. Das Etikett nennt den größten Rabatt mit „bis zu −20 %“. Denselben Satz zeigen Preisblock, Schnellansicht und die Position im Warenkorb (dort für die gewählte Menge). Es funktioniert auch umgekehrt, wenn der Rabatt mit der Zeit steigt.

### Vorbestellung und „Erst testen“ aus einer App

Apps für Vorbestellungen oder „Erst testen, dann bezahlen“ legen ebenfalls Verkaufspläne an, aber ohne wiederkehrende Lieferung. Das Theme behandelt sie nicht als Abo:

- Sie stehen als Zeile in den Kaufoptionen, sind aber nicht vorausgewählt. Ausnahme: Sie bieten das Produkt nur mit einem solchen Plan an.
- Berechnet der Plan beim Kauf nur einen Teil, steht in den Kaufoptionen, in der Schnellansicht und im Warenkorb „Heute fällig: …“.
- Abo-Rabatt auf der Karte, Abo-Ersparnis, Füllbalken mit Lieferterminen und Rechner berücksichtigen sie nicht.

### Vorlage „Produkt (Abo)“

Die Vorlage `product.subscription` stellt die Kaufoptionen direkt unter den Preis, vor die Kennzahlen. Weisen Sie sie Produkten zu, die Sie vor allem im Abo verkaufen: Produkt öffnen → **„Theme-Vorlage“** → `subscription`.

## 3. Abo vorauswählen

**Theme-Einstellungen → „Produktdaten“ → „Abo vorauswählen“**. In neuen Shops ist die Einstellung in allen drei Stilen aus: Shopify empfiehlt, beim ersten Aufruf den Einmalkauf zu zeigen. Schalten Sie sie ein, wenn Ihr Shop vor allem vom Abo lebt (so im Demo-Shop Nordform). In Shops, die das Theme schon nutzen, ändert ein Update den gespeicherten Wert nicht; ein Wechsel des Stils übernimmt den Wert des Stils.

Ist sie an, gilt:

- Produkte mit Abo-Plänen öffnen mit einem Abo-Plan statt mit dem Einmalkauf.
- Links im Theme (Produktkarten, Suche, Empfehlungen) führen direkt zum ersten Plan, damit Preis und Auswahl von Anfang an übereinstimmen.
- Wird die Produktseite ohne Plan aufgerufen (z. B. aus einer Suchmaschine), wählt das Theme den zur Reichweite passenden Plan, sonst den ersten. Die Seite kommt so schon vom Server: Preis, Knopf und Kaufleiste zeigen gleich das Abo, ohne Nachladen – auch ohne JavaScript; dann landet das Abo im Warenkorb. Dasselbe gilt für den Block „Hervorgehobenes Produkt“.
- Kunden können jederzeit „Einmalkauf“ wählen; diese Wahl bleibt erhalten.

Wenn ein Produkt in der App als „nur im Abo erhältlich“ eingerichtet ist, ist der erste Plan immer gewählt. Ordnen Sie dann jeder Variante mindestens einen Plan zu: Eine Variante ohne Plan nimmt Shopify nicht in den Warenkorb; das Theme zeigt sie als „Nicht verfügbar“, Routine und „Häufig zusammen gekauft“ bieten sie nicht an.

**Je Produkt abweichend:** Mit dem Produkt-Metafeld aus **„Metafeld: Abo vorauswählen“** (Standard `custom.subscription_default`, Typ **Wahr oder falsch**) legen Sie für einzelne Produkte fest, ob das Abo vorausgewählt ist – unabhängig von der Theme-Einstellung. Ohne Wert gilt die Theme-Einstellung. Beispiel Teeshop: „Abo vorauswählen“ an, bei den Gewürzen das Metafeld auf „falsch“ – Tee öffnet im Abo, Gewürze im Einmalkauf. Das Metafeld gilt überall, wo die Einstellung wirkt: Links, Schnellkauf auf der Karte, Schnellansicht und Produktseite.

## 4. Lieferzeitleiste

Bei gewähltem Abo zeigt ein Füllbalken unter den Kaufart-Zeilen, was die Packung bis zur nächsten Lieferung abdeckt (dieselbe Skala haben Etikett-Tafel, Block „Füllbalken“, „Abo in Schritten“ und Warenkorb): Der ganze Balken ist die Packung, dunkel bis zur nächsten Lieferung („30 Tage bis Lieferung 2“), hell mit Teilstrichen die Reserve, die dann noch da ist („+15 Tage“). Reicht die Packung kürzer als das Intervall, bleibt der Rest bis zur Lieferung leer („22 Tage Vorrat“). Ohne Portionsangabe ist der Balken voll. Mit „Reichweite zählen in: Portionen“ rechnet der Balken in Portionen („50 Tassen je Packung“) und braucht dafür die Portionen pro Tag, siehe [Produktdaten](09-product-data.md#reichweite-in-portionen-statt-tagen). Darunter stehen die Marken:

| Punkt | Beispiel | Woher |
|---|---|---|
| Heute | „Heute“ | – |
| Erste Lieferung | „bis 25.11. · Bei dir“ | dasselbe Datum wie im Block „Lieferdatum“ (Bestellschluss, Bearbeitungszeit, Laufzeit, Lieferzeit des Produkts), siehe [Produktseite](06-product-page.md#lieferdatum) |
| Nächste Lieferung | „26.12. · 2. Lieferung“ | Bestelltag plus Intervall des gewählten Plans – wie die Abo-App die Folgebestellungen auslöst und genauso wie im Warenkorb |

Darunter steht „Danach alle 30 Tage. Ändern oder kündigen im Kundenkonto.“ Steht kein Block „Lieferdatum“ auf der Seite, entfällt „Bei dir“. Die Termine sind eine Vorschau aus dem Intervall des Plans; maßgeblich sind die Termine der Abo-App. Ohne JavaScript zeigt der Balken „Heute“ und die nächste Lieferung ab heute; die Kaufart-Zeilen bleiben wählbar.

## 5. Abo auf Produktkarten

Produktkarten von Abo-Produkten zeigen über dem Preis die Zeile „Abo · −10 %“ mit der höchsten prozentualen Ersparnis der Pläne (Ort und Inhalt: [Badges](05-collections.md#badges)). Gilt sie nicht für jede Lieferung („10 %, ab der 4. Lieferung 15 %“), steht „bis zu“ davor: „bis zu −15 %“ – so auch in den Kaufoptionen, im Warenkorb und im Produktvergleich. Bei vorausbezahlten Abos zeigt die Karte den Preis je Lieferung und darunter „48,00 € für 6 Lieferungen im Voraus“.

Ist **„Schnellkauf auf Produktkarten“** aktiv, gilt:

- Produkte **ohne** Varianten landen direkt im Warenkorb – bei aktivem „Abo vorauswählen“ mit dem ersten Abo-Plan, sonst als Einmalkauf. Mit Abo zeigt die Karte den Abo-Preis, den Einmalpreis durchgestrichen, und der Knopf heißt „Im Abo dazu“; wählt die Kundin auf der Karte eine Größe ohne Abo, gilt dort wieder der Einmalkauf.
- Produkte **mit** Varianten: Mit **„Varianten auf der Karte wählen“** wählen Kunden Geschmack oder Packungsgröße direkt auf der Karte, der Knopf legt die Variante mit dem ersten Abo-Plan in den Warenkorb (bei aktivem „Abo vorauswählen“). Produkte mit weiteren Optionen oder nur im Abo öffnen die Schnellansicht, in der Kunden Variante und Kaufoption wählen. Siehe [Kollektionen und Produktkarten](05-collections.md#varianten-auf-der-karte).

## 6. Abo im Warenkorb

- Abo-Positionen zeigen den Namen des Plans als kleines Etikett und darunter die Reichweite mit der nächsten Lieferung, z. B. „Reicht 30 Tage · Nächste: 28.12.“, mit einem schmalen Füllbalken: voll, wenn die gelieferte Menge bis zur nächsten Lieferung reicht. Die nächste Lieferung rechnet wie auf der Produktseite ab dem Bestelltag plus Intervall (ohne erkennbares Intervall entfällt sie, ohne Portionen pro Packung entfallen Reichweite und Balken).
- Der Preis ohne Abo steht durchgestrichen neben dem Abo-Preis, damit die Ersparnis sichtbar bleibt.
- **Vorausbezahltes Abo:** Der Preis gilt für alle Lieferungen, darüber steht „6 Lieferungen im Voraus bezahlt“; durchgestrichen ist der Einzelpreis derselben Zahl von Lieferungen. **Zwei Preisstufen:** „Erste Lieferung 16,00 €, danach 18,00 €“ für die Menge der Position; mit einem Rabatt auf die Position entfällt der Satz.
- **Abo ändern:** Ein Klick auf den Plan einer Abo-Position („Alle 30 Tage · −10 %“) öffnet darunter dieselbe Liste wie beim Wechsel zum Abo (Zeilen mit Kästchen), mit allen Plänen der Variante und „Einmalkauf“ (nicht bei Produkten, die es nur im Abo gibt); der aktuelle Plan ist gewählt, „Übernehmen“ stellt um. Danach steht der Tastaturfokus wieder auf dem Plan. Ohne JavaScript führt der Klick zur Produktseite.
- Positionen **ohne** Abo, deren Produkt einen Plan hat, bieten einen Wechsel an: als Textlink „Im Abo 1,99 € sparen“ (die Ersparnis für die Menge der Position; wo Shopify den Abo-Preis nicht nennt, „Im Abo 10 % sparen“) bzw. „Als Abo bestellen“. Hat die Variante einen Plan, stellt ein Klick die Position darauf um (den Plannamen hören nur Screenreader); ist dieser Plan vorausbezahlt, öffnet sich erst die Liste. Bei mehreren Plänen öffnet der Hinweis eine Liste der Pläne mit Planname und Ersparnis (der erste ist gewählt, lange Namen brechen um und bleiben am Handy ganz lesbar), „Übernehmen“ stellt um; unterscheiden sich die Ersparnisse, heißt der Hinweis „Im Abo bis zu 2,98 € sparen“. Ohne JavaScript führt er zur Produktseite.
- Dynamische Checkout-Buttons (PayPal, Apple Pay, Shop Pay) sind auf Produktseiten mit Abo ausgeblendet, weil sie Abos nicht abbilden.

## 7. Kundenportal verlinken

Das Konto in der Kopfzeile ist Shopifys **Konto-Komponente**: Ein Klick öffnet ein Fenster mit Anmeldung (auch „Mit Shop anmelden“) und den Links des Menüs **„Customer account main menu“**. Den Link zum Abo-Portal fügen Sie dort hinzu:

1. Kopieren Sie in der Abo-App die Adresse des Kundenportals (bei Shopify Subscriptions erscheint „Abonnements“ im Kundenkonto automatisch).
2. **Onlineshop → Navigation** → Menü **„Customer account main menu“** öffnen.
3. Menüpunkt hinzufügen, z. B. „Abos verwalten“, und die Adresse eintragen.

Voraussetzung: Kundenkonten sind unter **Einstellungen → Kundenkonten** aktiviert, und im Block **„Suche, Konto, Warenkorb“** ist **„Konto anzeigen“** eingeschaltet.

## 8. Nachkaufen ohne Abo

Für Kunden ohne Abo gibt es den Block **„Erneut bestellen“** (auf der Startseite enthalten): Angemeldete Kunden sehen ihre letzte Bestellung und legen alle verfügbaren Positionen mit einem Klick erneut in den Warenkorb. Abo-Positionen werden dabei als Einmalkauf übernommen. Für Gäste blendet sich der Abschnitt aus.

Auf Wunsch schätzt der Block, wie lange die Artikel noch reichen („Reicht noch etwa 8 Tage“), oder zeigt nur einen kurzen Hinweis mit Knopf, sobald etwas ausgeht, siehe [Restreichweite](07-cart-and-checkout.md#restreichweite).

## 9. Reichweiten- und Ersparnisrechner

Zwei Blöcke für die Produktseite helfen beim Entscheiden fürs Abo. Beide rechnen nur mit Ihren Produktdaten und Preisen – ohne Aussagen zur Wirkung. Sie brauchen **Portionen pro Packung** (optional **Portionen pro Tag**), siehe [Produktdaten](09-product-data.md). Fehlen diese Angaben bei einem Produkt oder einer Variante, blenden sich die Blöcke aus; im Editor steht dann ein Hinweis.

### Reichweitenrechner „Wie lange reicht das?“

Der Rechner ist ein Satz: „Bei 2 Tassen pro Tag reicht eine Packung 25 Tage, bis 20. Januar.“ Kunden ändern darin die Zahl (mit Minus und Plus oder als Eingabe) und „pro Tag“ oder „pro Woche“ und sehen sofort:

- **Das Ergebnis im Satz:** wie lange eine Packung der gewählten Variante reicht (Portionen pro Packung ÷ Verbrauch).
- **Der passende Plan** in der Zeile darunter („Alle 30 Tage passt.“): der Abo-Plan mit dem längsten Lieferintervall, das der Vorrat noch abdeckt (wie die Empfehlung in den Kaufoptionen, mit etwa 10 % Spielraum; gerechnet mit ganzen Tagen wie die angezeigte Reichweite, damit Rechner und Kaufoptionen denselben Plan empfehlen). Ist jedes Intervall länger als der Vorrat, erscheint das kürzeste mit einem Hinweis. Reicht die Packung mehr als doppelt so lang wie das längste Intervall, steht statt einer Empfehlung, dass ein Einmalkauf besser passt.
- **„Dieses Intervall wählen“** wählt den Plan im Block „Kaufoptionen“; Preis, Kennzahlen und Lieferzeitleiste ändern sich wie bei einer Auswahl von Hand.

Der Startwert ist „Portionen pro Tag“ aus den Produktdaten. Die Einheit im Satz folgt der Theme-Einstellung **„Bezeichnung der Portion“**, z. B. „Tassen“, „Dosen“ oder „Anwendungen“.

Mit **„Aufklappbar“** wird der Rechner eine Zeile im [Datenblatt](06-product-page.md#datenblatt-unter-dem-kaufknopf): Die Reichweite („45 Tage“) steht auch zugeklappt da und folgt Größe und Verbrauch. Der Ersparnisrechner kann dasselbe („spart 27,92 €“).

Einstellungen: **Überschrift** (leer: „Wie lange reicht das?“), **Text**, **Verbrauch eingeben pro** Tag oder Woche (Voreinstellung, Kunden können wechseln), **Packung im Satz** (z. B. „eine Dose“ oder „ein Beutel“, auch aus einem Metafeld; leer: „eine Packung“), **Bezeichnung des Eingabefelds** (liest nur der Screenreader vor; leer: automatisch), **Passendes Abo-Intervall empfehlen**. Ohne Abo-Pläne zeigt der Block nur die Reichweite.

Das Ergebnis steht im Satz auf der Leitfarbe; Satz und Plan folgen jeder Eingabe.

Auch im Block **„Hervorgehobenes Produkt“** verfügbar: **„Reichweitenrechner anzeigen“** (Standard aus).

### Ersparnisrechner

Zeigt eine große Zahl, die Ersparnis im Jahr, und darunter zwei Balken: Einzelkauf und Abo im Verhältnis ihrer Kosten. Mit „Verbrauch eingeben lassen“ steht der Verbrauch als Satz darüber („Bei 2 Tassen pro Tag“). Gerechnet wird so:

- **Packungen** im Jahr: 365 Tage ÷ Reichweite, gerundet.
- **Einzelkauf:** Packungen × Preis der gewählten Variante.
- **Im Abo:** dieselben Packungen; so viele davon zum Preis des passenden Plans, wie der Plan im Jahr liefert (365 Tage ÷ Lieferintervall, gerundet), den Rest zum Einzelpreis. Beispiel: Packung reicht 22 Tage, Plan liefert alle 30 Tage – 17 Packungen im Jahr, davon 12 im Abo und 5 einzeln. Staffelt die Abo-App den Rabatt (z. B. „erste 3 Lieferungen −20 %, danach −10 %“), rechnet der Block jede Stufe mit, bei vorausbezahlten Abos mit dem Preis je Lieferung.
- **Ersparnis:** die Differenz, groß über den Balken. Ohne Preisvorteil entfallen Zahl und Balken.
- **Weniger Verpackung** (optional): Gramm Verpackung, die eine Packung gegenüber dem Neukauf spart, × Packungen. Quelle: ein Zahlen-Metafeld (Einstellung **„Metafeld: gesparte Verpackung je Packung (g)“**, z. B. `custom.packaging_saved`; Varianten-Metafeld vor Produkt-Metafeld, so gilt der Wert nur für den Nachfüllbeutel) oder ein fester Wert.

Einstellungen: **Überschrift** (leer: „Abo oder Einzelkauf?“), **Text**, **Verbrauch eingeben lassen**, **Verbrauch eingeben pro** (erscheint nur damit), **Bezeichnung des Eingabefelds**, **Hinweis zur Schätzung anzeigen** („Schätzung … ohne Versandkosten. Packungen über die Abo-Lieferungen hinaus sind zum Einzelpreis gerechnet.“), dazu die Verpackungsangaben (die **Bezeichnung** erscheint, sobald eine Verpackungsangabe eingetragen ist).

**Zusammenspiel:** Stehen beide Blöcke auf einer Seite, teilen sie den Verbrauch – eine Eingabe im Reichweitenrechner rechnet auch die Ersparnis neu. Schalten Sie dann im Ersparnisrechner **„Verbrauch eingeben lassen“** aus, damit es nur ein Eingabefeld gibt (so in den mitgelieferten Produktvorlagen).

**Ohne JavaScript** zeigen beide Blöcke das Ergebnis für den Startwert, ohne Eingabefeld.

| Branche | Reichweitenrechner | Ersparnisrechner |
|---|---|---|
| Nahrungsergänzung (Refill) | „Wie lange reicht eine Dose?“ – Tagesdosen pro Tag | Spar-Abo gegenüber Einzelkauf |
| Tee und Gewürze (Mortar) | „Wie lange reicht der Tee?“ – Tassen pro Tag | Lieblingstee im Abo |
| Naturkosmetik (Pumice) | „Wie lange reicht eine Nachfüllung?“ – Anwendungen pro Woche | Nachfüllen im Abo, dazu weniger Verpackung |

## 10. Set im Abo

Der Block **„Set zusammenstellen“** verkauft auf Wunsch auch Abos: Kunden wählen ihre Produkte und dazu einen Plan für das ganze Set. Das geht, wenn alle Produkte und Varianten im Set denselben Plan haben, siehe [Set im Abo](07-cart-and-checkout.md#set-im-abo).

## Häufige Probleme

| Problem | Lösung |
|---|---|
| Reichweiten- oder Ersparnisrechner fehlt | „Portionen pro Packung“ für das Produkt bzw. die Variante befüllen. Der Ersparnisrechner braucht außerdem einen Abo-Plan mit Rabatt oder eine Verpackungsangabe; hat nur eine andere Variante einen Abo-Plan (z. B. der Nachfüllbeutel), erscheint er erst, wenn sie gewählt ist. |
| Der Rechner empfiehlt kein Abo-Intervall | Intervall im Plan-Namen bzw. der ersten Option als Zahl plus Tag/Woche/Monat benennen (Abschnitt 1). |
| „Dieses Intervall wählen“ fehlt | Der Block „Kaufoptionen“ muss auf derselben Seite (bzw. im selben „Hervorgehobenen Produkt“) stehen. |
| Kaufoptionen erscheinen nicht | Plan in der Abo-App dem Produkt zuordnen; Block „Kaufoptionen“ in der Produktvorlage prüfen. |
| Im Set fehlt die Abo-Wahl | „Set im Abo anbieten“ einschalten und allen Produkten und Varianten im Set denselben Plan zuordnen; der Hinweis im Editor nennt das Produkt, dem er fehlt (Abschnitt 10). |
| Statt der Zeilen steht ein Auswahlfeld | Ab fünf Plänen in einer Gruppe zeigt das Theme das Feld „Lieferintervall“ (Abschnitt 2). Mit höchstens vier Plänen je Gruppe bleiben es Zeilen. |
| Link „Abo-Bedingungen“ fehlt | Abo-Richtlinie unter **Einstellungen → Richtlinien** eintragen. |
| Kein Füllbalken | „Füllbalken mit Lieferterminen anzeigen“ aktivieren; Intervall im Plan-Namen bzw. der ersten Option als Zahl plus Tag/Woche/Monat benennen. |
| Preis pro Tag fehlt im Abo | Portionen-Metafelder befüllen, siehe [Produktdaten](09-product-data.md). |
| Plannamen englisch auf der deutschen Seite | Plan in der Abo-App ohne Änderung speichern (erzeugt die Übersetzungen) oder „Abo-Pläne mit eigenem Text benennen“ einschalten, siehe [Plannamen in der Sprache des Shops](#plannamen-in-der-sprache-des-shops). Checkout und Bestellbestätigung ändert nur der erste Weg. |
| Link „Abos verwalten“ fehlt | Kundenkonten aktivieren, Link im Menü „Customer account main menu“ eintragen (Abschnitt 7), als Kunde anmelden. |
