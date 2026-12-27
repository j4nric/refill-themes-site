# Produktdaten

Refill zeigt Kennzahlen, Datentafel, Inhaltsstoffe und Siegel aus **Produkt-Metafeldern**. Das Theme legt selbst keine Metafelder an – Sie bestimmen, welche Felder es liest. Die vorgeschlagenen Schlüssel (`custom.…`) sind in allen Einstellungen schon eingetragen; wenn Sie Ihre Metafelder genau so anlegen, müssen Sie im Theme nichts ändern.

Jeder datengetriebene Block arbeitet in drei Stufen:

1. **Metafeld** des Produkts, wenn befüllt.
2. **Eingabe im Block** (z. B. „Zeilen (wenn kein Metafeld befüllt ist)“), wenn das Metafeld leer ist. Achtung: Diese Eingabe gilt dann für alle Produkte mit dieser Vorlage.
3. **Ausblenden**, wenn beides leer ist.

## Übersicht

| Wert | Wo eingestellt | Vorgeschlagenes Metafeld | Typ |
|---|---|---|---|
| Unterzeile unter dem Titel | Theme-Einstellungen → „Produktdaten“ → „Metafeld: Unterzeile“ | `custom.subtitle` | Einzeiliger Text |
| Menge je Portion („4 Kapseln“) | „Metafeld: Menge je Portion“ | `custom.serving_size` | Einzeiliger Text |
| Portionen pro Packung | „Metafeld: Portionen pro Packung“ | `custom.servings_per_container` | Ganzzahl |
| Portionen pro Tag | „Metafeld: Portionen pro Tag“ | `custom.servings_per_day` | Ganzzahl oder Dezimalzahl |
| Eigene Badges | „Metafeld: eigene Badges“ | `custom.badge` | Einzeiliger Text oder Liste |
| Angabe auf der Karte (z. B. Brühangabe „90 °C · 3 min“) | „Etikett an der Karte“ = „Metafeld“ → „Metafelder des Etiketts“ | eigene Schlüssel, z. B. `custom.brew_temperature, custom.brew_time` | Einzeiliger Text oder Liste |
| Abo vorauswählen je Produkt | „Metafeld: Abo vorauswählen“ | `custom.subscription_default` | Wahr oder falsch |
| Datentafel | Block „Datentafel“ → „Metafeld: Zeilen (Liste von Metaobjekten)“ | `custom.data_table` | Liste von Metaobjekt-Einträgen |
| Profil-Skalen (Geschmack, Textur, Löslichkeit …) | „Metafeld: Profil-Skalen“ bzw. Block „Profil-Skalen“ → „Metafeld“ | `custom.profile` | JSON, Liste von einzeiligen Texten oder mehrzeiliger Text |
| Hauptinhaltsstoffe | Block „Inhaltsstoffe: Im Fokus“ → „Metafeld: Inhaltsstoffe (Liste von Metaobjekten)“ | `custom.key_ingredients` | Liste von Metaobjekt-Einträgen „Inhaltsstoff“ |
| Anwendung / Zubereitung | Block „Anwendung“ → „Metafeld: Schritte“ | `custom.usage` | Mehrzeiliger Text |
| Siegel | Block „Siegel & Zertifikate“ → „Metafeld: Siegel (Liste von Texten)“ | `custom.certifications` | Liste von einzeiligen Texten |
| Prüfbericht | Block „Siegel & Zertifikate“ → „Metafeld: Prüfbericht (Datei)“ | `custom.lab_report` | Datei |
| Voraussichtlicher Versand | Theme-Einstellungen → „Produktdaten“ → „Metafeld: voraussichtlicher Versand (Vorbestellung)“ | `custom.preorder_date` | Einzeiliger Text |
| Stufen der Mengenstaffel je Produkt | Block „Mengenstaffel“ → „Metafeld: Stufen je Produkt“ | eigener Schlüssel, z. B. `custom.mengenstaffel` | Mehrzeiliger Text, Liste von einzeiligen Texten oder einzeiliger Text; Format siehe [Mengenstaffel](07-cart-and-checkout.md#mengenstaffel) |
| Lieferzeit des Produkts (Werktage, `3` oder `3-5`) | Block „Lieferdatum“ → „Metafeld: Lieferzeit des Produkts“ | `custom.delivery_days` | Einzeiliger Text |
| Vorteile (USPs) | Block „Vorteilsliste (USPs)“ → „Metafeld: Vorteile“ | `custom.usps` | Liste von einzeiligen Texten oder mehrzeiliger Text |
| Eltern-Kollektion in den Brotkrumen | Block „Brotkrumen“ → „Metafeld: Eltern-Kollektion“ | `custom.breadcrumb_collection` | Kollektion |
| Verwandte Produkte (Sorten als eigene Produkte) | Theme-Einstellungen → „Produktdaten“ → „Metafeld: Verwandte Produkte“ | `custom.siblings` | Produkt (Liste) oder Kollektion, siehe [unten](#verwandte-produkte-einrichten) |
| Name der Sorte | „Metafeld: Name der Sorte“ | `custom.sibling_name` | Einzeiliger Text |
| Farbe der Sorte | „Metafeld: Farbe der Sorte“ | `custom.sibling_swatch` | Farbe oder Datei (Bild) |
| Bewertung | Block „Bewertungssterne“ (fester Schlüssel) | `reviews.rating`, `reviews.rating_count` | Bewertung, Ganzzahl – befüllt die Bewertungs-App |
| Ergänzungen für „Häufig zusammen gekauft“ | Block „Häufig zusammen gekauft“ → „Metafeld“ | eigener Schlüssel, z. B. `custom.bought_together` | Produkt (Liste) |
| Freie Angaben (Pflege, Material, Größentabelle …) | Blöcke „Metafeld-Inhalt“ und „Info-Popup“ → „Metafeld“ | eigener Schlüssel, z. B. `custom.care` | je nach Inhalt |

**Kollektions-Metafeld:** `custom.subcollections` (Kollektion, Liste) für die Leiste „Unterkollektionen“, siehe [Kollektionen und Produktkarten](05-collections.md#unterkollektionen). Wofür die Metafelder der Produktseite im Einzelnen dienen, beschreibt [Produktseite](06-product-page.md#metafelder-der-produktseite).

Die Metafelder für Pflichtangaben und Produktsicherheit stehen in [Pflichtangaben](11-compliance.md).

Die Stile Mortar und Pumice lesen in ihrer Produktvorlage teils andere Schlüssel (z. B. `custom.data_table`, `custom.preparation`, `custom.inci`), siehe [Stile (Presets)](02-presets.md). Maßgeblich ist immer, was im jeweiligen Block unter **„Datenquelle (nur bei eigenen Metafeldern ändern)“** steht.

## Metafeld anlegen – Grundablauf

1. Admin → **Einstellungen → Metafelder und Metaobjekte** (in älteren Admin-Versionen „Benutzerdefinierte Daten“) → **Produkte** → **Definition hinzufügen**.
2. Name eingeben, z. B. „Portionen pro Packung“.
3. **Namespace und Schlüssel** genau wie in der Theme-Einstellung, z. B. `custom.servings_per_container`.
4. Typ wählen (siehe Tabelle), speichern.
5. Produkt öffnen → ganz unten unter **Metafelder** den Wert eintragen.

Haben Sie bereits Metafelder mit anderen Schlüsseln, tragen Sie diese im Theme ein (Format `namespace.schlüssel`) statt neue anzulegen.

## Kennzahlen: Portion, Preis pro Tag, Reichweite

Der Block **„Kennzahlen“** auf der Produktseite und die Produktkarten zeigen:

| Anzeige | Berechnung |
|---|---|
| Portion, z. B. „Tagesdosis 2 Kapseln“ | Bezeichnung aus „Bezeichnung der Portion“ + `custom.serving_size` |
| Portionen | `custom.servings_per_container` |
| Preis pro Tag / Portion | Preis der gewählten Variante (bzw. Abo-Preis) ÷ Portionen pro Packung; bei „Preis pro“ = „Tag“ zusätzlich × Portionen pro Tag |
| Reichweite: „30 Tage“, darunter „Reicht bis 25. Jan.“ | Portionen pro Packung ÷ Portionen pro Tag; das Datum rechnet der Browser des Besuchers |

Im Block steht die Zahl groß, ihre Einheit klein dahinter und die Bezeichnung darunter: „**30** Tage · Reicht bis 25. Jan.“. Die Zahlen einer Leiste sind gleich groß; ist ein Wert lang („1 gestrichener Messlöffel“), werden alle kleiner.

So richten Sie es ein:

1. Metafelder `custom.serving_size` (Einzeiliger Text) und `custom.servings_per_container` (Ganzzahl) anlegen.
2. Optional `custom.servings_per_day` anlegen. Ohne Wert gilt 1.
3. Produkte befüllen, z. B. „2 Kapseln“ und „60“.
4. Im Block **„Kennzahlen“** die Schalter **„Preis pro Tag bzw. Portion anzeigen“** und **„Reichweite anzeigen („Reicht 30 Tage – bis …“)“** prüfen.
5. Auf Produktkarten: Theme-Einstellungen → „Produktdaten“ → **„Kennzahlen anzeigen (Portion, Portionen)“** (Standard aus) und **„Preis pro Tag bzw. Portion anzeigen“**, siehe [Kollektionen und Produktkarten](05-collections.md#produktkarten). Dort stehen auch **„Bildformat“** und **„Bildanpassung“** der Karten.

**Bezeichnung der Portion:** Theme-Einstellungen → „Produktdaten“ → **„Bezeichnung der Portion“** („Tagesdosis“, „Portion“, „Tasse“, „Anwendung“, „Fütterung“). Passt keiner der Begriffe, wählen Sie **„Eigener Text“** und tragen unter **„Eigene Bezeichnung“** z. B. „Riegel“ ein. Den Text übersetzen Sie für weitere Sprachen mit der App „Translate & Adapt“.

**Varianten mit unterschiedlicher Packungsgröße** (500 g / 1 kg): Legen Sie `custom.servings_per_container` zusätzlich als **Varianten-Metafeld** mit demselben Schlüssel an (Einstellungen → Metafelder und Metaobjekte → **Varianten**) und tragen Sie die Portionen **bei jeder Variante** ein. Alle Stellen – Produktkarte, Regal, Mega-Menü, Kennzahlen, Etikett-Tafel, Füllbalken, Kaufoptionen, Rechner, Warenkorb und Produktvergleich – folgen derselben Regel:

1. Hat die Variante eigene Portionen, gelten diese.
2. Sonst gelten die Portionen des Produkts, aber nur, wenn alle Varianten denselben Preis haben (z. B. Geschmäcker einer Größe) oder wenn es die **erste** Variante ist – die Portionen am Produkt gehören zur ersten Variante.
3. Sonst zeigt das Theme für diese Variante **keine** Reichweite und keinen Preis pro Tag, statt mit den Portionen einer anderen Packung falsch zu rechnen (z. B. 500 g mit den 100 Portionen von 300 g).

Den Preis pro Tag bzw. Portion rechnet überall dieselbe Formel: Preis ÷ Portionen pro Packung, bei „Preis pro“ = „Tag“ mal Portionen pro Tag, auf ganze Cent gerundet. Produktkarte und Produktvergleich nehmen die günstigste Variante, Regal und leerer Warenkorb die gewählte bzw. erste verfügbare, die Produktseite die gewählte Variante. Wechselt die Kundin die Größe, aktualisiert die Produktseite auch die „Portionen pro Packung“ jeder Datentafel ohne Neuladen.

**Zusätzliche Kennzahlen:** Im Block „Kennzahlen“ ergänzen Sie unter **„Zusätzliche Kennzahl 1“** und **„Zusätzliche Kennzahl 2“** je **„Bezeichnung“** und **„Wert (z. B. 250 ml oder 3/5 für eine Skala)“**. Verbinden Sie den Wert über das Symbol für dynamische Quellen mit einem Metafeld, damit jedes Produkt seinen eigenen Wert zeigt. Ein Wert wie „3/5“ (3 bis 10 Stufen) erscheint als Balken.

### Reichweite in Portionen statt Tagen

Für Produkte, die man nicht nach Tagen verbraucht – Tee, Kaffee, Gewürze –, zählt die Reichweite besser in Portionen: **Theme-Einstellungen → „Produktdaten“ → „Reichweite zählen in“** → **„Portionen“** (Standard „Tage“). Dann zeigen alle Stellen, die bisher „Reicht 30 Tage“ zeigten, die Portionen je Packung mit der **„Bezeichnung der Portion“** in der Mehrzahl:

**„Reichweite im Mengenfeld“** (Standard aus) schreibt im Mengenfeld der Produktseite unter die Zahl, wie lange die gewählte Menge reicht, z. B. „50 Tage“ oder „50 Tassen“.

| Stelle | Tage (Standard) | Portionen |
|---|---|---|
| Reichweiten-Strich der Produktkarte und Hervorhebung im Mega-Menü | „Reicht · 30 Tage“, Strich voll ab 100 Tagen | „Ergibt · 50 Tassen“, Strich voll ab 100 Portionen |
| Etikett-Tafel | „Eine Packung reicht · 30 Tage“ | „Eine Packung ergibt · 50 Tassen“ |
| Füllbalken (Quelle „Produkt“) | Der Balken ist die Packung: dunkel „21 Tage bis zur nächsten Packung“, hell die Reserve „+8 Tage“; reicht die Packung kürzer „15 Tage Vorrat“ mit Lücke bis „Tag 21: nächste Lieferung“ | dieselbe Skala in Portionen (bis zur Lieferung Intervall × Portionen pro Tag): „42 Tassen bis zur nächsten Packung“, Reserve „8 Tassen übrig“, mit Lücke „12 Tassen je Packung“; ohne Portionen pro Tag voll, „50 Tassen je Packung“ |
| Kennzahlen | „30 Tage · Reicht bis 25. Jan.“ | „50 Tassen · Ergibt“ (ohne Datum) |
| Kaufoptionen (Füllbalken beim Abo) | Höchstwert Intervall, Füllung Reichweite | Höchstwert Portionen je Intervall (Intervall × Portionen pro Tag), Füllung Portionen der Packung, „50 Tassen je Packung“ |
| Warenkorb (Abo-Position) | „Reicht 60 Tage“ | „Ergibt 100 Tassen“ (Portionen × Menge) |
| „Erneut bestellen“ mit Restreichweite | „Reicht noch etwa 8 Tage“ | „Noch etwa 16 Tassen übrig“, nur mit Portionen pro Tag |

**Portionen pro Tag:** Kaufoptionen und Warenkorb brauchen für ihren Balken das Metafeld `custom.servings_per_day` (ohne Wert entfällt der Balken; die Texte bleiben). Wie viele Tassen jemand am Tag trinkt, ist eine Annahme – tragen Sie einen üblichen Wert ein (bei Tee z. B. 2). Derselbe Wert wählt auch das passende Abo-Intervall vor. „Preis pro“ bleibt davon unabhängig (z. B. „Preis pro Tasse“). Reichweitenrechner und Produktvergleich rechnen weiter in Tagen.

## Datentafel einrichten

Die Datentafel liest eine **Liste von Metaobjekt-Einträgen**. Jeder Eintrag ist eine Zeile.

### Schritt 1: Metaobjekt-Definition „Datentafel-Zeile“

1. Admin → **Einstellungen → Metafelder und Metaobjekte → Metaobjekte → Definition hinzufügen**.
2. Name z. B. „Datentafel-Zeile“.
3. Felder anlegen – die **Schlüssel** müssen genau so heißen:

| Schlüssel | Typ | Inhalt |
|---|---|---|
| `label` | Einzeiliger Text | Name der Zeile, z. B. „Magnesium“ oder „Energie“ |
| `amount` | Einzeiliger Text | zweite Spalte, z. B. „300 mg“ |
| `nrv` | Einzeiliger Text oder Zahl | dritte Spalte; bei Nahrungsergänzung die Zahl ohne %-Zeichen (das Theme ergänzt „%“) |
| `indent` | Wahr oder falsch | optional: „davon“-Zeile, wird eingerückt |
| `ingredient` | Metaobjekt-Verweis auf „Inhaltsstoff“ | optional: verknüpft die Zeile mit dem Lexikon; ohne `label` erscheint dann der Name des Inhaltsstoffs |

4. Unter **Zugriff** den Zugriff für **Storefronts** aktivieren, speichern.

### Schritt 2: Produkt-Metafeld

1. **Einstellungen → Metafelder und Metaobjekte → Produkte → Definition hinzufügen**.
2. Namespace und Schlüssel `custom.data_table`, Typ **Metaobjekt**, Verweis auf „Datentafel-Zeile“, **Liste von Einträgen**.

### Schritt 3: Zeilen anlegen und zuordnen

1. Admin → **Inhalt → Metaobjekte → Datentafel-Zeile** → Einträge anlegen.
2. Produkt öffnen → Metafeld „Datentafel“ → Einträge in der gewünschten Reihenfolge auswählen.

### Schritt 4: Block einstellen

Block **„Datentafel“** → **„Tafeltyp“**:

| Tafeltyp | Spalten |
|---|---|
| „Nahrungsergänzung (Menge · % NRV)“ | Inhaltsstoff · pro Tagesdosis · % NRV |
| „Lebensmittel (pro 100 g · pro Portion)“ | Nährwert · pro 100 g · pro Portion |
| „Futtermittel (analytische Bestandteile)“ | analytische Bestandteile |
| „Fütterungstabelle (Gewicht · Menge)“ | Körpergewicht · Menge pro Tag |
| „Zusammensetzung (Bestandteil · Anteil oder Funktion)“ | Bestandteil · Anteil · Funktion; leere Spaltenköpfe zeigen diese Standards, eigene ersetzen sie |
| „Eigene Spalten“ | „Spaltenkopf 1“ bis „Spaltenkopf 3“ selbst eintragen |

Außer bei Nahrungsergänzung ist die dritte Spalte optional: Haben die Zeilen keine Werte dafür, entfällt sie. Eine eigene **„Fußnote“** ersetzt bei jedem Tafeltyp die voreingestellte.

**Zusammensetzung und INCI-Liste:** Der Tafeltyp „Zusammensetzung“ passt für Mischungen (Chai: Zimt 30 %, Ingwer 20 % …) und für Kosmetik (INCI-Name · Funktion). Unter **„Quelle“** wählen Sie **„Datentafel-Metafeld (Zeilen)“** (Metaobjekte wie oben) oder **„Text-Metafeld (Liste, z. B. INCI)“**. Das Text-Metafeld (Standard `custom.inci`, ein- oder mehrzeiliger Text) enthält die Einträge durch Komma oder Zeilenumbruch getrennt, z. B. `Aqua, Glycerin, Butyrospermum Parkii Butter*, Parfum`; die Tafel zeigt sie als fortlaufende Liste in dieser Reihenfolge. Im Block-Picker: „Datentafel: Zusammensetzung“ und „Datentafel: Zusammensetzung (INCI)“.

**Ohne Metaobjekte:** Tragen Sie die Zeilen in **„Zeilen (wenn kein Metafeld befüllt ist)“** ein, eine Zeile je Eintrag: `Name | Wert | dritte Spalte`. Ein `-` am Anfang rückt die Zeile ein. Diese Eingabe gilt für alle Produkte ohne befülltes Metafeld – sinnvoll vor allem in einer eigenen Produktvorlage für ein einzelnes Produkt.

Hat das Metafeld einen anderen Typ als erwartet, zeigt der Editor einen Hinweis und das Theme nutzt die Eingabe aus dem Block.

**Aussehen:** Die Datentafel sieht aus wie die Etikett-Tafel: Titel groß in der Überschriften-Schrift über einem dicken Balken, darunter die Portion in der Daten-Schrift, Zeilen auf feinen Linien, Werte rechts groß in der Überschriften-Schrift, „davon“-Zeilen eingerückt, unten eine kräftige Linie und die Fußnote. **„Fläche“**: „Etikett (Leitfarbe)“ (Standard) oder „Papier mit Rahmen“ (weiß mit kräftigem Rahmen). Stehen auf einer Seite mehrere Tafeln, wählen Sie für alle außer einer „Papier mit Rahmen“ – die Leitfarbe markiert je Bildschirm nur eine Sache. Auf dem Farbschema „Etikett“ (Schema 5) wird die Tafel automatisch hell. Die Theme-Einstellung **„Stil“ → „Etikett“** gilt auch hier: „Banderole“ mit zweitem Rahmen und Doppellinien, „Klarglas“ hell mit der Leitfarbe nur auf der Titelzeile.

## Inhaltsstoffe

Der Block **„Inhaltsstoffe: Im Fokus“** zeigt Hauptinhaltsstoffe mit Bild, Form, Herkunft und Beschreibung.

1. Metaobjekt-Definition **„Inhaltsstoff“** mit dem Typ-Handle `ingredient` anlegen (Einstellungen → Metafelder und Metaobjekte → Metaobjekte → Definition hinzufügen):

| Schlüssel | Typ |
|---|---|
| `name` | Einzeiliger Text |
| `form` | Einzeiliger Text, z. B. „Bisglycinat“ |
| `source` | Einzeiliger Text, z. B. „Deutschland“ |
| `description` | Mehrzeiliger Text |
| `image` | Datei (Bild) |
| `vegan` | Wahr oder falsch (optional, erscheint im Steckbrief) |

2. Zugriff für **Storefronts** aktivieren.
3. Produkt-Metafeld `custom.key_ingredients` anlegen: Typ **Metaobjekt** → „Inhaltsstoff“, **Liste von Einträgen**.
4. Unter **Inhalt → Metaobjekte → Inhaltsstoff** Einträge anlegen und beim Produkt auswählen.

Dieselben Einträge speisen das [Inhaltsstoff-Lexikon](12-ingredient-glossary.md). Der Typ-Handle `ingredient` ist dafür Pflicht.

**Steckbrief:** Der Block **„Inhaltsstoff: Steckbrief“** zeigt bis zu drei Angaben. Unter **„Angaben“** tragen Sie je Angabe eine **Beschriftung** und den **Feldschlüssel** des Metaobjekts ein. Standard sind Form (`form`), Herkunft (`source`) und Vegan (`vegan`); für Naturkosmetik etwa „Funktion“ (`function`), für Tee „Anbaugebiet“ (`region`) und „Höhe“ (`altitude`). Ein leerer Schlüssel blendet die Angabe aus.

**Produkte zum Inhaltsstoff über die INCI-Liste:** Im Block **„Inhaltsstoff: Produkte“** unter „Metafeld: Zutatenliste (Text)“ `custom.inci` eintragen. Ein Produkt passt, wenn seine Liste den Wert aus dem Feld `inci_name` des Inhaltsstoffs enthält (z. B. „Butyrospermum Parkii Butter“), ohne dieses Feld den Namen.

**Ohne Metaobjekte:** Ist das Metafeld leer, zeigt der Block seine Unterblöcke **„Inhaltsstoff“** mit „Bild“, „Name“, „Form und Herkunft“ und „Beschreibung“.

## Badges auf Produktkarten

Neben „Ausverkauft“ und „Angebot“ zeigen Karten am Foto bis zu zwei eigene Badges:

- **Produkt-Tag** in der Form `badge:Neu` – das Tag `badge:Neu` erzeugt das Badge „Neu“.
- **Metafeld** aus **„Metafeld: eigene Badges“** (Standard `custom.badge`), Einzeiliger Text oder Liste von Texten.

Badges wirken, solange sie selten sind: Vergeben Sie sie für Neues, Saisonware oder Auszeichnungen, nicht für jedes zweite Produkt.

**Etikett an der Karte:** Unter **„Etikett an der Karte“** wählen Sie zwischen dem **„Abo-Rabatt“** (Standard, an Produkten mit Abo-Plänen) und einem **„Metafeld“**. Bei „Metafeld“ tragen Sie unter **„Metafelder des Etiketts“** bis zu drei Produkt-Metafelder durch Komma getrennt ein, z. B. `custom.brew_temperature, custom.brew_time` – die Karte zeigt dann „90 °C · 3 min“. Produkte ohne Wert (z. B. Gewürze ohne Brühangabe) tragen kein Etikett. Der Abo-Rabatt steht dann nur noch in den Kaufoptionen, auf Wunsch mit **„Abo-Rabatt zusätzlich über dem Preis“** auch auf der Karte.

**„Ort des Etiketts“:** „Unten beim Text“ (Standard) stellt den Abo-Rabatt als Zeile über den Preis und die Angabe aus Metafeldern links neben den Preis pro Tasse. „Am Foto“ setzt beides als erstes Badge ans Foto; „Ausverkauft“ geht dort vor.

**„Stil eigener Badges“**: „Neutral“, „Akzentfarbe“ oder „Leitfarbe“. Damit je Karte nur eine Sache die Leitfarbe trägt, bleiben eigene Badges neutral, wenn schon der Abo-Rabatt in der Leitfarbe steht. Einzelne Badges färben Sie unter **„Badge-Farben“** eigens ein. Form, Reihenfolge und alle Einstellungen: [Kollektionen und Produktkarten](05-collections.md#badges).

## Profil-Skalen

Der Block **„Profil-Skalen“** (Kategorie „Produkt: Angaben“) zeigt Eigenschaften als Skala – etwa das Geschmacksprofil eines Tees (herb, blumig, rauchig), die Textur einer Creme (leicht ↔ reichhaltig) oder die Löslichkeit eines Pulvers. Jede Eigenschaft ist eine Zeile: links die Bezeichnung, rechts Kästchen, Punkte oder ein Balken zwischen den Beschriftungen der beiden Enden, auf Wunsch dahinter der Wert („3/5“). In sehr schmalen Spalten stehen die Teile untereinander, in breiten Abschnitten zwei Eigenschaften nebeneinander. Screenreader hören „Säure: 2 von 5, Skala von mild bis kräftig“.

**Daten je Produkt:** Legen Sie ein Produkt-Metafeld `custom.profile` an (Schlüssel änderbar unter Theme-Einstellungen → „Produktdaten“ → „Metafeld: Profil-Skalen“ oder im Block). Zwei Formate:

| Typ | Inhalt |
|---|---|
| **JSON** | Liste mit `label`, `value` und optional `left`, `right`, `max`:<br>`[{"label": "Säure", "value": 2, "left": "mild", "right": "kräftig"}, {"label": "Körper", "value": "3/5"}]`<br>Kurzform ohne Enden: `{"Säure": 2, "Süße": 3.5}` |
| **Liste von einzeiligen Texten** oder **Mehrzeiliger Text** | eine Eigenschaft pro Eintrag bzw. Zeile: `Bezeichnung \| Wert \| links \| rechts`, z. B. `Textur \| 4 \| leicht \| reichhaltig`; ohne Enden auch `Duft: 2` |

Werte sind Zahlen mit Komma oder Punkt (halbe Stufen füllen ein Kästchen zur Hälfte) oder Brüche wie `3/5`. Ohne Bruch gilt **„Stufen bei Metafeld-Werten“** (Standard 5, möglich 3–10). Einträge ohne Bezeichnung oder ohne Zahl werden übersprungen.

**Ohne Metafeld:** Im Block unter **„Eigenschaft“** Einträge hinzufügen – **„Bezeichnung“**, **„Wert“** (0–10, halbe Stufen), **„Stufen“**, **„Beschriftung links (niedrig)“** und **„Beschriftung rechts (hoch)“**. Diese Einträge gelten für alle Produkte der Vorlage ohne Metafeld-Werte. Ist das Metafeld befüllt, hat es Vorrang; der Editor weist darauf hin.

**Einstellungen:** „Überschrift“, **„Darstellung“** (Kästchen, Punkte – rund oder eckig nach „Ecken“ –, Balken), **„Skalenbreite“** („Automatisch“ und „Schmal“: Die Skala bleibt kurz, alle Skalen stehen genau untereinander; „Volle Breite“: Sie nimmt den freien Platz der Zeile), **„Wert als Zahl zeigen (3/5)“**, „Hinweis“ (z. B. „Einschätzung unseres Verkostungsteams“) und **„Produkt“** – leer ist es das Produkt der Seite; mit gewähltem Produkt funktioniert der Block auf jeder Seite, etwa neben „Hervorgehobenes Produkt“. Der erste und der letzte Punkt stehen immer an den Enden der Skala.

**Auf Produktkarten:** Theme-Einstellungen → „Produktdaten“ → „Produktkarten“ → **„Profil-Skalen in Produktkarten zeigen“**: bis zu drei Eigenschaften aus demselben Metafeld als einzeilige Skala unter den Kennzahlen (Kollektionen, Suche, Produktlisten).

**Aussehen:** Jede Eigenschaft steht auf einer feinen Linie in Tinte; Kästchen sind eckig, erreichte Stufen gefüllt in Tinte, leere mit feinem Rand. Die Leitfarbe kommt hier nicht vor.

Skalen beschreiben Eigenschaften, keine Wirkung. Schreiben Sie keine Gesundheits- oder Wirkversprechen in Bezeichnungen oder Hinweise.

## Siegel und Prüfbericht

1. Metafeld `custom.certifications` als **Liste von einzeiligen Texten** anlegen und je Produkt befüllen, z. B. „Vegan“, „Laborgeprüft“. Nennen Sie nur Siegel, die Sie belegen können.
2. Optional `custom.lab_report` als **Datei** – der Block verlinkt den Nachweis mit „Nachweis ansehen“; unter **„Linktext zum Nachweis“** z. B. „Prüfbericht ansehen“ oder „Zertifikat ansehen“.
3. Ohne Metafeld: Siegel im Block unter **„Siegel (wenn kein Metafeld befüllt ist)“**, ein Siegel pro Zeile.

## Anwendung und Zubereitung

Block **„Anwendung“**: Schritte aus `custom.usage` (Mehrzeiliger Text, eine Zeile = ein Schritt) oder aus **„Schritte (wenn kein Metafeld befüllt ist)“**. Unter **„Kennwerte“** stehen **„Temperatur“**, **„Zeit“** und **„Menge“**, z. B. „85 °C · 3 min · 2 g / 250 ml“. Leere Felder entfallen; per dynamischer Quelle lassen sie sich an Metafelder binden. Mit Kennwerten stehen Werte und Schritte auf einer Karte: die Werte groß und alle gleich groß nebeneinander, rechts davon die Schritte als Liste (am Handy darunter; ab fünf Schritten immer darunter, in zwei Spalten). Die Form der Karte folgt Ihrem Stil: Anhänger bei „Preisschild: Anhänger“, sonst eine Tafel mit Rahmen oder eine Karte mit der Eckenrundung des Themes. Ohne Kennwerte stehen die Schritte in Spalten mit großer Nummer.

## Weitere Inhalte aus Metafeldern

- **„Metafeld-Inhalt“**: Überschrift eingeben, Metafeld verknüpfen (**„Metafeld“**), Darstellung wählen; mit **„Aufklappbar“** als aufklappbarer Bereich. Ohne Metafeld-Wert zeigt er den Text im Block. Einzelheiten in [Produktseite](06-product-page.md#metafeld-inhalt). (Der ältere Block „Aufklapper aus Metafeld“ funktioniert in bestehenden Vorlagen weiter, steht aber nicht mehr im Picker.)
- **„Info-Popup“**: Inhalt aus einem Produkt-Metafeld (Rich Text, Text, Seiten-Verweis, Bild, Metaobjekt) in einem Fenster, z. B. eine Größen- oder Dosiertabelle je Produkt, siehe [Produktseite](06-product-page.md#info-popup-größen-und-dosiertabelle).
- **„Registerkarten (Tabs)“**: Den **„Inhalt“** eines Tabs über das Symbol für dynamische Quellen an ein Metafeld (Rich Text oder mehrzeiliger Text) binden. Leere Tabs entfallen.

## Verwandte Produkte einrichten

Für Sorten, die eigene Produkte sind, etwa „Shampoo Kamille“ und „Shampoo Brennnessel“. Ein Metafeld verbindet sie; danach zeigen sie sich gegenseitig auf der [Produktseite](06-product-page.md#verwandte-produkte-sorten-als-eigene-produkte) und auf Wunsch auf [Produktkarten](05-collections.md#verwandte-produkte-auf-karten). Zwei weitere Metafelder für Name und Farbe sind freiwillig.

### Schritt 1: Produkte verbinden

Admin → **Einstellungen → Metafelder und Metaobjekte → Produkte → Definition hinzufügen**, Name „Verwandte Produkte“, Namespace und Schlüssel `custom.siblings`. Beim Typ haben Sie die Wahl:

| Typ | So pflegen Sie es | Gut für |
|---|---|---|
| **Produkt**, „Liste von Produkten“ | Bei jeder Sorte alle Sorten eintragen, am besten auch sie selbst und überall in derselben Reihenfolge. | wenige Sorten |
| **Kollektion**, „Eine Kollektion“ | Eine Kollektion mit allen Sorten anlegen und bei jeder Sorte diese Kollektion wählen. Reihenfolge wie in der Kollektion. | viele Sorten, häufige Neuheiten |

- **Es gilt nur, was am Produkt selbst steht.** Nennt nur „Rosmarin“ die Sorte „Lavendel“, zeigt die Seite von „Lavendel“ nichts. Tragen Sie das Metafeld bei jeder Sorte ein.
- Das Produkt der Seite ist immer dabei. Fehlt es in der Liste, steht es vorn; dann wechselt die Reihenfolge von Seite zu Seite.
- Doppelte und nicht veröffentlichte Produkte fallen weg.
- Die Kollektion muss im Vertriebskanal „Onlineshop“ veröffentlicht sein. Sie braucht keinen Platz im Menü.
- Die Produktseite zeigt bis zu 50 Sorten, Karten vier.

### Schritt 2: Name der Sorte (freiwillig)

Ohne Eintrag nimmt das Theme den Produkttitel und lässt weg, womit alle Titel beginnen oder enden: Aus „Shampoo Kamille“ und „Shampoo Brennnessel“ werden „Kamille“ und „Brennnessel“, aus „Nettle Shampoo“ und „Chamomile Shampoo“ werden „Nettle“ und „Chamomile“. Passt das nicht, legen Sie `custom.sibling_name` an (Typ **Einzeiliger Text**) und tragen den Namen ein, z. B. „Rosmarin“. Weitere Sprachen übersetzen Sie mit „Translate & Adapt“.

### Schritt 3: Farbe der Sorte (freiwillig)

Legen Sie `custom.sibling_swatch` an, Typ **Farbe** oder **Datei** (Bild, z. B. ein Ausschnitt der Zutat), und tragen Sie den Wert bei jeder Sorte ein. Ohne Farbe zeigen Karten das Produktbild. Farbfelder erscheinen nur mit **„Farbfelder anzeigen“** (Theme-Einstellungen → „Produktdaten“ → „Produktkarten“).

### Schritt 4: Prüfen

Öffnen Sie eine der Produktseiten im Theme-Editor. Fehlt etwas, steht an der Stelle des Blocks ein Hinweis mit dem Namen des Metafelds. Haben Sie andere Schlüssel gewählt, tragen Sie sie unter **Theme-Einstellungen → „Produktdaten“** bei **„Metafeld: Verwandte Produkte“**, **„Metafeld: Name der Sorte“** und **„Metafeld: Farbe der Sorte“** ein.

## Standorte

Läden, Nachfüllstationen und Verkaufsstellen pflegen Sie als Metaobjekte, nicht im Theme-Editor. Der Block **„Standorte“** zeigt sie nach Ort, mit Suche, Merkmalen, „In meiner Nähe“ und optionaler Karte.

### Schritt 1: Metaobjekt-Definition „Standort“

1. Admin → **Einstellungen → Metafelder und Metaobjekte → Metaobjekte → Definition hinzufügen**.
2. Name „Standort“, Typ genau `store_location`.
3. Felder anlegen – die **Schlüssel** müssen genau so heißen:

| Schlüssel | Typ | Inhalt |
|---|---|---|
| `name` | Einzeiliger Text | Name des Standorts (Pflicht) |
| `street` | Einzeiliger Text | Straße und Hausnummer |
| `zip` | Einzeiliger Text | Postleitzahl |
| `city` | Einzeiliger Text | Ort; danach ist die Liste sortiert |
| `country` | Einzeiliger Text | Land |
| `latitude` | Dezimalzahl | Breitengrad, z. B. `52.520008` |
| `longitude` | Dezimalzahl | Längengrad, z. B. `13.404954` |
| `phone` | Einzeiliger Text | Telefon |
| `email` | Einzeiliger Text | E-Mail |
| `website` | URL | Website |
| `opening_hours` | Mehrzeiliger Text | Öffnungszeiten, eine Zeile je Tag oder Zeitraum |
| `features` | Liste von einzeiligen Texten | Merkmale wie „Nachfüllstation“ oder „Abholung“; gleiche Schreibweise ergibt einen Filter |
| `image` | Datei (Bild) | optional |
| `description` | Mehrzeiliger Text | optional, kurze Beschreibung |
| `shopify_location` | Einzeiliger Text | optional: Name des Shopify-Standorts für die Abholung, siehe unten |

4. Unter **Zugriff** den Zugriff für **Storefronts** aktivieren, speichern.

### Schritt 2: Standorte eintragen

Admin → **Inhalt → Metaobjekte → Standort** → Einträge anlegen, bis zu 250. Koordinaten finden Sie in den meisten Karten-Apps per Rechtsklick auf den Ort. Ohne Koordinaten erscheint der Standort trotzdem; er fehlt dann auf der Karte und steht bei „In meiner Nähe“ am Ende.

### Schritt 3: Auf eine Seite setzen

Theme-Editor → Abschnitt hinzufügen → **„Standorte“**. Der Block enthält die Teile „Suche“, „Merkmale“, „Karte“ und „Liste“; Sie können sie umsortieren oder ausblenden. Ohne Standorte erscheint der Block im Shop nicht.

- **Aufbau:** Der Ort steht groß vorn, daneben Name, Anschrift, Öffnungszeiten, Telefon und Merkmale. Mehrere Läden in einem Ort nennen ihn nur einmal. Ein Zusatz in Klammern, z. B. „Halle (Saale)“, steht nur in der Anschrift. Beschreibung, E-Mail und Website klappt **„Mehr“** auf.
- **Zeilen oder Karten:** Im Teil „Liste“ legt **„Spalten“** fest, ob jeder Standort eine Zeile ist (eine Spalte) oder eine Karte (zwei oder drei Spalten). Am Handy steht unter jedem Standort **„Route“** und, mit Telefonnummer, **„Anrufen“**.
- **Route:** Der Knopf öffnet Google Maps, auf Apple-Geräten Apple Karten – mit den Koordinaten als Ziel, sonst mit der Anschrift. Vor dem Klick wird nichts übertragen.
- **Datenschutz:** „In meiner Nähe“ fragt die Position erst nach einem Klick ab, gerechnet wird nur im Browser. Die Karte (OpenStreetMap) lädt erst nach einem Klick auf „Karte laden“, davor steht ein Hinweis zur Datenübertragung. Tragen Sie im Teil „Karte“ den **„Link zur Datenschutzerklärung“** ein und nennen Sie OpenStreetMap dort.
- **Abholung auf der Produktseite:** Im Block „Abholung im Geschäft“ **„Standorte des Store-Locators verlinken“** einschalten und unter **„Seite ‚Standorte‘“** Ihre Seite wählen. Zugeordnet wird über das Feld `shopify_location` oder, wenn es leer ist, über denselben Namen wie beim Shopify-Standort.

## Termine

Verkostungen, Workshops oder Online-Termine pflegen Sie ebenfalls als Metaobjekte. Der Block **„Termine“** zeigt die kommenden als Liste oder Monatskalender; vergangene verschwinden von selbst. Der nächste Termin steht groß mit Foto, Text und Knopf, alle weiteren als kurze Zeilen, die sich aufklappen lassen.

### Schritt 1: Metaobjekt-Definition „Termin“

Wie bei den Standorten, mit dem Typ genau `event` und diesen Feldern:

| Schlüssel | Typ | Inhalt |
|---|---|---|
| `title` | Einzeiliger Text | Titel (Pflicht) |
| `start` | Datum und Uhrzeit | Beginn (Pflicht); ohne Beginn erscheint der Termin nicht |
| `end` | Datum und Uhrzeit | Ende; leer = eine Stunde nach Beginn |
| `kind` | Einzeiliger Text | Art: `tasting`, `workshop`, `refill_day` oder `online` übersetzt das Theme (Verkostung, Workshop, Nachfüll-Tag, Online); anderer Text erscheint wie eingegeben |
| `location` | Einzeiliger Text | Ort, z. B. „Laden Hamburg, Grindelallee 64“ |
| `store_location` | Metaobjekt-Verweis auf „Standort“ | optional, geht vor `location`: Name und Anschrift aus [Standorte](#standorte) |
| `description` | Mehrzeiliger Text | Beschreibung |
| `image` | Datei (Bild) | optional, am besten 3 : 2 |
| `link` | URL | Link zur Anmeldung |
| `product` | Produkt | optional, z. B. ein Ticket; erscheint mit Preis |
| `seats` | Einzeiliger Text | Plätze, z. B. „Noch 4 Plätze“ oder „ausgebucht“ |
| `few_seats` | Wahr oder falsch | optional, „Wenige frei“: Ist es gesetzt, stehen die Plätze auf einem Schild. Das Theme rät nicht aus dem Text; bleibt `seats` leer, steht dort „Nur noch wenige Plätze“ |

### Schritt 2: Termine eintragen

Admin → **Inhalt → Metaobjekte → Termin** → Einträge anlegen. Datum und Uhrzeit gelten in der Zeitzone Ihres Shops (**Einstellungen → Allgemein**); bei Online-Terminen nennt der Block die Zeitzone.

### Schritt 3: Auf eine Seite setzen

Theme-Editor → Abschnitt hinzufügen → **„Termine“**. Am Block wählen Sie die **„Startansicht“**, wie viele **„Termine in der Liste“** stehen und ob nur eine Art erscheint. Wählt ein Besucher eine Art oder blättert er im Kalender, steht der erste passende Termin groß.

**Kein Termin steht an:** Dann bleibt der letzte als Rückblick stehen, mit Foto, Titel und Ort, ohne Datum. Daneben trägt man sich für den nächsten ein. Unter „Ohne kommende Termine“ stellen Sie ein:

- **„Überschrift“** und **„Text“**, z. B. „Gerade ist nichts geplant“. Leer stehen dort kurze Texte des Themes.
- **„Anmeldung für den nächsten Termin zeigen“**: Shopify speichert die Adresse als Kunden mit den **„Kunden-Tags“** (Standard `newsletter, events`). So finden Sie diese Personen und schreiben ihnen, sobald der nächste Termin steht; das Theme verschickt nichts.
- **„Letzten Termin als Rückblick zeigen“**, dazu **„Link darunter“** und **„Linktext“**. Ohne eigenen Link führt er zum verknüpften Produkt, mit dessen Namen dahinter, z. B. „Zu Hause probieren: Grüntee-Probierset“.
- **„Hinweis ohne kommende Termine“** ausschalten: Der Block verschwindet ganz.

Löschen Sie deshalb nicht den allerletzten vergangenen Termin.

- **Keine Buchung:** Der Block zeigt Termine an. Anmeldungen laufen über Ihren Link oder über ein Ticket-Produkt im Warenkorb; freie Plätze tragen Sie selbst nach.
- **Höchstens 250 Einträge, vergangene zählen mit:** Löschen Sie vergangene Termine regelmäßig, sonst können neue fehlen. Ab 250 Einträgen weist der Editor darauf hin.
- **Suchmaschinen:** „Strukturierte Daten (Event)“ beschreibt jeden kommenden Termin für Suchmaschinen. Google verlangt dafür einen Ort: Füllen Sie `location` oder `store_location`, oder wählen Sie die Art `online`. Termine ohne Ort bleiben außen vor.

## Herkunftskarte

Der Block **„Herkunftskarte“** zeigt Anbaugebiete oder Rohstoffquellen als Punkte auf einer Landkarte. Ein Ort ist immer offen, mit Bild, Höhenlage, Text und Links zu den Produkten; darunter stehen alle Orte nach Land. Die Karte gehört zum Theme: Sie lädt nichts von Kartendiensten und braucht keinen Datenschutz-Hinweis.

### Schritt 1: Metaobjekt-Definition „Herkunft“

Wie bei den Standorten, mit dem Typ genau `origin` und diesen Feldern:

| Schlüssel | Typ | Inhalt |
|---|---|---|
| `name` | Einzeiliger Text | Name des Orts (Pflicht) |
| `category` | Einzeiliger Text | Kategorie wie „Tee“ oder „Gewürz“; danach filtert **„Nur diese Kategorie“** |
| `country` | Einzeiliger Text | Land; danach ist die Liste sortiert |
| `region` | Einzeiliger Text | Region |
| `latitude` | Dezimalzahl | Breitengrad, z. B. `27.04` |
| `longitude` | Dezimalzahl | Längengrad, z. B. `88.26` |
| `altitude` | Einzeiliger Text | Höhe, z. B. „600–2000 m“ |
| `description` | Mehrzeiliger Text oder Rich Text | Text zum Ort, am besten zwei Sätze |
| `image` | Datei (Bild) | optional, am besten 3 : 2 |
| `products` | Liste von Produkten | Produkte aus dieser Herkunft |
| `ingredient` | Metaobjekt-Verweis auf „Inhaltsstoff“ | optional: Link zum Eintrag im [Lexikon](12-ingredient-glossary.md) |

### Schritt 2: Orte eintragen und Karte einstellen

Admin → **Inhalt → Metaobjekte → Herkunft** → Einträge anlegen, bis zu 250. Die Mitte des Anbaugebiets genügt als Koordinate; ohne Koordinaten steht der Ort nur in der Liste. Danach im Theme-Editor → Abschnitt hinzufügen → **„Herkunftskarte“**.

- **„Kartenausschnitt“** „Automatisch (um alle Punkte)“ schneidet die Karte auf Ihre Orte zu. Bei „Welt“ oder „Europa“ stehen Orte außerhalb nur in der Liste.
- **„Anordnung“** „Ort in der freien Ecke der Karte“ legt den offenen Ort in eine Ecke ohne Punkte, unten rechts zuerst. Ist keine frei oder die Karte zu flach, steht er unter der Karte. „Karte und Ort nebeneinander“ stellt ihn rechts daneben.
- **„Zuerst gezeigter Ort“**: Name oder Handle eines Eintrags. Leer öffnet der erste Ort mit Bild.
- Liegen Orte sehr nah beieinander, rückt die Karte die Punkte etwas auseinander, damit jeder antippbar bleibt.

## Vorbestellung und Swatches

- **Vorbestellung:** Aktivieren Sie bei der Variante „Weiterverkaufen, wenn nicht auf Lager“. Bei Bestand 0 heißt der Knopf „Vorbestellen“. Einen Text wie „Mitte Dezember“ tragen Sie im Varianten- oder Produkt-Metafeld `custom.preorder_date` ein; er erscheint als „Voraussichtlicher Versand: …“. Welches Metafeld gelesen wird, legen Sie unter **Theme-Einstellungen → „Produktdaten“ → „Metafeld: voraussichtlicher Versand (Vorbestellung)“** fest.
  - **Wo es steht:** Auf Produktseite, Schnellansicht, Produktkarte, Reel, Bildmarkierung und im Produktvergleich heißt der Knopf „Vorbestellen“. In „Routine mit Produkten“, „Set zusammenstellen“, „Häufig zusammen gekauft“, „Shop the look“, „Erneut bestellen“ und den Empfehlungen im Warenkorb steht „Vorbestellung: Mitte Dezember“ in der Zeile. Die Schnellbestellliste zeigt „Bestellbar, Lieferung später“ in der Spalte Verfügbarkeit und trägt keine Eigenschaft ein.
  - **An der Bestellung:** Die Position trägt die Eigenschaft „Vorbestellung“ mit Ihrem Text, ohne Text steht dort „Versand, sobald auf Lager“. So erkennen Sie Vorbestellungen im Admin.
- **Farbfelder:** Legen Sie in Shopify für Optionswerte (z. B. Geschmack) Swatches an (Farbe oder Bild). Refill zeigt sie in der Variantenauswahl, auf Karten und in Filtern.
