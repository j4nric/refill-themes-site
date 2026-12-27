# Product data

Refill shows key figures, facts table, ingredients and trust badges from **product metafields**. The theme does not create any metafields itself – you decide which fields it reads. The suggested keys (`custom.…`) are already entered in all settings; if you create your metafields with exactly these keys, you do not need to change anything in the theme.

Every data-driven block works in three steps:

1. The product's **metafield**, if it has a value.
2. The **input in the block** (e.g. “Rows (if the metafield is empty)”), if the metafield is empty. Note: this input then applies to all products using this template.
3. **Hidden**, if both are empty.

## Overview

| Value | Where to set it | Suggested metafield | Type |
|---|---|---|---|
| Subtitle below the title | Theme settings → “Product data” → “Metafield: subtitle” | `custom.subtitle` | Single line text |
| Amount per serving (“4 capsules”) | “Metafield: amount per serving” | `custom.serving_size` | Single line text |
| Servings per pack | “Metafield: servings per pack” | `custom.servings_per_container` | Integer |
| Servings per day | “Metafield: servings per day” | `custom.servings_per_day` | Integer or decimal |
| Custom badges | “Metafield: custom badges” | `custom.badge` | Single line text or list |
| Card tag (e.g. brewing “90 °C · 3 min”) | “Card tag” = “Metafield” → “Tag metafields” | your own keys, e.g. `custom.brew_temperature, custom.brew_time` | Single line text or list |
| Preselect subscription per product | “Metafield: preselect subscription” | `custom.subscription_default` | True or false |
| Facts table | “Facts table” block → “Metafield: rows (list of metaobjects)” | `custom.data_table` | List of metaobject entries |
| Profile scales (taste, texture, solubility …) | “Metafield: profile scales” or block “Profile scales” → “Metafield” | `custom.profile` | JSON, list of single line texts or multi-line text |
| Key ingredients | “Ingredients: spotlight” block → “Metafield: ingredients (list of metaobjects)” | `custom.key_ingredients` | List of “Ingredient” metaobject entries |
| Usage / preparation | “Usage” block → “Metafield: steps” | `custom.usage` | Multi-line text |
| Trust badges | “Badges and certificates” block → “Metafield: badges (list of texts)” | `custom.certifications` | List of single line texts |
| Lab report | “Badges and certificates” block → “Metafield: lab report (file)” | `custom.lab_report` | File |
| Expected ship date | Theme settings → “Product data” → “Metafield: expected ship date (pre-order)” | `custom.preorder_date` | Single line text |
| Quantity tiers per product | “Quantity tiers” block → “Metafield: tiers per product” | your own key, e.g. `custom.quantity_tiers` | Multi-line text, list of single line texts or single line text; format see [Quantity tiers](07-cart-and-checkout.md#quantity-tiers) |
| Product delivery time (business days, `3` or `3-5`) | “Delivery date” block → “Metafield: product delivery time” | `custom.delivery_days` | Single line text |
| Benefits (USPs) | “Benefit list (USPs)” block → “Metafield: benefits” | `custom.usps` | List of single line texts or multi-line text |
| Parent collection in breadcrumbs | “Breadcrumbs” block → “Metafield: parent collection” | `custom.breadcrumb_collection` | Collection |
| Linked products (varieties as separate products) | Theme settings → “Product data” → “Metafield: linked products” | `custom.siblings` | Product (list) or collection, see [below](#setting-up-linked-products) |
| Name of the variety | “Metafield: variety name” | `custom.sibling_name` | Single line text |
| Color of the variety | “Metafield: variety color” | `custom.sibling_swatch` | Color or file (image) |
| Rating | “Rating stars” block (fixed key) | `reviews.rating`, `reviews.rating_count` | Rating, integer – filled by your reviews app |
| Add-ons for “Often bought together” | “Often bought together” block → “Metafield” | your own key, e.g. `custom.bought_together` | Product (list) |
| Free-form details (care, material, size chart …) | “Metafield content” and “Info pop-up” blocks → “Metafield” | your own key, e.g. `custom.care` | Depends on the content |

**Collection metafield:** `custom.subcollections` (collection, list) for the “Subcollections” bar, see [Collections and product cards](05-collections.md#subcollections). What each product page metafield does is described in [Product page](06-product-page.md#product-page-metafields).

The metafields for mandatory information and product safety are listed in [Mandatory information](11-compliance.md).

The Mortar and Pumice styles read some different keys in their product template (e.g. `custom.data_table`, `custom.preparation`, `custom.inci`), see [Theme styles (presets)](02-presets.md). What counts is always the key entered in the block under **“Data source (change only for custom metafields)”**.

## Creating a metafield – the basics

1. Admin → **Settings → Metafields and metaobjects** (called “Custom data” in some admin versions) → **Products** → **Add definition**.
2. Enter a name, e.g. “Servings per pack”.
3. Set **namespace and key** exactly as in the theme setting, e.g. `custom.servings_per_container`.
4. Choose the type (see table) and save.
5. Open a product → scroll to **Metafields** at the bottom and enter the value.

If you already have metafields with other keys, enter those in the theme (format `namespace.key`) instead of creating new ones.

## Key figures: serving, price per day, supply duration

The **“Key figures”** block on the product page and the product cards show:

| Display | Calculation |
|---|---|
| Serving, e.g. “Daily dose 2 capsules” | Label from “Serving label” + `custom.serving_size` |
| Servings | `custom.servings_per_container` |
| Price per day / serving | Price of the selected variant (or subscription price) ÷ servings per pack; with “Price per” = “Day”, also × servings per day |
| Supply duration: “30 days”, with “Lasts until Jan 25” below | Servings per pack ÷ servings per day; the visitor's browser calculates the date |

In the block, the number is large, its unit follows in small type, and the label sits below: “**30** days · Lasts until Jan 25”. All numbers in the row have the same size; if one value is long (“1 level scoop”), they all get smaller.

To set it up:

1. Create the metafields `custom.serving_size` (single line text) and `custom.servings_per_container` (integer).
2. Optionally create `custom.servings_per_day`. Without a value, 1 is used.
3. Fill in your products, e.g. “2 capsules” and “60”.
4. In the **“Key figures”** block, check **“Show price per day or serving”** and **“Show supply duration (“Lasts 30 days – until …”)”**.
5. On product cards: Theme settings → “Product data” → **“Show key figures (serving, servings)”** (off by default) and **“Show price per day or serving”**, see [Collections and product cards](05-collections.md#product-cards). The cards’ **“Image ratio”** and **“Image fit”** are set there too.

**Serving label:** Theme settings → “Product data” → **“Serving label”** (“Daily dose”, “Serving”, “Cup”, “Application”, “Feeding”). If none of these fits, choose **“Custom text”** and enter, for example, “Bar” under **“Custom label”**. Translate the text for other languages with the Translate & Adapt app.

**Variants with different pack sizes** (500 g / 1 kg): also create `custom.servings_per_container` as a **variant metafield** with the same key (Settings → Metafields and metaobjects → **Variants**) and fill in the servings **for every variant**. Every place – product card, shelf, mega menu, key figures, facts label, fill bar, purchase options, calculators, cart and product comparison – follows the same rule:

1. If the variant has its own servings, they apply.
2. Otherwise the product's servings apply, but only if all variants have the same price (e.g. flavors of one size) or for the **first** variant – the product's servings belong to the first variant.
3. Otherwise the theme shows **no** supply and no price per day for that variant instead of calculating wrongly with the servings of another pack (e.g. 500 g with the 100 servings of 300 g).

The price per day or serving uses the same formula everywhere: price ÷ servings per pack, with “Price per” = “Day” times servings per day, rounded to whole cents. Product cards and the product comparison use the cheapest variant, the shelf and the empty cart the selected or first available one, the product page the selected variant. When a customer switches the size, the product page also updates the “Servings per pack” of every facts table without reloading.

**Additional key figures:** In the “Key figures” block, add a **“Label”** and **“Value (e.g. 250 ml or 3/5 for a scale)”** under **“Additional key figure 1”** and **“Additional key figure 2”**. Connect the value to a metafield with the dynamic source icon so each product shows its own value. A value like “3/5” (3 to 10 steps) is shown as a bar.

### Supply in servings instead of days

For products that are not used up by the day – tea, coffee, spices – supply reads better in servings: **Theme settings → “Product data” → “Count reach in”** → **“Servings”** (default “Days”). Every place that showed “Lasts 30 days” then shows the servings per pack, named after **“Serving label”** in the plural:

**“Reach in the quantity field”** (off by default) shows how long the chosen quantity lasts, below the number in the quantity field of the product page, e.g. “50 days” or “50 cups”.

| Place | Days (default) | Servings |
|---|---|---|
| Supply bar on product cards and the mega menu feature | “Lasts · 30 days”, bar full from 100 days | “Makes · 50 cups”, bar full from 100 servings |
| Facts label | “One pack lasts · 30 days” | “One pack makes · 50 cups” |
| Fill bar (source “Product”) | The bar is the pack: dark “21 days until the next pack”, light for the reserve “+8 days”; if the pack runs out sooner “15 days’ supply” with a gap up to “Day 21: next delivery” | the same scale in servings (until the delivery: interval × servings per day): “42 cups until the next pack”, reserve “8 cups left”, with a gap “12 cups per pack”; without servings per day full, “50 cups per pack” |
| Key figures | “30 days · Lasts until Jan 25” | “50 cups · Makes” (no date) |
| Purchase options (fill bar with a subscription) | Maximum = interval, fill = supply | Maximum = servings per interval (interval × servings per day), fill = servings of the pack, “50 cups per pack” |
| Cart (subscription line) | “Lasts 60 days” | “Makes 100 cups” (servings × quantity) |
| “Reorder” with remaining supply | “Lasts about 8 more days” | “About 16 cups left”, only with servings per day |

**Servings per day:** Purchase options and cart need the `custom.servings_per_day` metafield for their bar (without a value the bar is hidden; the text stays). How many cups someone drinks a day is an assumption – enter a typical value (for tea e.g. 2). The same value also preselects the matching subscription interval. “Price per” is independent of this (e.g. “Price per cup”). The supply calculator and the product comparison keep counting days.

## Setting up the facts table

The facts table reads a **list of metaobject entries**. Each entry is one row.

### Step 1: Metaobject definition “Facts row”

1. Admin → **Settings → Metafields and metaobjects → Metaobjects → Add definition**.
2. Name it, e.g. “Facts row”.
3. Add fields – the **keys** must be exactly these:

| Key | Type | Content |
|---|---|---|
| `label` | Single line text | Row name, e.g. “Magnesium” or “Energy” |
| `amount` | Single line text | Second column, e.g. “300 mg” |
| `nrv` | Single line text or number | Third column; for supplements the number without a % sign (the theme adds “%”) |
| `indent` | True or false | Optional: “of which” row, indented |
| `ingredient` | Metaobject reference to “Ingredient” | Optional: links the row to the glossary; without `label`, the ingredient's name is shown |

4. Under **Access**, turn on **Storefronts** access and save.

### Step 2: Product metafield

1. **Settings → Metafields and metaobjects → Products → Add definition**.
2. Namespace and key `custom.data_table`, type **Metaobject**, referencing “Facts row”, **List of entries**.

### Step 3: Create rows and assign them

1. Admin → **Content → Metaobjects → Facts row** → add entries.
2. Open a product → “Facts table” metafield → select the entries in the order you want.

### Step 4: Configure the block

**“Facts table”** block → **“Table type”**:

| Table type | Columns |
|---|---|
| “Supplements (amount · % NRV)” | Ingredient · per daily dose · % NRV |
| “Food (per 100 g · per serving)” | Nutrient · per 100 g · per serving |
| “Pet food (analytical constituents)” | Analytical constituents |
| “Feeding guide (weight · amount)” | Body weight · amount per day |
| “Composition (ingredient · share or function)” | Ingredient · share · function; empty column headers show these defaults, your own replace them |
| “Custom columns” | Enter “Column header 1” to “Column header 3” yourself |

Except for supplements, the third column is optional: if the rows have no values for it, it is left out. A custom **“Footnote”** replaces the default footnote for every table type.

**Composition and INCI list:** The “Composition” table type suits blends (chai: cinnamon 30 %, ginger 20 % …) and cosmetics (INCI name · function). Under **“Source”** choose **“Facts table metafield (rows)”** (metaobjects as above) or **“Text metafield (list, e.g. INCI)”**. The text metafield (default `custom.inci`, single or multi-line text) holds the entries separated by commas or line breaks, e.g. `Aqua, Glycerin, Butyrospermum Parkii Butter*, Parfum`; the table shows them as a running list in this order. In the block picker: “Facts table: composition” and “Facts table: composition (INCI)”.

**Without metaobjects:** enter the rows in **“Rows (if the metafield is empty)”**, one row per line: `Name | Value | third column`. Start a line with `-` to indent it. This input applies to all products without a filled metafield – mainly useful in a separate product template for a single product.

If the metafield has a different type than expected, the editor shows a note and the theme uses the input from the block.

**Look:** The facts table looks like the facts label: a large title in the heading font above a thick bar, the serving in the data font below, rows on thin lines, values large on the right in the heading font, “of which” rows indented, a heavy line and the footnote at the bottom. **“Surface”**: “Label (lead color)” (default) or “Paper with frame” (white with a heavy frame). If a page has several tables, choose “Paper with frame” for all but one – the lead color marks only one thing per screen. On the “Label” color scheme (scheme 5) the table turns light automatically. The theme setting **“Style” → “Label”** applies here too: “Band” with an inner frame and double lines, “Clear” light with the lead color only on the title row.

## Ingredients

The **“Ingredients: spotlight”** block shows key ingredients with image, form, source and description.

1. Create the metaobject definition **“Ingredient”** with the type handle `ingredient` (Settings → Metafields and metaobjects → Metaobjects → Add definition):

| Key | Type |
|---|---|
| `name` | Single line text |
| `form` | Single line text, e.g. “Bisglycinate” |
| `source` | Single line text, e.g. “Germany” |
| `description` | Multi-line text |
| `image` | File (image) |
| `vegan` | True or false (optional, shown in the profile) |

2. Turn on **Storefronts** access.
3. Create the product metafield `custom.key_ingredients`: type **Metaobject** → “Ingredient”, **List of entries**.
4. Add entries under **Content → Metaobjects → Ingredient** and select them on the product.

The same entries power the [Ingredient glossary](12-ingredient-glossary.md). The type handle `ingredient` is required for it.

**Profile:** The **“Ingredient: profile”** block shows up to three details. Under **“Details”** enter a **label** and the metaobject **field key** for each. Defaults are form (`form`), source (`source`) and vegan (`vegan`); for skincare e.g. “Function” (`function`), for tea “Growing region” (`region`) and “Altitude” (`altitude`). An empty key hides the detail.

**Products for an ingredient via the INCI list:** In the **“Ingredient: products”** block enter `custom.inci` under “Metafield: ingredient list (text)”. A product matches if its list contains the value of the ingredient's `inci_name` field (e.g. “Butyrospermum Parkii Butter”), otherwise the name.

**Without metaobjects:** if the metafield is empty, the block shows its **“Ingredient”** sub-blocks with “Image”, “Name”, “Form and source” and “Description”.

## Badges on product cards

Besides “Sold out” and “Sale”, cards show up to two custom badges on the photo:

- **Product tag** in the form `badge:New` – the tag `badge:New` creates the badge “New”.
- **Metafield** from **“Metafield: custom badges”** (default `custom.badge`), single line text or a list of texts.

Badges work as long as they are rare: use them for new arrivals, seasonal goods or awards, not for every second product.

**Card tag:** Under **“Card tag”** you choose between the **“Subscription discount”** (default, on products with subscription plans) and a **“Metafield”**. With “Metafield”, enter up to three product metafields separated by commas under **“Tag metafields”**, e.g. `custom.brew_temperature, custom.brew_time` – the card then shows “90 °C · 3 min”. Products without a value (e.g. spices without brewing details) get no tag. The subscription discount then only appears in the purchase options, or on the card as well if you turn on **“Also show the subscription discount above the price”**.

**“Tag position”:** “Below, with the text” (default) places the subscription discount as a row above the price and the metafield details to the left of the price per cup. “On the photo” shows either as the first badge on the photo; “Sold out” takes precedence there.

**“Custom badge style”**: “Neutral”, “Accent color” or “Lead color”. So that only one thing per card carries the lead color, custom badges stay neutral when the subscription discount already uses it. To give individual badges their own colors, use **“Badge colors”**. Shape, order and all settings: [Collections and product cards](05-collections.md#badges).

## Profile scales

The **“Profile scales”** block (category “Product: facts”) shows properties as a scale – such as the taste profile of a tea (brisk, floral, smoky), the texture of a cream (light ↔ rich) or how well a powder dissolves. Each property is one row: the label on the left, boxes, dots or a bar between the labels of both ends on the right, and the value (“3/5”) behind it if you like. In very narrow columns the parts stack, in wide sections two properties stand side by side. Screen readers hear “Acidity: 2 of 5, scale from mild to bold”.

**Data per product:** create a product metafield `custom.profile` (the key can be changed under theme settings → “Product data” → “Metafield: profile scales” or in the block). Two formats:

| Type | Content |
|---|---|
| **JSON** | List with `label`, `value` and optionally `left`, `right`, `max`:<br>`[{"label": "Acidity", "value": 2, "left": "mild", "right": "bold"}, {"label": "Body", "value": "3/5"}]`<br>Short form without ends: `{"Acidity": 2, "Sweetness": 3.5}` |
| **List of single line texts** or **multi-line text** | one property per entry or line: `Label \| value \| left \| right`, e.g. `Texture \| 4 \| light \| rich`; without ends also `Scent: 2` |

Values are numbers with a comma or point (half steps fill half a box) or fractions such as `3/5`. Without a fraction, **“Steps for metafield values”** applies (default 5, possible 3–10). Entries without a label or without a number are skipped.

**Without a metafield:** add entries under **“Property”** in the block – **“Label”**, **“Value”** (0–10, half steps), **“Steps”**, **“Left label (low)”** and **“Right label (high)”**. These entries apply to all products using the template that have no metafield values. A filled metafield takes priority; the editor points this out.

**Settings:** “Heading”, **“Style”** (boxes, dots – round or square depending on “Corners” –, bar), **“Scale width”** (“Automatic” and “Narrow”: the scale stays short and all scales line up; “Full width”: it takes the free space in the row), **“Show value as number (3/5)”**, “Note” (e.g. “Rated by our tasting team”) and **“Product”** – empty means the product of the page; with a selected product the block works on any page, e.g. next to “Featured product”. The first and last dot always sit at the ends of the scale.

**On product cards:** theme settings → “Product data” → “Product cards” → **“Show profile scales on product cards”**: up to three properties from the same metafield as one-line scales below the key figures (collections, search, product lists).

**Look:** Each property sits on a thin ink line; boxes are square, reached steps filled in ink, empty ones with a thin border. The lead color is not used here.

Scales describe properties, not effects. Do not put health or efficacy claims into labels or notes.

## Trust badges and lab report

1. Create `custom.certifications` as a **list of single line texts** and fill it per product, e.g. “Vegan”, “Lab tested”. Only list certifications you can prove.
2. Optionally create `custom.lab_report` as a **file** – the block links to it with “View report”; set **“Link text for the report”** to e.g. “View lab report” or “View certificate”.
3. Without a metafield: enter badges in the block under **“Badges (if the metafield is empty)”**, one per line.

## Usage

**“Usage”** block: steps from `custom.usage` (multi-line text, one line = one step) or from **“Steps (if the metafield is empty)”**. Under **“Key values”** are **“Temperature”**, **“Time”** and **“Amount”**, e.g. “85 °C · 3 min · 2 g / 250 ml”. Empty fields are hidden; you can connect them to metafields with dynamic sources. With key values, values and steps stand on one card: the values large and all the same size side by side, the steps as a list to their right (below on mobile; from five steps always below, in two columns). The shape of the card follows your style: a hang tag with “Price tag: Hang tag”, otherwise a panel with a border or a card with the corner radius of the theme. Without key values the steps appear in columns with a large number.

## More content from metafields

- **“Metafield content”**: enter a heading, connect a metafield (**“Metafield”**) and choose the display; with **“Collapsible”** it becomes a collapsible area. Without a metafield value it shows the text in the block. Details in [Product page](06-product-page.md#metafield-content). (The older “Metafield collapsible” block keeps working in existing templates but is no longer in the picker.)
- **“Info pop-up”**: content from a product metafield (rich text, text, page reference, image, metaobject) in a window – a size or dosage table per product, for example. See [Product page](06-product-page.md#info-pop-up-size-chart-and-dosage-table).
- **“Tabs”**: connect a tab's **“Content”** to a metafield (rich text or multi-line text) with the dynamic source icon. Empty tabs are hidden.

## Setting up linked products

For varieties that are separate products, such as “Nettle Shampoo” and “Chamomile Shampoo”. One metafield connects them; after that they show each other on the [product page](06-product-page.md#linked-products-varieties-as-separate-products) and, if you like, on [product cards](05-collections.md#linked-products-on-cards). Two more metafields for name and color are optional.

### Step 1: Connect the products

Admin → **Settings → Metafields and metaobjects → Products → Add definition**, name “Linked products”, namespace and key `custom.siblings`. For the type, you have a choice:

| Type | How you maintain it | Good for |
|---|---|---|
| **Product**, “List of products” | Enter all varieties in every variety, ideally including the product itself and in the same order everywhere. | few varieties |
| **Collection**, “One collection” | Create a collection with all varieties and choose it in every variety. The order is that of the collection. | many varieties, frequent new arrivals |

- **Only what is entered in the product itself counts.** If only “Rosemary” names the variety “Lavender”, the “Lavender” page shows nothing. Fill in the metafield for every variety.
- The product of the page is always included. If it is missing from the list, it comes first; the order then changes from page to page.
- Duplicate and unpublished products are left out.
- The collection must be published to the Online Store sales channel. It does not need a place in the menu.
- The product page shows up to 50 varieties, cards show four.

### Step 2: Name of the variety (optional)

Without an entry, the theme takes the product title and leaves out what all titles start or end with: “Nettle Shampoo” and “Chamomile Shampoo” become “Nettle” and “Chamomile”, “Shampoo Kamille” and “Shampoo Brennnessel” become “Kamille” and “Brennnessel”. If that does not fit, create `custom.sibling_name` (type **Single line text**) and enter the name, e.g. “Rosemary”. Translate it for other languages with Translate & Adapt.

### Step 3: Color of the variety (optional)

Create `custom.sibling_swatch`, type **Color** or **File** (an image, e.g. a detail of the ingredient), and fill it in for every variety. Without a color, cards show the product image. Swatches only appear with **“Show color swatches”** (Theme settings → “Product data” → “Product cards”).

### Step 4: Check

Open one of the product pages in the theme editor. If something is missing, a note with the name of the metafield appears in place of the block. If you chose other keys, enter them under **Theme settings → “Product data”** in **“Metafield: linked products”**, **“Metafield: variety name”** and **“Metafield: variety color”**.

## Locations

You maintain shops, refill stations and stockists as metaobjects, not in the theme editor. The **“Store locator”** block shows them by city, with search, features, “Near me” and an optional map.

### Step 1: Metaobject definition “Location”

1. Admin → **Settings → Metafields and metaobjects → Metaobjects → Add definition**.
2. Name “Location”, type exactly `store_location`.
3. Add fields – the **keys** must be exactly these:

| Key | Type | Content |
|---|---|---|
| `name` | Single line text | Name of the location (required) |
| `street` | Single line text | Street and number |
| `zip` | Single line text | Postal code |
| `city` | Single line text | City; the list is sorted by it |
| `country` | Single line text | Country |
| `latitude` | Decimal | Latitude, e.g. `52.520008` |
| `longitude` | Decimal | Longitude, e.g. `13.404954` |
| `phone` | Single line text | Phone |
| `email` | Single line text | Email |
| `website` | URL | Website |
| `opening_hours` | Multi-line text | Opening hours, one line per day or period |
| `features` | List of single line texts | Features such as “Refill station” or “Pickup”; the same spelling becomes one filter |
| `image` | File (image) | Optional |
| `description` | Multi-line text | Optional, short description |
| `shopify_location` | Single line text | Optional: name of the Shopify location for pickup, see below |

4. Under **Access**, turn on **Storefronts** access and save.

### Step 2: Add locations

Admin → **Content → Metaobjects → Location** → add entries, up to 250. Most map apps show the coordinates when you right-click a place. Without coordinates the location still appears; it is then missing on the map and comes last with “Near me”.

### Step 3: Add them to a page

Theme editor → Add section → **“Store locator”**. The block contains the parts “Search”, “Features”, “Map” and “List”; you can reorder or hide them. Without locations, the block doesn’t appear in the store.

- **Structure:** the city stands large at the start, next to it name, address, opening hours, phone and features. Several shops in one city name it only once. An addition in parentheses, e.g. “Halle (Saale)”, only appears in the address. **“More”** opens description, email and website.
- **Rows or cards:** in the “List” part, **“Columns”** decides whether each location is a row (one column) or a card (two or three columns). On mobile, each location has **“Route”** and, with a phone number, **“Call”** below it.
- **Route:** the button opens Google Maps, on Apple devices Apple Maps – with the coordinates as destination, otherwise the address. Nothing is sent before the click.
- **Privacy:** “Near me” asks for the position only after a click and calculates in the browser only. The map (OpenStreetMap) loads only after a click on “Load map”, with a note on data transfer before it. Enter the **“Privacy policy link”** in the “Map” part and mention OpenStreetMap there.
- **Pickup on the product page:** in the “Pickup availability” block, turn on **“Link store locator locations”** and choose your page under **“Locations page”**. Locations are matched by the `shopify_location` field or, if it is empty, by the same name as the Shopify location.

## Events

Tastings, workshops or online events are metaobjects as well. The **“Events”** block shows upcoming ones as a list or month calendar; past events disappear on their own. The next event stands large with photo, text and button, all others as short rows that open.

### Step 1: Metaobject definition “Event”

As for the locations, with the type exactly `event` and these fields:

| Key | Type | Content |
|---|---|---|
| `title` | Single line text | Title (required) |
| `start` | Date and time | Start (required); without a start the event doesn’t appear |
| `end` | Date and time | End; empty = one hour after the start |
| `kind` | Single line text | Type: the theme translates `tasting`, `workshop`, `refill_day` and `online` (Tasting, Workshop, Refill day, Online); any other text appears as entered |
| `location` | Single line text | Place, e.g. “Hamburg shop, Grindelallee 64” |
| `store_location` | Metaobject reference to “Location” | Optional, takes priority over `location`: name and address from [Locations](#locations) |
| `description` | Multi-line text | Description |
| `image` | File (image) | Optional, ideally 3:2 |
| `link` | URL | Link for registration |
| `product` | Product | Optional, e.g. a ticket; appears with its price |
| `seats` | Single line text | Places, e.g. “4 places left” or “fully booked” |
| `few_seats` | True or false | Optional, “Few left”: when it is set, the places appear on a tag. The theme doesn't guess from the text; if `seats` is empty, the tag says “Few places left” |

### Step 2: Add events

Admin → **Content → Metaobjects → Event** → add entries. Date and time use your store’s time zone (**Settings → General**); for online events the block names the time zone.

### Step 3: Add them to a page

Theme editor → Add section → **“Events”**. In the block you choose the **“Initial view”**, how many **“Events in the list”** are shown and whether only one type appears. When a visitor picks a type or browses the calendar, the first matching event is the large one.

**No event coming up:** The last one then stays as a look back, with photo, title and location but no date. Next to it, visitors sign up for the next one. Under “Without upcoming events” you set:

- **“Heading”** and **“Text”**, e.g. “Nothing on the calendar”. Left empty, short texts of the theme appear.
- **“Show sign-up for the next event”**: Shopify saves the address as a customer with the **“Customer tags”** (default `newsletter, events`). That’s how you find these people and write to them once the next event is set; the theme doesn’t send anything.
- **“Show last event as a look back”**, plus **“Link below it”** and **“Link text”**. Without a link of your own it leads to the linked product, followed by its name, e.g. “Taste it at home: Green Tea Tasting Set”.
- Turn off **“Message without upcoming events”**: the block disappears completely.

So don’t delete the very last past event.

- **No booking:** the block displays events. Registrations run through your link or a ticket product in the cart; you update free places yourself.
- **At most 250 entries, including past ones:** delete past events regularly, otherwise new ones may be missing. From 250 entries on, the editor shows a note.
- **Search engines:** “Structured data (Event)” describes every upcoming event for search engines. Google requires a location: fill in `location` or `store_location`, or use the type `online`. Events without a location are left out.

## Origin map

The **“Origin map”** block shows growing regions or sources of raw materials as points on a map. One place is always open, with image, altitude, text and product links; all places are listed below by country. The map is part of the theme: it loads nothing from map services and needs no privacy note.

### Step 1: Metaobject definition “Origin”

As for the locations, with the type exactly `origin` and these fields:

| Key | Type | Content |
|---|---|---|
| `name` | Single line text | Name of the place (required) |
| `category` | Single line text | Category such as “Tea” or “Spice”; **“Only this category”** filters by it |
| `country` | Single line text | Country; the list is sorted by it |
| `region` | Single line text | Region |
| `latitude` | Decimal | Latitude, e.g. `27.04` |
| `longitude` | Decimal | Longitude, e.g. `88.26` |
| `altitude` | Single line text | Altitude, e.g. “600–2000 m” |
| `description` | Multi-line text or rich text | Text about the place, ideally two sentences |
| `image` | File (image) | Optional, ideally 3:2 |
| `products` | List of products | Products from this origin |
| `ingredient` | Metaobject reference to “Ingredient” | Optional: link to the entry in the [glossary](12-ingredient-glossary.md) |

### Step 2: Add places and set up the map

Admin → **Content → Metaobjects → Origin** → add entries, up to 250. The center of the growing region is enough as a coordinate; without coordinates the place is only in the list. Then in the theme editor → Add section → **“Origin map”**.

- **“Map area”** “Automatic (around all points)” crops the map to your places. With “World” or “Europe”, places outside appear in the list only.
- **“Layout”** “Place in the free corner of the map” puts the open place in a corner without points, bottom right first. If none is free or the map is too flat, it appears below the map. “Map and place side by side” puts it to the right.
- **“Place shown first”**: name or handle of an entry. If empty, the first place with an image is open.
- If places are very close together, the map moves the points slightly apart so that each one can still be tapped.

## Pre-order and swatches

- **Pre-order:** turn on “Continue selling when out of stock” for the variant. At zero stock, the button reads “Pre-order”. Enter a text such as “mid-December” in the variant or product metafield `custom.preorder_date`; it appears as “Expected to ship: …”. Which metafield is read is set under **Theme settings → “Product data” → “Metafield: expected ship date (pre-order)”**.
  - **Where it shows:** on the product page, in the quick view, on product cards, reels, image hotspots and in the product comparison, the button reads “Pre-order”. In “Routine with products”, “Build a set”, “Often bought together”, “Shop the look”, “Reorder” and the cart recommendations, the row reads “Pre-order: mid-December”. The quick order list shows “Available to order, ships later” in the availability column and adds no property.
  - **On the order:** the line item carries the property “Pre-order” with your text; without a text it reads “Ships when available”. This is how you spot pre-orders in the admin.
- **Swatches:** set up swatches (color or image) for option values (e.g. flavor) in Shopify. Refill shows them in the variant picker, on cards and in filters.
