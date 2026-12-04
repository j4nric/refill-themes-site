# Theme styles (presets)

Refill comes in three styles. All three share the same code, blocks and metafields. They differ in design, home page, product template and the terms used for servings and prices.

## Overview

| | Refill | Mortar | Pumice |
|---|---|---|---|
| Industry | Supplements, sports nutrition | Spices, tea, coffee | Natural cosmetics, drugstore |
| Design | “Label” style: paper, ink and yellow as the lead color, square, heavy rules | “Counter” style: paper, card, dark brown as ink and ochre as the lead color, rounded, band labels, double rules, hanging price tags | “Flacon” style: paper, card, fir green as ink and mint as the lead color, strongly rounded, clear-glass label, hairlines, airy spacing |
| Heading font | Anton, uppercase | Fraunces, as typed, emphasis in italics | Jost light, as typed |
| “Corners” | “Square” | “Round”, pill buttons | “Very round”, pill buttons and inputs |
| “Serving label” | “Daily dose” | “Cup” | “Application” |
| “Price per” | “Day” | “Cup” | “Application” |
| “Custom badge style” | “Neutral (outline)” | “Accent color” | “Neutral (outline)” |
| Mandatory information: “Product type” | “Food supplement” | “Food (e.g. tea, spices)” | “Cosmetics” |
| Facts table: “Table type” | “Supplements (amount · % NRV)” | “Food (per 100 g · per serving)” | no facts table |
| Header | Rule below, announcement bar in ink, a featured product as a yellow field in the mega menu, cart as a dark field with the count | Small uppercase with wide spacing, submenu slides down, search expands in the bar, globe icon, always sticky | Rule below, announcement bar in fir green, pill-shaped menu items, content-width submenu with image tiles, search, account and cart as text |
| Product gallery | Grid | Slider with thumbnails on the left | Mosaic |
| Collection | 4 columns, 20 : 21, header with product count and no image, yellow promo tile after product 5 | 4 columns, 20 : 21, header with product count and no image, subcollections from the main menu, ochre promo tile after product 5 | 4 columns, 20 : 21, header with product count and no image, subcollections from the main menu, mint promo tile after product 5 |
| Product cards on hover | Zoom that follows the mouse, card footer in the lead color | Second image, no zoom | Subtle zoom |
| “Compare” on product cards | Off (compare from the product page and the “Compare” page) | Off (like Refill) | Off (like Refill) |
| Cart after adding | “Drawer” | “Drawer” | “Drawer” |
| Animation | Motion character “Cut – sharp and fast”: surfaces appear with a cut and their content is set in, headings slide out of an edge line by line, cards appear with a cut; pages crossfade | Motion character “Calm”: surfaces and cards lift, buttons give when pressed | Motion character “Soft”: images first, text from a short mask, pages rise |

You can change all of these later. The terms are in **Theme settings → “Product data”**; product type and table type are in the **“Mandatory information”** and **“Facts table”** blocks of the product template. The header is covered in [Header and navigation](04-header.md), cards and collections in [Collections and product cards](05-collections.md), the gallery in [Product page](06-product-page.md) and animation in [Animation](08-animation.md).

## Refill – supplements

**Home page:** shelf hero, “Reorder”, facts label, benefits bar, bestsellers, product finder, subscription versus one-time purchase, “How the subscription works” (timeline with fill bar), “Ingredients: spotlight”, offer with countdown (switched off after installing), FAQ, blog posts.

**Product page:** product media, title with rating stars, key figures (daily dose, supply duration, price per day), variant picker, purchase options with fill bar, price, buy buttons, delivery date, pickup availability, “Compare”, info popup, profile scales, supply and savings calculators, badges and certificates, benefit list, description, “Care and handling” (metafield content), mandatory information, product safety, “Often bought together”. Below that, the “Facts and ingredients” section with **“Facts table”** and **“Ingredients: spotlight”**, subscription versus one-time purchase, a routine, recommendations and “Recently viewed”, with no dividers between the sections.

**Mandatory information:** product type “Food supplement”. The **“Default name (food supplements)”** and **“Default warnings”** apply to all products without their own metafield. Products that are not food supplements (e.g. protein bars) get the tag from **“Exclusion tag for default information”** (default `kein-nem`).

**Suggested metafields:** `custom.data_table` (facts table), `custom.other_ingredients` (ingredients), `custom.usage` (recommended use), `custom.warnings`, `custom.certifications`.

The **Product (subscription)** template (`product.subscription`) places the purchase options directly below the price, see [Subscriptions](10-subscriptions.md).

## Mortar – spices, tea, coffee

**Home page:** shelf hero (gap “Empty in 8 cups”), “Reorder”, label panel “By the cup” with a fill bar, benefits bar, bestsellers (eight cards), “Tea of the month” (featured product), product finder, subscription vs. one-time comparison, “How it works” (timeline with a fill bar over 21 days), “Origins in focus” (four growing regions with brewing details), offer with countdown (switched off after installation), FAQ, blog posts (from the `news` blog; if it does not exist, the section is hidden).

**Product page:** like Refill, without the badges block, with an info pop-up “Which pouch size?”, flavor profile and benefits in a row. Below the buy column are the **“Facts table”** with the food table type (nutrient · per 100 g · per serving) and **“Usage”** with a preparation heading and key values such as “85 °C · 3 min · 2 g / 250 ml”.

**“Product (refill)” template** (`product.refill`): for goods sold in a tin or jar with a refill pack – the spices in the demo. Below the title is the statement “Buy the tin once. Refill it from the bag.”, the packs are shown as rows, followed by a note about the refill pack. The purchase options show no fill bar, and there are no per-cup key figures. Assign it on the product, on the right under **“Theme template”** (`refill`). Whether “One-time purchase” is preselected is controlled by the theme setting **“Preselect subscription”** for all templates together (off in the Mortar style).

**Key figure as a scale:** In the **“Key figures”** block you can add up to two more values. A value like “3/5” is shown as a bar – useful for roast level, heat or intensity.

**Suggested metafields:** `custom.data_table` (nutrition facts), `custom.ingredients` (ingredients), `custom.preparation` (preparation steps).

> The preparation steps and key values in the template are a tea example. As long as `custom.preparation` is empty for a product, this sample text is shown. Fill the metafield for each product or change the steps and key values in the block.

## Pumice – natural cosmetics and drugstore

**Home page:** shelf hero with packs in true proportion (gap “Empty in 4 weeks” next to the refill pouch), “Reorder”, facts label “Refill facts” (per 100 ml in the bottle and from the pouch) with fill bar, benefits bar, bestsellers (eight cards), product finder, comparison “Refill instead of buying new”, “How the refill plan works” (timeline with a fill bar over 16 weeks), “Raw materials in focus” (four raw materials with INCI names), volume offer (two cells “2 pouches −5%” and “3 pouches −10%”, switched off after installation because it needs the store’s discounts), FAQ, blog posts.

**Product page:** like Refill, without the badges block, with key figures below the title, an info pop-up “Which size fits?” and benefits side by side. Below that, **“Usage”** with a usage heading and **“Ingredients: spotlight”**. There is no facts table; if you need one, add the **“Facts table”** block with **“Custom columns”**.

**Mandatory information:** product type “Cosmetics”: “Ingredients (INCI)”, “How to use”, “Responsible person” and “Period after opening” from `custom.pao` (e.g. “12 M”).

**Suggested metafields:** `custom.inci` (INCI list), `custom.usage` (how to use), `custom.pao`, `custom.key_ingredients`.

> The numbers in the shelf, facts label, comparison and timeline on the home page are an example (liquid soap, six washes a day, a pouch every 16 weeks). Replace them with the values of your own lead product.

## Common to all styles

- **Collections and products** are not preselected in the Mortar and Pumice templates: the collection list shows all collections with products, and the product finder and sampler link to “All products” until you choose your own collections.
- **Menus**: Mortar and Pumice use “Main menu” and “Footer menu”, which exist in every store.
- **Logo lists** intentionally ship without sample logos: made-up press mentions would be misleading.
- **Rating stars** and **“Often bought together”** (source “Automatic”) are in every product template; without a reviews app or recommendations they stay hidden.
- The **accessibility panel** and the **Follow on Shop** button are off in every style.
- **Headings in templates** (e.g. above the preparation steps) are pre-filled. Change them in the block's **“Heading”** setting to match your store's language.

## Pet food and other industries

There is no separate style for pet food. Set up any of the three styles like this:

| Setting | Value |
|---|---|
| Theme settings → “Product data” → “Serving label” | “Feeding” |
| Theme settings → “Product data” → “Price per” | “Day” |
| “Facts table” block → “Table type” | “Pet food (analytical constituents)” or “Feeding guide (weight · amount)” |
| “Mandatory information” block → “Product type” | “Pet food” |

The block picker offers the facts table directly in matching variants: “Facts table: supplements”, “Facts table: nutrition”, “Facts table: feed”, “Facts table: feeding”, “Facts table: composition” and “Facts table: composition (INCI)”.

For all other consumables, choose “Serving” or “Application” and the product type “Other”.

## What “Serving label” and “Price per” do

- **“Serving label”** appears in the key figures, on product cards, in the facts table header and in structured data, e.g. “Cup 2 g”.
- **“Price per”** controls the “€ per day” or “€ per cup” value. “Day” uses servings per day; all other values use one serving (price divided by servings per pack).

Where the numbers come from is explained in [Product data](09-product-data.md).
