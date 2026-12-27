# Product page

The product page is the **“Product”** section in the `product` template (plus `product.subscription` and `product.bundle`). Every part is its own block that you can move, hide or delete. When you add a block, the picker lists the matching blocks first; everything else is under **“Show all”**.

Product blocks always show the product of the page. To show a different product on any page, use **“Featured product”** (below).

## How the template is set up

This is the `product` template in the Refill style (top to bottom in the buy column):

| Block | In short | More |
|---|---|---|
| Product media | Gallery on the left | [Gallery](#product-media) |
| Product title with label line (product type · rating) | Top of the buy column | [below](#title-and-price) |
| Key figures | Serving, supply duration, price per day | [Product data](09-product-data.md) |
| Linked products | other varieties as separate products; invisible as long as the metafield is empty | [below](#linked-products-varieties-as-separate-products) |
| Variant picker, Purchase options with fill bar, Price (notes only), Buy buttons | Choosing and buying | [below](#variant-picker), [Subscriptions](10-subscriptions.md) |
| Delivery date with stock status, Free shipping progress, Pickup availability, Compare | Delivery, as one list | [below](#delivery-date) |
| Badges and certificates | Trust | [Product data](09-product-data.md#trust-badges-and-lab-report) |
| Product description (open), Profile scales, supply and savings calculator, info pop-up “Suggested use”, Metafield content, Mandatory information, Product safety, Legal guarantee (EU) | Data sheet: rows that open | [below](#data-sheet-below-the-buy-button) |
| Often bought together | Add-ons (“Goes well with”) | [below](#often-bought-together) |
| Sticky buy bar | At the bottom of the screen on phones from the start | [below](#sticky-buy-bar) |

The order follows the “Label” style: on phones the title, key figures, pack size, purchase option with fill bar and the buy button sit right below the gallery; usage, trust and the collapsible details follow. On desktop the gallery is on the left (slightly wider, it stays in place while scrolling), the buy column on the right. You change both on the **“Product”** section: **“Image / content split”** (“Default”, about 52 / 48, or 50 / 50, 60 / 40, 40 / 60, 67 / 33, 33 / 67) and **“Media position”** (“Left”, the default, or “Right” – the chosen split stays with the media). Both apply once gallery and buy area sit side by side (from tablet width up); on phones the gallery stays on top.

Below follow the “Facts table and ingredients” and “Routine with products” sections, product recommendations and “Recently viewed”. Like every section, “Product recommendations” has “Color scheme” (default “Card stock”, scheme 2: a calm surface that sets the recommendations apart from the buy area), “Spacing above and below”, “Width” and “Line above section”. “Product recommendations” and “Recently viewed” also have **“Layout on phones”** (“Grid” or “Swipe row”) and **“Card detail”**, see [Collections](05-collections.md#product-cards). The headings of “Product recommendations” and “Recently viewed” are large section titles; for “Recently viewed”, choose “Card stock” in the color scheme of the section the block sits in. Mortar and Pumice add an info pop-up and a different gallery, see [Theme styles](02-presets.md).

### Data sheet below the buy button

In the templates, only rows follow the buy button. Your customers find every detail in the same place:

1. **Delivery:** stock status with delivery date, shipping costs, pickup, “Compare”.
2. **Badges** as small tags.
3. **Collapsibles:** description (open), calculators, usage, mandatory information, product safety, legal guarantee.

These blocks have settings for it:

| Block | Setting | Effect |
|---|---|---|
| Supply calculator, Savings calculator, Profile scales | **“Collapsible”**, “Open by default” | The block becomes a row in the list of collapsibles. |
| Info pop-up | **“Style” “Row”** with **“Short answer”** and **“Collapsible”** | see [Info pop-up](#info-pop-up-size-chart-and-dosage-table) |
| Legal guarantee (EU) | **“Style” “Row”** | last row with an arrow; the window stays the same |

Blocks placed directly below each other share their lines and read as one list, even if they differ. The heavy line sits only above the first collapsible. Another block in between (such as “Badges and certificates”) separates the lists. Rows your customers have opened stay open when they change size or purchase option.

Gallery and buying column sit side by side from tablet width (windows from about 765 px, including tablets in portrait), and stack on phones.

## Product media

**“Product media”** block → **“Layout on large screens”**:

| Layout | From tablet width up |
|---|---|
| “Grid” (default) | First image large, then two columns; a leftover last image takes the full width |
| “Stacked” | All images full width, one below the other |
| “Even grid (2 columns)” | Equal-size images in two columns |
| “Mosaic (one large, two small)” | Alternates one large and two small images |
| “Slider” | One image at a time, arrows in the free corner at the bottom right, arrow keys |

With **Slider**, two more settings appear: **“Thumbnails”** (“Below”, “Above”, “Left”, “Right” or “None (dots or counter)”) and – only with “None” – **“Show position as”** (“Counter (1 / 4)” or “Dots”). Thumbnails on the left or right move below the image on phones. If a product has only one image, there are no thumbnails.

**“Aspect ratio”**: 1 : 1 or 4 : 5. For the “Label” style we recommend 1 : 1: title and key figures then still fit on the first phone screen. On phones the gallery is always a swipeable strip with a counter (“1 / 5” bottom right) or thumbnails. Products sit at the bottom of the image area; thumbnails have a thin border, the current one a border twice as strong.

**“Layout on phones”** sets how the swipeable strip looks:

| Option | Appearance |
|---|---|
| “One image with margins” (default) | One image at a time, with the page margin on both sides |
| “Next image peeks in” | The image is slightly narrower and the next one already starts at the right edge of the screen, so shoppers see there is more to swipe. From two images; a single one keeps the full width |
| “Edge to edge” | The image fills the full width and starts right below the header, with the badge at the bottom left. If the section with the breadcrumbs sits directly above, the back arrow moves into the top corner of the image |

“Edge to edge” applies when the product media is the first block in the “Product” section. The setting changes nothing on wide screens.

**Landscape photos** (from 1.2 : 1) fill their tile to the edge instead of standing between two empty strips. Packs always stay whole: with Theme settings → “Product data” → **“Image fit”** › “Show whole image”, this doesn't apply to the first image, images of a variant and freely cropped PNG files. The focal point set in Shopify (Content → Files) decides which part is visible; full screen shows the whole photo.

**Videos, YouTube/Vimeo and 3D models** live in the same gallery. They first show their whole cover image, with a button in the free corner at the bottom right; a click anywhere on the image starts them. YouTube and Vimeo only load then, and no data goes to the provider before that. Phones with AR show “View in your space”.

### Variant image

If a variant has its own image (Admin → Product → Variant → Image), the gallery shows it when that variant is selected:

- **Grid, Stacked, Mosaic:** the selected variant's image moves to the first position and the others follow in their usual order. This also works when someone opens a variant link.
- **Slider:** the slider moves to the variant image.

The page itself doesn't scroll – shoppers stay where they made their choice.

### Full screen

**“Full screen on image click”** (on by default): clicking an image makes it grow to fill the screen while the product info slides aside (downwards on phones).

- Browse: swipe, arrows or arrow keys; a counter shows “2 / 4”.
- Zoom: the magnifier button, a mouse click or a double tap; the zoomed area follows the mouse or finger.
- Close: ×, Escape, scrolling with a mouse wheel or trackpad, or a vertical drag on phones.

Full screen loads images at the resolution the screen needs. With reduced motion it opens without animation. When the setting is off, images aren't clickable.

## Title and price

**“Product title”**: **“Show label line”** with **“Label line position”** (above or below the title), **“Label line text”** (“Brand” or “Product type”) and **“Link brand”** (to a page with all of that brand's products). **“Show rating in the label line”** puts stars and number on the same line (“Plant extracts · ★ 4.5 (73)”); it is on in the templates, which no longer use a separate “Rating stars” block. The title uses the heading font, 44 px on phones. **“Show subtitle”** appears once **“Metafield: subtitle”** is set under Theme settings → “Product data”.

**“Price”**: **“Show notes only for subscription products”** (on in the templates): when the selected variant offers a subscription, the price appears in every purchase option row and in the buy button, and the block only shows the tax and shipping note. Products without a subscription show the price large in the heading font. Plus **“Show tax and shipping note”**, **“Show Shop Pay Installments”** (only appears when installments are active in your store) and **“Compare-at price color”** (empty = the color scheme's secondary text).

### Rating stars

The **“Rating stars”** block shows stars, the average and the number of reviews – without loading a reviews app's script.

**Requirement:** a reviews app that fills Shopify's standard review metafields (e.g. Judge.me, Loox, Yotpo, Shopify Product Reviews; check your app's help center). The fields aren't visible in the admin; the app writes them.

| Metafield | Type | Content |
|---|---|---|
| `reviews.rating` | Rating | Average with its scale, e.g. 4.6 out of 5 |
| `reviews.rating_count` | Integer | Number of reviews |

**Setup:**

1. Product page → **“Add block”** → **“Rating stars”** (category “Product: content”), drag it below the title. The templates already have it there.
2. **“Appearance”**: **“Show number (e.g. 4.6)”** and **“Show number of reviews”**.
3. Optional **“Link to reviews”** → **“Reviews section anchor”**: the ID of the area where your app shows its reviews (with or without `#`). The stars then jump there.
4. On product cards: Theme settings → “Product data” → “Product cards” → **“Rating stars”**.

Without reviews (or with 0 reviews) the block stays hidden; the editor shows a hint. Screen readers hear “4.6 out of 5 stars, 128 reviews”. The values also feed the structured data.

## Variant picker

**“Variant picker”** block:

| Setting | Effect |
|---|---|
| “Style” | “Tiles”, “Rows” or “Images (variant images)” – image tiles for options whose variants have their own images; four images per row on phones. |
| “Size” | Small, medium, large (the tap target is always at least 44 px). |
| “Tiles without border” | A filled area instead of an outline; not with “Rows”. |
| “Show swatch only” | Just the swatch; the name shows on hover and above the picker. Only visible when “Show color swatches” is on in theme settings. |
| “Show prices” | Only with “Images (variant images)”: large images side by side, each with price, unit price and number of servings; the lowest unit price is highlighted. On very narrow phones the tiles stack. Off by default. |

With **“Rows”**, each pack size shows how long it lasts (“lasts 100 days”), what one day costs and a bar in proportion to the largest pack. The theme calculates with the serving data of the product and counts as set in **“Count reach in”**; with a subscription selected, its price applies. Supply, price per day and the prices in the tiles appear for products with exactly one option. Without serving data, or if all sizes last equally long, the rows stay without these details.

**Swatches** come from Shopify: give the product a category with an attribute such as “Color” and connect the option to that category metafield; each value then gets a color or an image.

Pack sizes appear as fields of equal width (two per row on phones), the selected one in ink; swatches are 36 px and square. Purchase options (subscription or one-time purchase as tabs or rows, with fill bar) are covered in [Subscriptions](10-subscriptions.md#2-purchase-options-on-the-product-page).

**Buy button:** quantity on the left with its supply below (“90 days” or “100 cups”; it follows the quantity and is left out without serving data), button on the right with the price of the selected purchase option (“Add to cart · €19.90”, with a subscription “Add subscription to cart · €17.91”); from two items on it shows the total, including volume prices from your B2B catalog; in narrow columns the price is below the text, on very narrow phones the button is below the quantity. Dynamic checkout buttons follow below at full width. What sold-out variants show there is covered in [Sold-out variants](#sold-out-variants-substitute-and-back-in-stock-request). If stock is below the minimum quantity (B2B), the disabled button says “Unavailable” and the reason is shown below. The stock level is a line in the data font below the buttons. In the **“Buy buttons”** block you set quantity, dynamic checkout buttons, stock status (**“Low stock below”**), **“Offer a substitute when sold out”** and **“Show back-in-stock request”**. The metafield for the pre-order date is under Theme settings → “Product data” → **“Metafield: expected ship date (pre-order)”**.

**Buying without a connection:** if the internet drops (in a basement, on a train), a purchase is not lost. The button then says “Waiting for a connection”, and below it you see which product is waiting, with “Cancel”. Once the connection is back, the theme adds it to the cart on its own, exactly once. Choosing another size, purchase option or quantity withdraws the waiting purchase, and so does leaving the page. This works on the product page, on product cards and in the quick view; there is nothing to set up. A whole bundle, a routine and the quick order list still show a message.

## Sold-out variants: substitute and back-in-stock request

If the selected variant is sold out, a card takes the place of the buy button: what is sold out, what is available instead and, below that, the “Notify me” field. Purchase options, quantity, delivery date and free shipping progress are left out as long as this variant is selected. You switch the substitute and the request on or off in the **“Buy buttons”** block.

**“Offer a substitute when sold out”** (on by default): the theme searches in this order and shows the first match with image, supply, price and its own button (“Add 2 × 200 g to cart”):

1. **The same amount in smaller packs** of the same product, four at most. This uses the unit price of the variants (in the admin on the variant under “Price”); without it, the serving data of each variant counts.
2. **The same size in another variety:** another variant of the product or [linked products](#linked-products-varieties-as-separate-products), up to two of them.
3. **The same key ingredient:** a product of the same product type from the product's collections whose `custom.key_ingredients` metafield has the same entry in first place, see [Product data](09-product-data.md).

Only what is really available is suggested: enough stock, matching minimum and maximum quantities, no pre-orders. The price is shown as it is, even if it is higher than that of the sold-out pack. If the theme finds nothing, only “Notify me” appears. The sticky buy bar offers the same substitute.

**“Show back-in-stock request”:** a field for the email address. After sending, the pack appears faded in its gap with “We’ll let you know.” next to it and the substitute below. The request reaches you through the contact form, see [FAQ](15-faq.md#back-in-stock-requests-where-do-they-arrive). The text promises exactly one email: send it once the product is back. If an app sends these emails, turn the field off and use its block instead.

If there is neither a substitute nor a request field, the disabled “Sold out” button appears. You can adapt the sentences on the card to your range (such as “in smaller bags”, “in another scent”): Online Store → Themes → … → **Edit default theme content**, then search for the sentence. The “Featured product” block always shows the substitute.

## Linked products (varieties as separate products)

Many stores list every variety (scent, flavor, color) as its own product: it then has its own images, its own reviews and its own search result. The **“Linked products”** block brings the varieties back together. It looks like the variant picker, but a click opens the product page of the variety.

1. Create the metafield and connect the products, see [Product data](09-product-data.md#setting-up-linked-products).
2. In the included product templates, the block is already above the variant picker. As long as the metafield is empty, it is invisible in the store; the editor shows what is missing. In your own templates: **“Add block”** → **“Linked products”** (category “Product: buying”).

| Setting | Effect |
|---|---|
| “Heading” | e.g. “Scent” or “Flavor”. Empty: “Variety” in the language of the page. |
| “Style” | “Tiles” (name with the swatch in front), “Color swatches” (color only, the name appears above), “Color cards” (large color areas with the name below, a check mark on the variety of the page; if one of the products has no swatch, tiles appear) or “Images (product images)”. |
| “Size”, “Tiles without border” | as in the variant picker. |

- The variety of the page is highlighted; sold-out varieties are struck through and stay clickable.
- Each variety is a normal link: it works without JavaScript, and search engines find all varieties. The page opens with the first available variant; a selected pack size is not carried over.
- The order is the same on every page if the metafield names the same list or the same collection everywhere.
- On product cards, the theme setting **“Show linked products on cards”** shows them, see [Collections and product cards](05-collections.md#linked-products-on-cards).
- With Shopify Plus and combined listings you do not need the block: the variant picker then leads to the connected products on its own.

## Delivery date

The **“Delivery date”** block is the first row of the delivery list: “Delivery” on the left, “with you by Wed, Nov 25” on the right, with “if you order by 2 pm” below it on shipping days before the cut-off. The browser calculates the date in your store's time zone.

**“Show stock status”** replaces “Delivery” on the left with the stock (“In stock”, “Only 3 left”), so both share one row. Then turn off “Show stock status” in the “Buy buttons” block, otherwise it appears twice. **“Low stock below”** sets when the number of items is shown.

| Group | Setting | Meaning |
|---|---|---|
| “Shipping” | “Order cut-off for same-day dispatch (hour)” | Orders placed before this hour ship today. |
| | “Processing time (business days)” | Business days until dispatch. |
| “Delivery” | “Transit time minimum / maximum (business days)” | Delivery time; different values show a range. |
| | “Deliver on Saturdays” | Saturday counts as a delivery day. |
| | “Days without dispatch or delivery” | Holidays, one date per line (`YYYY-MM-DD`). Update them every year. |
| “Data source” | “Metafield: product delivery time” | Replaces the transit time for individual products. |

**Delivery time per product:** create the product metafield `custom.delivery_days` (single line text) and enter business days, e.g. `3` or `3-5`.

More blocks follow right below as rows:

- **“Free shipping progress”:** a bar up to the threshold from Theme settings → “Cart”. On product pages, the selected pack already counts (“This pack · €30.10 to free shipping”), with size, purchase option and quantity. What is already in the cart appears as its own part in front. On other pages it shows the cart only. If the variant is sold out, the row is left out.
- **“Pickup availability”:** a single location sits in the row with its pickup time. From two locations, the row shows their number and opens the list with times and addresses.
- **“Compare”:** the checkbox for the product comparison.

The line uses the data font and has no icon. It is hidden for sold-out variants and pre-orders. Without JavaScript it reads “Delivery: 1–2 business days after dispatch”. The fill bar in the purchase options uses the same date for “With you”, see [Subscriptions](10-subscriptions.md#4-delivery-timeline).

## Sticky buy bar

The **“Sticky buy bar”** block sits at the bottom of the screen on phones from the start. When the actual buy button comes into view, the bar makes way, and afterwards it is back. On the left it shows the purchase option (variant and subscription plan, or “One-time purchase”) and the price, on the right the button. If the variant is sold out, it names the [substitute](#sold-out-variants-substitute-and-back-in-stock-request) (“Instead: 2 × 200 g”); without one, the button leads to “Notify me”. It keeps clear of the iPhone home indicator. If the page has a quick order list, the buy bar disappears while the list's own bar is visible. **“Also on large screens”** shows it on desktop too, there from the first scroll and with variant image, product name, purchase option, price and unit price. Without JavaScript it stays hidden.

## Often bought together

The **“Often bought together”** block (category “Product: buying”) shows the product on the page with up to three add-ons. **“Display”** “Shelf” stands the packs next to each other on a board, with a checkbox in the corner and a plus sign between them; name, size and price are below. In the “Rows” display, each row has a square checkbox (filled when selected), image and title (both linked), below it the variants as buttons in one row (a dropdown from three options, the variant name when there is no choice) and below that price and unit price – all rows the same height as in [Build a set](07-cart-and-checkout.md#build-a-set). The total stands large in a cell in the lead color (on a product page with purchase options on card stock, see below) – next to the list when there is room, otherwise below it – together with **“Add all”** or **“Add selected”**. On the “Label” color scheme (scheme 5) the cell is white. One click adds everything in a single step and opens the cart. Products sold only as a subscription state below the price which subscription goes into the cart. A pre-order is shown there too. With a minimum quantity (B2B) the price names it (“6 × €9.90”), the button adds that quantity and the total includes it.

| Setting | Effect |
|---|---|
| “Heading” | Default “Frequently bought together”. |
| “Display” | “Rows” (default) or “Shelf” (packs next to each other, variants as a dropdown). |
| “Offer text” | E.g. “Save 10% when bought together” – only if you've set up the discount (see below). |
| “Source” | “Automatic (Shopify recommendations)”, “Fixed selection” or “Product list metafield”. |
| “Fixed selection” | Up to three products; with “Automatic” they fill any empty slots. |
| “Metafield” | Only with “Product list metafield”, format `namespace.key`; prefilled with Shopify's complementary products metafield. |
| “Number of add-ons” | 1–3, default 2. |
| “Preselect add-ons” | Checkboxes start ticked. |

**Where add-ons come from:**

- **Automatic:** first the **complementary products** you maintain in the **Search & Discovery** app (app → Product recommendations → choose a product → add complementary products), otherwise Shopify's related products.
- **Product list metafield:** add-ons per product, e.g. a metafield `custom.bought_together` of type **Product, list of values**.

The page's product follows the selected variant and purchase option (one-time or subscription). Add-ons with several variants get one row per option with a pencil, as on product cards; subscription-only products with several plans also get a “Purchase option” row. **Quick view** uses the same rows to choose variants. If the page's variant is sold out or no source finds anything, the block hides.

**Discounts:** the theme never changes prices. For a bundle offer, create an automatic discount under **Discounts** (e.g. “Buy X get Y” or an amount off from two items) and describe it in “Offer text”. Shopify applies the discount in the cart.

## Routine with products

The **“Routine with products”** block (category “Products and collections”) shows steps with linked products and adds them all to the cart with one click – e.g. a morning and evening routine, a tea ritual or a skincare routine. It works on any page, including the product page (in the styles as its own section below the facts table).

Each **“Step”** has **“Time”** (a short label like “Morning” or “Step 1”), **“Heading”**, **“Text”** and optionally a **“Product”**. With a product, a product row appears with image, title (link to the product page), price and – with several available variants – a compact picker.

| Setting | Effect |
|---|---|
| “Heading”, “Introduction” | Top of the block; both optional. |
| “Layout” | “Stacked” (default, numbered list with the card on the right from 600 px width) or “Side by side”: columns from 600 px, each step starts with a large product image with the number in its free corner, followed by text, name, price and picker. Narrower, the steps are stacked with the image to the left of the text. The theme setting “Product cards” → “Image fit” applies here too: with “Show whole image” a cut-out pack stands on the bottom edge of the field, with “Fill frame” the photo fills it. |
| “Layout”: “Tiles with large image” | From 600 px width, one tile per step with a large image, name, variant, uses per pack, price, price per use and unit price; narrower, a list of rows (image left, price right), with the variant when it can’t be chosen. Uses and price per use only appear when [servings per pack](09-product-data.md) are maintained. “Tile background” gives the tiles a surface. |
| “Variants selectable” | Off: each step shows its first available variant as text; that variant goes into the cart. |
| “Button label”, “Show total in the button” | Your own text instead of “Add all to cart”; the total sits in the button (“… · €32.80”) instead of on its own line. |
| “Show cheapest pack per use” | One line under the button when another variant of a step costs less per use, e.g. the refill pouch. The theme calculates it from price and uses per pack; without a cheaper variant nothing appears. |
| Step → “Image” | Replaces the product image in the step, e.g. a cut-out pack shot (PNG with transparent background) for the tiles. |
| “Number the steps” | “01”, “02” … large in the heading font, to the left of the step (side by side: above it). |
| “Show “Add all to cart”” | Total price and button below the steps. |
| “Button style”, “Button size” | Primary by default (since November 30, 2026; secondary before). The included templates set the style themselves. |

**How “Add all to cart” behaves:**

- Adds all **available** products of the steps to the cart in one go (selected variant, one item or the minimum from the B2B catalog); the cart then opens like any other add to cart.
- **Sold-out** products show “Sold out” in their step and are skipped; below the button it says “One sold-out product is skipped.”
- If one product can’t be added (e.g. because its stock has run out in the meantime), the others still go in and the message names what is missing (“Not added: …”).
- Products with a subscription option are added as a one-time purchase, subscription-only products with their first plan; its name is shown below the price.
- Without JavaScript the steps keep their links to the products; total price and button are hidden.

The theme does not grant a routine discount. To offer one, create an automatic discount under **Discounts** (e.g. from three products of a collection) and mention it in the introduction. Write steps factually (amount, order, timing), without efficacy claims.

## Info pop-up: size chart and dosage table

A link, a button or a row opens a window with extra information – a size chart, a dosage or feeding table, or a grind-size guide. The picker (category “Collapsibles and tabs”) has four versions: **“Info pop-up”**, **“Info pop-up: table”**, **“Info pop-up: dosage table”** and **“Info pop-up: size chart”**.

| Setting | Effect |
|---|---|
| “Type” | “General”, “Dosage table” or “Size chart” – sets the label and icon while “Label” is empty. |
| “Label”, “Window heading” | Link text and heading in the window (empty = label). |
| “Style” | “Text link”, “Button” or “Row”; “Show icon”. |
| “Short answer” | Only with “Row”: the answer on the right, e.g. “100 g makes about 50 cups”. The whole row opens the window. Without window content it is plain text. If the content itself is one short sentence (up to 48 characters) and the short answer is empty, the sentence appears as the answer. For a different answer per product, connect the field to a metafield, e.g. `custom.usage_short` (single line text) with “4 capsules a day”. |
| “Collapsible” | Only with “Row”: the content opens inside the row instead of a window; the row then joins the collapsibles above and below it. |
| “Source” | “Text”, “Page” or “Product metafield”. |
| “Text” | Only with source “Text”: formatted text without tables. |
| “Page” | A Shopify page whose content appears in the window. |
| “Metafield”, “Metaobject field” | Only with source “Product metafield”; metafield in the format `namespace.key`. |

**One size chart for all products (page):**

1. Admin → **Online Store → Pages → Add page**, e.g. “Size chart”. Build the table in the page editor (table icon in the toolbar).
2. Product page → **“Add block”** → **“Info pop-up: size chart”** → **“Page”**: select that page.

**A table per product (metafield):** choose **“Product metafield”** as the source and enter the key. Supported types are rich text, single- and multi-line text, page reference, file (image) and metaobject reference – for metaobjects the block reads the field named in **“Metaobject field”** (default `content`).

Without content the block stays hidden. The window closes with ×, Escape or a click outside; without JavaScript the content expands in place.

## Benefit list (USPs)

**“Benefit list (USPs)”** block – short points such as “Ships within 24 hours” or “Lab tested”, e.g. below the buy buttons. **“Layout”**: “Stacked” or “Side by side”. Side by side, **“Columns on large screens”** sets the number of columns: “Automatic” (as many as fit), 2 or 3 – one column on phones. **“Center icon and text”** puts the icon above the text, both centered.

- **Same for every product:** “Benefit” child blocks with **“Text”** and **“Icon”**.
- **Per product:** metafield `custom.usps` (list of single line texts or multi-line text, one line per benefit). When it's filled, it replaces the child blocks, and the **“Icon”** setting under “Data source” applies to all its entries.

## Metafield content

For any product detail without its own block – care, material, dimensions, origin. **“Metafield content”** block:

1. Enter a **“Heading”**, e.g. “Care and handling”.
2. **“Metafield”**: enter the key, e.g. `custom.care`.
3. **“Display”** (appears once a metafield is entered): “Automatic”, “Text”, “List” (one line per item) or “Table” (rows as `Label: value` or JSON).
4. **“Text (if the metafield is empty)”**: fallback for products without a value. It applies to every product using this template.
5. **“Collapsible”** (on by default) and **“Open by default”** (only with a heading).

**Short values** (a word or a number, up to 24 characters) appear large in the same row as the heading, with nothing to open, e.g. “Period after opening · 12 months”. With “Collapsible” the row joins the collapsibles; without it, it stands on its own.

Without a value and without fallback text, the block hides. It also works inside a tab.

## Facts table: rolling numbers

In the **“Facts table”** block, **“Roll in numbers when first visible”** is on by default: when someone scrolls to the table, the values roll once like a counter to their real figure. Units and separators stay in place, and the table doesn't change size. No animation if the table is already visible on load, with reduced motion or without JavaScript; screen readers always read the real number. How to fill the table is in [Product data](09-product-data.md#setting-up-the-facts-table).

## Breadcrumbs

The **“Breadcrumbs”** block above the product: Home › Collection › Product. The theme picks the collection like this:

1. Product metafield **“Metafield: parent collection”** (default `custom.breadcrumb_collection`, type Collection),
2. otherwise the collection the shopper came from (address `/collections/…/products/…` or, with **“Use last visited
   collection”**, on by default, the last visited one),
3. otherwise the product's collection with the alphabetically first handle – first among those with a collection image;
   “frontpage” and “all” don't count. This shows the same collection in every language, and promotions without an
   image (“Sale”) move back.

Search engines always see option 1, the collection from the address or option 3. To show a specific collection, set
the metafield.

**On phones** a single step back replaces the full path: an arrow with the name of the level above – the collection on the
product page, the blog on a blog post, otherwise the home page. On blog posts the blog name in the line above the title is
left out in return. The structured data still lists the full path. If the [product media](#product-media) runs edge to edge, only the
arrow shows in its corner; screen readers read “Back to …” with the name of the level.

## Featured product

The **“Featured product”** block and section template show any product on any page, with gallery (including video and 3D), title, price, variant picker, purchase options and buy buttons just like the product page.

1. Choose a **“Product”**. Without one, the editor shows a prompt.
2. Under **“Content”**, switch parts on or off: **“Show gallery”** (with **“Layout on large screens”** – “Slider” with thumbnails, the default, or “Grid” –, **“Image / content split”**, **“Media position”** (“Left” or “Right”) and **“Aspect ratio”**), **“Show title”** (with **“Show label line”**), **“Show price”**, **“Show linked products”** (off by default), **“Show variant picker”** (with **“Style”**), **“Show purchase options”** (with **“Style”**: “Rows” or “Tabs”), **“Show buy buttons”** (with **“Show quantity”** and **“Show dynamic checkout buttons”**) and **“Show “View details” link”**.

**“Style” “Card”** fits everything on one screen, for example on the home page: the pack in large on its own area on the left; title, key figures, size, subscription or one-time purchase on the right, and the buy button across the full width at the bottom. Customers choose the delivery interval in a dropdown; for the one-time purchase, a higher compare-at price appears below as “instead of €39.80”. The same conditions as for “Tabs” apply (one plan group with up to four intervals), otherwise the plans are listed one by one. Gallery, quantity, dynamic checkout buttons and the supply calculator are left out, and their settings are hidden. Cut-out images (PNG or WebP) stand on the floor of the card; JPEG photos fill the area, and so do all images when **“Image fit”** (theme settings → “Product data”) is set to “Fill frame (crop)”. The default is “Detailed”.

Add your own text or badges as further blocks next to it in the same section; inside the block, only app blocks are possible.

## Product page metafields

| Metafield | Type | Used for |
|---|---|---|
| `reviews.rating`, `reviews.rating_count` | Rating, integer | Rating stars (filled by your reviews app) |
| `custom.delivery_days` | Single line text, e.g. `3` or `3-5` | Delivery time per product in “Delivery date” |
| `custom.usps` | List of single line texts or multi-line text | Benefit list per product |
| `custom.breadcrumb_collection` | Collection | Parent collection in the breadcrumbs |
| `custom.siblings`, `custom.sibling_name`, `custom.sibling_swatch` | Product (list) or collection; single line text; color or file | “Linked products” block and product cards, see [Product data](09-product-data.md#setting-up-linked-products) |
| `shopify--discovery--product_recommendation.complementary_products` | Product (list) | Complementary products from Search & Discovery |
| your own key, e.g. `custom.bought_together` | Product (list) | “Often bought together” with source “Product list metafield” |
| your own key, e.g. `custom.care`, `custom.size_chart` | Rich text, text, page, file or metaobject | “Metafield content”, “Info pop-up” |

All metafields for key figures, facts table, ingredients and badges are in [Product data](09-product-data.md); mandatory information is in [Mandatory information](11-compliance.md).

### One lead-color surface per screen

On a product page with purchase options, the lead color belongs to the selected purchase option (and the data table). The price per unit of the key figures, the result of the supply and savings calculators and the “Often bought together” total sit on card stock with ink there, so the eye has one anchor. Without purchase options (a product without subscription) they keep the lead color. There is no setting for this.
