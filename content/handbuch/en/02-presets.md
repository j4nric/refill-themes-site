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
| “Photo badges” | “In a cutout” (stepped corner) | “Paper tag” | “In a cutout” (soft curve) |
| “Custom badge style” | “Neutral” | “Lead color” | “Neutral” |
| Mandatory information: “Product type” | “Food supplement” | “Food (e.g. coffee, tea, spices)” | “Cosmetics” |
| Facts table: “Table type” | “Supplements (amount · % NRV)” | “Custom columns” | “Composition (ingredient · share or function)” |
| Header | Rule below, announcement bar in ink, a featured product as a yellow field in the mega menu, the subscription item in bold, cart as a dark field with a yellow count | Logo centered (with long menus only on wide windows), “Sale” with a dashed underline, submenu with image tiles, search expands in the bar, always sticky; list menu on phones | Rule below, announcement bar in fir green, pill-shaped menu items, “Sale” underlined, content-width submenu with image tiles, search field, account and cart as icons; on phones, menu, search, account, and cart in a bar at the bottom |
| Product gallery | Grid | Slider with thumbnails on the left | Mosaic |
| Collection | 4 columns, 20 : 21, header with product count and no image, yellow promo tile after product 5 | 4 columns, 20 : 21, header with product count and no image, subcollections from the main menu, ochre promo tile after product 5 | 4 columns, 20 : 21, header with product count and no image, subcollections from the main menu, mint promo tile after product 5 |
| Product cards on hover | Zoom that follows the mouse, card footer in the lead color | Second image, no zoom | Subtle zoom |
| “Compare” on product cards | On | Off (compare from the product page and the “Compare” page) | Off (like Mortar) |
| Product cards show | Reach bar on the image | Reach bar on the image, flavor profile as a scale | Reach bar below the title |
| Product cards on phones | Shoppers can switch between tiles and a list above the products | Shorter cards with a plus beside the price, second image by swiping | As on computers |
| “Reach in the quantity field” | on | on | off |
| Cart after adding | “Drawer” | “Notification” (a short message; the cart button still opens the drawer) | “Drawer” |
| Footer | Large shop name at the bottom, social networks as names | Large shop name at the top, social networks with icon and name | Large shop name at the bottom, plain headings, social networks as icons |
| “Disclosure icon” | “Plus / minus” | “Chevron” | “Plus / minus” |
| Text buttons | “Text with arrow” | “Text with arrow” | “Tinted fill” |
| Animation | Motion character “Cut – sharp and fast”: surfaces appear with a cut and their content is set in, headings slide out of an edge line by line, cards appear with a cut; pages crossfade | Motion character “Calm”: surfaces and cards lift, buttons give when pressed | Motion character “Soft”: images first, text from a short mask, pages rise |

You can change all of these later. The terms are in **Theme settings → “Product data”**; product type and table type are in the **“Mandatory information”** and **“Facts table”** blocks of the product template. The header is covered in [Header and navigation](04-header.md), cards and collections in [Collections and product cards](05-collections.md), the gallery in [Product page](06-product-page.md) and animation in [Animation](08-animation.md).

## Refill – supplements

**Home page:** hero with a portion band (“Portion 28 of 30”), “Reorder”, facts label with fill bar, a featured product as a card (pack, key figures, size, subscription or one-time purchase), comparison “Refill, don’t rebuy”, “Build a set” (one-time or on subscription), the subscription in four steps (timeline), bestsellers, a link to the quick order list and FAQ. The hero has a separate section for phones (**“Visibility”** “Mobile only (below 750 px)”).

**Product page:** product media (edge to edge on phones), title with rating stars, key figures (daily dose, supply duration, price per day), variant picker, purchase options with fill bar, price, buy buttons. After that, only rows: stock status with delivery date, free shipping progress, pickup availability, “Compare”; badges and certificates; then the data sheet to open, with description (open), profile scales, supply and savings calculators, suggested use (info pop-up as a row), “Care and handling” (metafield content), mandatory information, product safety, and legal guarantee (EU). “Often bought together” comes last. See [Product page](06-product-page.md#data-sheet-below-the-buy-button). Below that, the “Facts and ingredients” section with **“Facts table”** and **“Ingredients: spotlight”**, a comparison “Capsules or powder?”, a routine, recommendations and “Recently viewed”, with no dividers between the sections.

**Mandatory information:** product type “Food supplement”. The **“Default designation”** and **“Default warnings”** apply to all products without their own metafield. Products that are not food supplements (e.g. protein bars) get the tag from **“Exclusion tag for default information”** (default `kein-nem`).

**Suggested metafields:** `custom.data_table` (facts table), `custom.other_ingredients` (ingredients), `custom.usage` (recommended use), `custom.usage_short` (its short answer, e.g. “4 capsules a day”), `custom.warnings`, `custom.certifications`.

The **Product (subscription)** template (`product.subscription`) places the purchase options directly below the price, see [Subscriptions](10-subscriptions.md).

## Mortar – spices, tea, coffee

**Home page:** product finder as the hero, “Reorder”, collection list (on phones a row to swipe, like the bestsellers), “Product of the month” with countdown, origin map, scroll story in four steps, brewing by type of tea in tabs, bestsellers (four cards), events, a quote and blog posts from the `news` blog with a newsletter signup. The origin map and the events are switched off after installing because they need your own entries, see [Product data](09-product-data.md#origin-map).

**Product page:** like Refill, without badges, free shipping progress and calculators, the product media as a slider and with margins on phones, with the info pop-up “Which bag size?” as a row below the size picker, a short benefit list, and the flavor profile open. Below the buy column are tabs for preparation (**“Usage”** block and an overview of steeping times), origin and ingredients (with the **“Facts table”**, table type “Custom columns”), followed by a routine, recommendations and “Recently viewed”.

**“Product (refill)” template** (`product.refill`): for goods sold in a tin or jar with a refill pack – the spices in the demo. Below the title is the statement “Buy the tin once. Refill it from the bag.”, the packs are shown as rows, followed by a note about the refill pack. The purchase options show no fill bar, and there are no per-cup key figures. Assign it on the product, on the right under **“Theme template”** (`refill`). Whether “One-time purchase” is preselected is controlled by the theme setting **“Preselect subscription”** for all templates together (off in new stores).

**Key figure as a scale:** In the **“Key figures”** block you can add up to two more values. A value like “3/5” is shown as a bar – useful for roast level, heat or intensity.

**Suggested metafields:** `custom.data_table` (facts table), `custom.ingredients` (ingredients), `custom.preparation` (preparation steps), `custom.country_of_origin` (origin). The tabs read their content from them; fill the fields for each product.

> The preparation steps and key values in the template are a tea example. As long as `custom.preparation` is empty for a product, this sample text is shown. Fill the metafield for each product or change the steps and key values in the block.

## Pumice – natural cosmetics and drugstore

**Home page:** hero with two routines (morning and night) you can buy directly, “Reorder” as a short hint (only when something is about to run out), shoppable image, another routine, comparison “Refill instead of buying new” with the tiers “2 pouches −5%” and “3 pouches −10%”, “Ingredients: spotlight” with profile scales, video reels, bestsellers (four cards), customer quotes in a carousel, FAQ and newsletter signup. The shoppable image and the video reels are switched off after installing until you add your own image and videos.

**Product page:** like Refill, without badges and free shipping progress, on phones the next product image peeks in at the edge, with the info pop-up “Which pack is right for me?” in the data sheet and the profile scales open. Below that is a section with directions, period after opening, the **“Facts table”** as an INCI list (table type “Composition”) and collapsible details, followed by a routine, recommendations and “Recently viewed”.

**Mandatory information:** product type “Cosmetics”: “Ingredients (INCI)”, “How to use”, “Responsible person” and “Period after opening” from `custom.pao` (e.g. “12 M”).

**Suggested metafields:** `custom.inci` (INCI list), `custom.usage` (how to use), `custom.pao`, `custom.key_ingredients`.

> The discount tiers and figures on the home page are an example. Set up matching discounts in Shopify or replace the values with your own.

## Common to all styles

- **Collections and products** are not preselected in the Mortar and Pumice templates: the collection list shows all collections with products, and the product finder and sampler link to “All products” until you choose your own collections.
- **Menus**: Mortar and Pumice use “Main menu” and “Footer menu”, which exist in every store.
- **Logo lists** intentionally ship without sample logos: made-up press mentions would be misleading.
- **Rating stars** and **“Often bought together”** (source “Automatic”) are in every product template; without a reviews app or recommendations they stay hidden.
- The **Follow on Shop** button is off in every style.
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
