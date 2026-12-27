# Pflichtangaben

Refill stellt Herstellerangaben, Lebensmittel- und Kosmetik-Pflichtangaben, Grundpreise und Rechtstexte dort dar, wo sie hingehören: im Produktangebot selbst, vor dem Kaufabschluss. Das Theme hilft beim Ausfüllen und zeigt im Editor, was fehlt.

> **Keine Rechtsberatung.** Dieses Kapitel beschreibt, wie das Theme Angaben darstellt. Welche Angaben für Ihre Produkte gelten und wie sie lauten müssen, klären Sie mit Ihrer Rechtsberatung, Ihrem Verband oder der zuständigen Behörde. Lassen Sie Ihre Produktseiten vor dem Start prüfen.

## 1. Hersteller (GPSR)

Nach der EU-Produktsicherheitsverordnung (GPSR) gehören Name, Anschrift und Kontakt des Herstellers auf die Produktseite. Ein Link auf eine andere Seite genügt in der Regel nicht.

**Für alle Produkte einmal eintragen:**

1. Theme-Editor → **Theme-Einstellungen → „Pflichtangaben“**.
2. **„Name des Herstellers“** – bei Eigenmarken Ihr Unternehmen.
3. **„Anschrift des Herstellers“**.
4. **„E-Mail oder Website des Herstellers“**.
5. **„Verantwortliche Person in der EU“** – nötig, wenn der Hersteller außerhalb der EU sitzt: Name, Anschrift, Kontakt.

Diese Angaben erscheinen im Block **„Produktsicherheit“** und in den **„Pflichtangaben“** als Lebensmittel-, Futtermittelunternehmer bzw. verantwortliche Person.

**Abweichender Hersteller für einzelne Produkte:** Legen Sie das Produkt-Metafeld `custom.manufacturer` (Mehrzeiliger Text) an und tragen Sie dort Name, Anschrift und Kontakt ein. Es ersetzt die Theme-Einstellungen für dieses Produkt.

**Sicherheitshinweise:** Produkt-Metafeld `custom.safety_information` (Mehrzeiliger Text). Der Block **„Produktsicherheit“** zeigt sie unter „Sicherheitshinweise“.

## 2. Block „Pflichtangaben“

Der Block bündelt die vor dem Kauf üblichen Angaben in einem aufklappbaren Bereich der Produktseite. Geöffnet steht eine Liste unter einer kräftigen Linie: links die Bezeichnung in der Daten-Schrift, rechts die Angabe, dazwischen feine Linien (am Handy steht die Bezeichnung über der Angabe; der Block „Produktsicherheit“ sieht gleich aus). Setzen Sie beide Blöcke auf Papier oder Karton (Farbschema 1 oder 2), nie auf ein dunkles oder farbiges Feld. **„Produktart“** bestimmt Bezeichnungen und die Prüfliste:

| Produktart | Angaben und Bezeichnungen |
|---|---|
| „Nahrungsergänzung“ | Bezeichnung, Zutaten, Nettofüllmenge, Verzehrempfehlung, Hinweise, Lebensmittelunternehmer. Standard-Bezeichnung und Standard-Hinweise für alle Produkte ohne eigenes Metafeld. |
| „Lebensmittel (z. B. Kaffee, Tee, Gewürze)“ | wie oben, „Zubereitung“ statt „Verzehrempfehlung“, ohne Standardtexte. |
| „Kosmetik“ | „Inhaltsstoffe (INCI)“, „Anwendung“, „Verantwortliche Person“, „Haltbarkeit nach dem Öffnen“. |
| „Futtermittel“ | „Tierart“, „Futtermittelart“, „Zusammensetzung“, „Zusatzstoffe“, „Fütterungsempfehlung“, „Futtermittelunternehmer“. |
| „Allgemein (sonstige Produkte)“ | neutrale Bezeichnungen, „Anwendung“. |

### Metafelder

| Angabe | Einstellung im Block | Vorschlag | Typ |
|---|---|---|---|
| Bezeichnung | „Metafeld: Bezeichnung“ | `custom.legal_name` | Einzeiliger Text |
| Zutaten / INCI / Zusammensetzung | „Metafeld: Zutaten bzw. Inhaltsstoffe …“ | `custom.other_ingredients` | Mehrzeiliger Text oder Rich Text |
| Nettofüllmenge | „Metafeld: Nettofüllmenge“ | `custom.net_quantity` | Einzeiliger Text |
| Verzehr- / Anwendungsempfehlung | „Metafeld: Verzehr- bzw. Anwendungsempfehlung“ | `custom.usage` | Mehrzeiliger Text |
| Hinweise | „Metafeld: Hinweise“ | `custom.warnings` | Mehrzeiliger Text |
| Hersteller | „Metafeld: Hersteller (überschreibt Theme-Einstellungen)“ | `custom.manufacturer` | Mehrzeiliger Text |
| Haltbarkeit nach dem Öffnen (Kosmetik) | „Metafeld: Haltbarkeit nach dem Öffnen (z. B. 12 M)“ | `custom.pao` | Einzeiliger Text |
| Tierart (Futtermittel) | „Metafeld: Tierart“ | `custom.animal_species` | Einzeiliger Text |
| Futtermittelart | „Metafeld: Futtermittelart (z. B. Alleinfuttermittel)“ | `custom.feed_type` | Einzeiliger Text |
| Zusatzstoffe | „Metafeld: Zusatzstoffe“ | `custom.additives` | Mehrzeiliger Text |

Die Stile Mortar und Pumice lesen die Zutaten aus `custom.ingredients` bzw. `custom.inci`. Maßgeblich ist der Eintrag im Block.

### Allergene hervorheben

Markieren Sie Allergene in der Zutatenliste mit `*Sternchen*` (z. B. `*Soja*lecithin`) oder fett, wenn das Metafeld Rich Text ist. Das Theme zeigt sie fett und ergänzt „Allergene sind fett hervorgehoben.“ Bei der Produktart „Kosmetik“ bleiben Sternchen als Zeichen stehen, weil sie in INCI-Listen meist Bio-Anteile kennzeichnen.

### Nettofüllmenge automatisch

Ist `custom.net_quantity` leer, übernimmt das Theme die Füllmenge aus dem Grundpreis der Variante (siehe Abschnitt 3), z. B. „120 g“.

### Standardangaben für Nahrungsergänzung

Bei der Produktart „Nahrungsergänzung“:

- **„Standard-Bezeichnung“** – gilt für Produkte ohne `custom.legal_name`.
- **„Standard-Hinweise“** – gelten für Produkte ohne `custom.warnings`.
- **„Ausschluss-Tag für Standardangaben“** (Standard `kein-nem`) – Produkte mit diesem Tag, etwa ein Proteinriegel, erhalten keine Standard-Bezeichnung und keine Warnhinweise.
- Ein Metafeld-Wert `-` blendet eine einzelne Angabe für ein Produkt aus.

### Prüfliste im Editor

Im Theme-Editor zeigt der Block unter „Fehlt bei diesem Produkt (nur im Theme-Editor sichtbar):“ die üblichen Angaben, die beim angezeigten Produkt fehlen. Die Liste ist eine Ausfüllhilfe. Sie prüft nicht, ob Ihre Angaben inhaltlich vollständig oder richtig sind.

## 3. Grundpreis

Für Ware nach Gewicht oder Volumen ist in der EU in der Regel ein Grundpreis anzugeben (in Deutschland nach der Preisangabenverordnung).

1. Produkt öffnen → Variante wählen → **Grundpreis anzeigen** aktivieren.
2. **Gesamtmenge** (z. B. 120 g) und **Grundeinheit** (z. B. 100 g bzw. 1 kg) eintragen.

Refill zeigt den Grundpreis unter dem Preis: auf Produktkarten und Produktseite, in Mengenstaffel, Produktvergleich und Warenkorb, an Markierungen und Video-Reels, in der Hervorhebung im Untermenü, im Regal und in den strukturierten Daten. Ohne Grundpreis bleiben drei Stellen: der Block „Button“ mit „Preis hinter der Beschriftung“ sowie Schnellsuche und Regal, wenn sie statt des Packungspreises den Preis pro Tag oder Portion nennen. Im leeren Warenkorb, wo ein Plus die Packung direkt hineinlegt, stehen Packungspreis und Grundpreis im Regal dabei.

## 4. Rechtstexte

Hinterlegen Sie unter **Einstellungen → Richtlinien**:

- Widerrufs- bzw. Rückgaberichtlinie
- Datenschutzerklärung
- Allgemeine Geschäftsbedingungen
- Versandrichtlinie
- Kündigungsrichtlinie für Abos (bei Abo-Produkten)
- Impressum bzw. Kontaktinformationen

Die **„Untere Leiste“** der Fußzeile verlinkt die Richtlinien automatisch, wenn **„Links zu Rechtstexten anzeigen“** aktiv ist. Weitere Seiten (z. B. Impressum, Barrierefreiheit) nehmen Sie in ein Footer-Menü auf.

Der Hinweis „inkl. MwSt.“ bzw. „zzgl. MwSt.“ mit „zzgl. Versand“ unter dem Preis kommt aus der Einstellung **„Hinweis zu Steuern und Versand anzeigen“** (Standard an). Es gibt sie zweimal: im Block „Preis“ für die Produktseite und unter Theme-Einstellungen → „Produktdaten“ für Schnellansicht, Warenkorb und „Hervorgehobenes Produkt“. In Deutschland und vielen anderen Ländern ist der Hinweis Pflicht; lassen Sie dann beide an. Ist eine Versandrichtlinie hinterlegt, verlinkt der Versandhinweis auf sie.

## 5. Vor dem Start prüfen

Diese Punkte werden häufig übersehen. Gehen Sie sie vor dem Veröffentlichen für Startseite, eine Produktseite und den Warenkorb durch:

| Punkt | Wo beheben |
|---|---|
| Herstellerangaben (GPSR) fehlen | Theme-Einstellungen → „Pflichtangaben“ |
| Datenschutzerklärung, AGB, Widerrufs-/Rückgaberichtlinie, Versandrichtlinie fehlen | Einstellungen → Richtlinien |
| Produkt im Abo ohne Abo-Richtlinie | Einstellungen → Richtlinien |
| Kein Grundpreis | Produkt → Variante → Grundpreis |
| Keine Barrierefreiheitserklärung | Seite mit Vorlage `accessibility`, siehe [Barrierefreiheit](13-accessibility.md) |
| Verkauf an Verbraucher in der EU: kein Knopf oder Link „Vertrag widerrufen“ | Seite mit Vorlage `withdrawal` und hervorgehobener Link, siehe [Abschnitt 9](#9-widerruf-vertrag-widerrufen) |
| Abos an Verbraucher in Deutschland: kein Knopf oder Link „Verträge hier kündigen“ | Seite mit Vorlage `cancellation` und hervorgehobener Link, siehe [Abschnitt 10](#10-kündigung-verträge-hier-kündigen) |
| Niemand bestätigt Widerrufe und Kündigungen sofort per E-Mail | Zuständigkeit festlegen oder eine App nutzen, siehe [Abschnitt 9](#9-widerruf-vertrag-widerrufen) |
| Verkauf von Waren an Verbraucher in der EU: Mitteilung zur gesetzlichen Gewährleistung fehlt | Block „Gewährleistung (EU)“, siehe [Abschnitt 11](#11-gesetzliche-gewährleistung-die-eu-mitteilung) |
| Cookie-Banner ohne Weg zurück zur Auswahl | Theme-Editor → „Fußzeile“ → „Untere Leiste“, siehe [Abschnitt 12](#12-cookie-einstellungen) |
| Produktbild(er) ohne Alt-Text, Produkt ohne Bild | Produkt → Medien |
| Bild(er) im Seiteninhalt ohne Alt-Text | Block „Bild“ → „Alternativtext“ |
| Kontrast eines Farbschemas unter 4,5 : 1 | Theme-Einstellungen → „Farben“ |
| Keine Meta-Beschreibung | Suchmaschinen-Eintrag der Seite bearbeiten |

## 6. Altersabfrage

Für Produkte mit Altersgrenze gibt es den Abschnitt **„Altersabfrage“** in der Fußzeilen-Gruppe. Er ist in der Vorlage ausgeblendet. Das Mindestalter steht darin riesig auf der Leitfarbe (am Handy oben), daneben die Frage und zwei gleich große Buttons.

1. Theme-Editor → Abschnitt **„Altersabfrage“** mit dem Augen-Symbol einblenden.
2. **„Mindestalter“**, **„Überschrift“** (`[age]` wird durch das Mindestalter ersetzt), **„Text“**, **„Button: bestätigen“**, **„Button: ablehnen“** einstellen.
3. **„Ziel bei Ablehnung“**: Adresse, zu der „Ablehnen“ führt (leer: Der Dialog bleibt offen und zeigt einen kurzen Hinweis).
4. **„Antwort merken (Tage)“**: So lange erscheint die Abfrage in diesem Browser nach einer Bestätigung nicht mehr.

Die Abfrage öffnet beim ersten Besuch und lässt sich nicht mit Escape schließen. Sie ist eine Abfrage, keine technische Sperre: Ohne JavaScript erscheint sie nicht. Prüfen Sie, ob für Ihre Produkte eine echte Altersprüfung nötig ist.

## 7. Texte ohne Wirkversprechen

Formulieren Sie Produkttexte sachlich: Mengen, Inhaltsstoffe, Herkunft, Prüfungen. Gesundheitsbezogene Angaben bei Lebensmitteln und Nahrungsergänzung sind in der EU nur eingeschränkt zulässig (Health-Claims-Verordnung). Die Beispieltexte des Themes enthalten bewusst keine Wirkversprechen. Blöcke wie „Zeitleiste“, „Produktfinder“ und „Vergleichstabelle“ enthalten nur Platzhalter – ihr Inhalt liegt in Ihrer Verantwortung.

## 8. Was das Theme im Browser speichert

Das Theme setzt selbst keine Cookies; die Cookies Ihres Shops stammen von Shopify und Ihren Apps. Einige Funktionen legen aber einen Eintrag im Speicher des Browsers ab. Diese Einträge gehen nicht an Dritte. Die Liste hilft Ihnen bei der Datenschutzerklärung:

| Funktion | Eintrag | Inhalt | Dauer |
|---|---|---|---|
| „Zuletzt angesehen“ (Block und Quelle im Warenkorb) | `refill:recently-viewed` | bis zu 12 zuletzt angesehene Produkte mit Zeitpunkt | höchstens 30 Tage, nur mit Einwilligung |
| Popup | `refill-popup-…` | wann es geschlossen wurde bzw. dass eine Newsletter-Anmeldung erfolgt ist | bis der Browserspeicher geleert wird |
| Altersabfrage | `refill-age-…` | Zeitpunkt der Bestätigung | gilt so lange, wie unter „Antwort merken (Tage)“ eingestellt |
| Brotkrumen | `refill:last-collection` | die zuletzt besuchte Kollektion | bis der Tab geschlossen wird |
| Produktvergleich | `refill:compare` | bis zu vier Produkte | bis der Tab geschlossen wird |
| „In meiner Nähe“ | `refill:geo-origin` | die freigegebene Position, auf rund 100 Meter gerundet | bis der Tab geschlossen wird |
| Schnellbestellliste | `refill:quick-order:…` | die eingetragenen Mengen | bis der Tab geschlossen wird |
| Warenkorb | `refill:cart-last-added`, `refill:cart-drawer` | das zuletzt hinzugefügte Produkt, der letzte Stand des Warenkorb-Fensters | bis der Tab geschlossen wird |
| Produktseite | `refill:buy-missed` | die Adresse einer Produktseite, auf der „In den Warenkorb“ nicht geklappt hat | bis der Tab geschlossen wird |
| Kontaktformular | `refill:contact:…` | die eingegebenen Angaben und der Zeitpunkt des Absendens, damit nach einem Fehler nichts verloren geht und die Bestätigung beides zeigen kann; nach dem Absenden gelöscht | bis der Tab geschlossen wird |
| „Kacheln oder Liste am Handy“ (Kollektion) | `refill-view` | die gewählte Darstellung | mit Einwilligung, bis der Browserspeicher geleert wird; sonst bis der Tab geschlossen wird |
| Animation | `refill:hero-greeted` | dass die Begrüßung im Aufmacher schon lief | bis der Tab geschlossen wird |

**Einwilligung für „Zuletzt angesehen“:** Das Theme fragt vorher Shopify, ob sich der Shop Vorlieben merken darf. Verlangt Ihr Shop in einem Land eine Einwilligung (Shopify-Admin → **Einstellungen → Kundendatenschutz**), beginnt der Verlauf dort erst nach der Zustimmung im Cookie-Banner. Lehnt jemand ab, löscht das Theme einen vorhandenen Verlauf. Nutzen Sie statt des Banners von Shopify eine App, muss sie die Antwort an Shopify weitergeben (Customer Privacy API); sonst bleibt „Zuletzt angesehen“ in diesen Ländern leer.

Welche Einträge ohne Einwilligung zulässig sind, klären Sie mit Ihrer Rechtsberatung.

## 9. Widerruf: „Vertrag widerrufen“

**Was gilt:** Seit dem 19. Juni 2026 müssen Onlineshops Verbrauchern in der EU eine elektronische Widerrufsfunktion anbieten, wenn ein Widerrufsrecht besteht (Richtlinie (EU) 2023/2673, in Deutschland § 356a BGB). Die [IHK Frankfurt](https://www.frankfurt-main.ihk.de/recht/uebersicht-alle-rechtsthemen/vertragsrecht-und-e-commerce-recht/rechtliche-anforderungen-fuer-online-shops/uebersicht/widerrufsbutton-6933526) nennt dafür diese Punkte:

- Ein hervorgehobener Knopf oder Link wie „Vertrag widerrufen“: die ganze Widerrufsfrist über erreichbar, auch ohne Anmeldung, getrennt von AGB, Impressum und Datenschutzerklärung.
- Dahinter eine Seite, die nur drei Dinge abfragt: den Namen, Angaben zur Bestellung und die E-Mail-Adresse für die Bestätigung. Ein Grund darf nicht abgefragt werden.
- Ein zweiter Knopf „Widerruf bestätigen“.
- Danach eine Eingangsbestätigung, z. B. per E-Mail, mit dem Inhalt des Widerrufs, Datum und Uhrzeit. Sie bestätigt nur den Eingang, nicht, dass der Widerruf wirksam ist.

Fehlt die Funktion, kann sich die Widerrufsfrist auf zwölf Monate und 14 Tage verlängern.

**Was das Theme beiträgt:** die Seitenvorlage **`withdrawal`** mit einem anpassbaren Kontaktformular für genau diese Angaben und einen hervorgehobenen Link in der Fußzeile, der auf jeder Seite steht. Nach dem Absenden steht an der Stelle des Formulars eine Quittung mit Datum, Uhrzeit und einer vollständigen Kopie der Angaben, die sich drucken oder als PDF speichern lässt.

**Was das Theme nicht kann:**

- **Die Eingangsbestätigung per E-Mail verschicken.** Shopify schickt das Formular nur an Ihren Shop, der Absender bekommt nichts. Bestätigen Sie jeden Widerruf selbst und sofort, oder nutzen Sie dafür eine App.
- **Die Bestellung prüfen, stornieren oder erstatten.** Das erledigen Sie wie bisher im Shopify-Admin.

**Einrichten:**

1. Admin → **Onlineshop → Seiten → Seite hinzufügen**. Titel „Vertrag widerrufen“, kein Inhalt. Rechts unter **„Theme-Vorlage“** **`withdrawal`** wählen, speichern.
2. Theme-Editor → oben die neue Seite öffnen und die englischen Texte in die Sprache Ihres Shops übertragen: im Block **„Kontaktformular“** die **„Einleitung“**, die **„Beschriftung des Buttons“** („Widerruf bestätigen“), die **„Überschrift nach dem Absenden“** („Widerruf gesendet“) und den **„Text nach dem Absenden“**, darunter die Blöcke **„Formularfeld“**. Weitere Felder, etwa für Telefon oder Grund, gehören hier nicht hinein. Hat Ihr Shop mehrere Sprachen, übersetzen Sie die Texte dazu, z. B. mit Shopifys App Translate & Adapt.
3. Theme-Editor → **„Fußzeile“ → „Untere Leiste“ → „Hervorgehobene Links“**: **„Erster Link: Beschriftung“** „Vertrag widerrufen“, **„Erster Link: Ziel“** die neue Seite.
4. Das Formular einmal selbst abschicken und prüfen, ob die E-Mail bei Ihnen ankommt (auch im Spam-Ordner). Legen Sie fest, wer die Eingangsbestätigung schickt, auch am Wochenende.
5. Widerrufsbelehrung und Datenschutzerklärung ergänzen. Laut IHK nennt die Belehrung jetzt auch, wo die Widerrufsfunktion zu finden ist.

**Shopifys eigener Weg:** Mit „Self-serve returns and cancellations“ können Kunden Bestellungen in ihrem Kundenkonto stornieren und zurückgeben ([Anleitung von Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/returns/return-rules#eu-right-of-withdrawal)). Dafür müssen sie sich anmelden. Beide Wege lassen sich nebeneinander anbieten.

## 10. Kündigung: „Verträge hier kündigen“

**Was gilt (Deutschland):** Können Verbraucher auf Ihrer Website laufende, kostenpflichtige Verträge schließen, etwa ein Abo, verlangt § 312k BGB seit dem 1. Juli 2022 zwei Schaltflächen. Der [Händlerbund](https://www.haendlerbund.de/de/ratgeber/recht/kuendigungsbutton-nach-312k-bgb) nennt dafür diese Punkte:

- „Verträge hier kündigen“, von jeder Seite des Shops direkt erreichbar.
- Dahinter eine Bestätigungsseite, die Art der Kündigung (ordentlich oder außerordentlich, dann mit Grund), Person, Vertrag und Zeitpunkt abfragt, mit dem Knopf „jetzt kündigen“. Mehr darf dort nach einem Urteil des Bundesgerichtshofs vom 16. Juli 2026 nicht stehen: kein Angebot zum Pausieren, kein Rabatt, keine Umfrage, kein Hinweis auf den Kundenservice.
- Kunden können ihre Erklärung mit Datum und Uhrzeit speichern. Sie bestätigen sofort elektronisch den Inhalt, den Eingang mit Datum und Uhrzeit und das Ende des Vertrags.

Ein allgemeines Kontaktformular genügt dafür laut Händlerbund nicht. Die Vorlage folgt dem beschriebenen Aufbau. Ob sie für Ihre Verträge ausreicht, klären Sie mit Ihrer Rechtsberatung.

**Was das Theme beiträgt:** die Seitenvorlage **`cancellation`** mit diesen Angaben („Zum nächstmöglichen Zeitpunkt“ ist voreingestellt), den zweiten hervorgehobenen Link in der Fußzeile und dieselbe Bestätigung mit Datum, Uhrzeit und Kopie wie beim Widerruf. Das Popup des Themes erscheint auf beiden Seiten nie.

**Was das Theme nicht kann:**

- **Das Abo beenden.** Das tun Sie in Ihrer Abo-App, rechtzeitig vor der nächsten Abbuchung.
- **Die Kündigung per E-Mail bestätigen.** Auch diese E-Mail mit dem Ende des Vertrags schicken Sie selbst, oder eine App übernimmt es.

**Einrichten:** wie in Abschnitt 9, mit der Vorlage **`cancellation`**, dem Titel „Verträge hier kündigen“, dem Knopf „Jetzt kündigen“ und **„Zweiter Link: Beschriftung“** und **„Zweiter Link: Ziel“**. Setzen Sie keine weiteren Blöcke auf die Seite. Denken Sie daran, dass Rabatte in der Ankündigungsleiste auch über dieser Seite stehen.

## 11. Gesetzliche Gewährleistung: die EU-Mitteilung

**Was gilt:** Seit dem 27. September 2026 müssen Händler, die Waren an Verbraucher in der EU verkaufen, eine einheitliche Mitteilung zur gesetzlichen Gewährleistung gut sichtbar zeigen, auch im Onlineshop (Richtlinie (EU) 2024/825, Gestaltung nach der Durchführungsverordnung (EU) 2025/1960). Der [Leitfaden der EU-Kommission](https://commission.europa.eu/publications/practical-guidelines-and-high-resolution-vector-files-eu-notice-and-label-product-guarantees_en) verlangt online die vollständige, farbige und unveränderte Fassung, lesbar und mit einem Link zum Ziel des QR-Codes. Als Beispiel nennt er einen Satz auf der Produktseite, der die Mitteilung beim ersten Klick zeigt.

**Was das Theme beiträgt:** den Block **„Gewährleistung (EU)“** mit den amtlichen Dateien in allen 24 EU-Sprachen. In den Produktvorlagen steht er unter „Produktsicherheit“ als Link „Gesetzliche Gewährleistung“, der die Mitteilung in einem Fenster öffnet. Er zeigt die Sprache der Seite, bei Sprachen ohne amtliche Fassung die englische. Am Handy bleibt die Schrift lesbar groß, die Mitteilung lässt sich seitlich wischen. „Als Text lesen“ zeigt denselben Inhalt als Text, auch für Screenreader. Die Datei lädt erst beim Öffnen.

| Einstellung | Wirkung |
|---|---|
| „Mitteilung“ | „Als Link mit Fenster“ (Standard) oder „Direkt zeigen“, z. B. auf einer eigenen Seite |
| „Beschriftung“, „Darstellung“ | Text des Links; „Textlink“, „Button“ oder „Zeile“ (letzte Zeile unter den Aufklappern der Produktseite, so in den Vorlagen) |
| „Sprache der Mitteilung“ | „Sprache der Seite“ (Standard) oder eine feste Sprache |
| „Nur in EU-Ländern zeigen“ | Standard an. Es zählt das Land, in dem der Besucher einkauft. |

**Was das Theme nicht kann:** E-Mails ändern. Laut Leitfaden soll die Mitteilung auch in der Bestellbestätigung stehen: Admin → **Einstellungen → Benachrichtigungen**. Das Etikett „GARAN“ für die Haltbarkeitsgarantie eines Herstellers ist eine eigene Kennzeichnung und nicht enthalten.

**Einrichten:** Neue Shops haben den Block schon. Bestehende Shops behalten ihre Vorlagen, dort fügen Sie ihn selbst hinzu: Theme-Editor → Produktseite → **„Block hinzufügen“** → **„Gewährleistung (EU)“**. Soll die Mitteilung auf jeder Seite erreichbar sein, setzen Sie den Block in die Fußzeile.

## 12. Cookie-Einstellungen

**Was gilt:** Eine Einwilligung muss sich so einfach widerrufen lassen, wie sie erteilt wurde ([Art. 7 Abs. 3 DSGVO](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679)). Wer im Cookie-Banner zugestimmt hat, braucht also einen Weg zurück zur Auswahl.

**Was das Theme beiträgt:** einen Knopf „Cookie-Einstellungen“ als letzten Eintrag der Rechtstexte in der Fußzeile, der die Auswahl von Shopifys Cookie-Banner wieder öffnet. Er erscheint nur, wo Ihr Shop dieses Banner zeigt.

**Was das Theme nicht kann:** ein Banner bereitstellen oder das Banner einer App öffnen. Nutzen Sie eine App, nehmen Sie deren eigenen Link.

**Einrichten:**

1. Admin → **Einstellungen → Kundendatenschutz**: Cookie-Banner für die gewünschten Länder einschalten.
2. Theme-Editor → **„Fußzeile“ → „Untere Leiste“** → **„Cookie-Einstellungen“ anzeigen** einschalten. Im Theme-Editor ist der Knopf immer zu sehen, im Shop nur mit Banner.
