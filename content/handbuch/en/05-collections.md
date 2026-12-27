# Collections and product cards

Product cards appear wherever products sit in a grid: collections, search, “Products from collection”, recommendations and “Recently viewed”. You set their look once, centrally. The collection page itself is built from the **“Collection: header”**, **“Subcollections”** and **“Collection: product list”** blocks.

## Product cards

**Theme settings → “Product data” → “Product cards”** – applies to every grid in your store:

**Card layout (“Etikett” style):** The card has a 1 px ink border. At the top the image sits on the media surface of the color scheme (aspect ratio 20 : 21, i.e. 1 : 1.05; cut-out packs stand at the bottom), with a [badge](#badges) such as “Sale” in the top-left corner if the product has one. Below come the name (always in full; the cards in a row stay aligned even if one name is longer), the “Compare” checkbox, the supply bar and the rating stars. Directly above the price there are up to three matching lines, name on the left, number on the right: the **size** (as a selector; as plain text if there is only one version), the **price per day** or serving, and the **subscription savings**. At the very bottom is the **foot**: the price large in the heading font (a compare-at price small above it, the unit price below) and “Add to cart +” on the right. The whole foot is the button – clicking the price also adds to the cart or opens the selection; on hover it fills with the lead color. With the keyboard it is a single tab stop. If price and label don't fit side by side (two columns on a phone, long labels), the label moves below, aligned right. The style switch **“Cards” → “Tile”** (Theme settings → “Style”) removes the border and rounds only the image.

The card shows the price per day for products with several pack sizes too: it applies to the cheapest variant (its price shows as “From …” in the foot), using that variant's servings; if the servings are only stored on the product, only when the cheapest variant is the first one (that's how the import stores product-level servings).

**Supply bar:** Below the title, every card shows how long a pack lasts (“Lasts · 30 days”) with a short bar (full from 100 days). The number comes from the servings of the variant or product (Theme settings › Product data). Per list, only **“Card detail”** → “Minimal” hides it (see below). The key-figures line with serving and servings is off by default and can be turned on in the theme settings (see below). With **“Count reach in: Servings”** (Theme settings › Product data) the bar shows the servings per pack, e.g. “Makes · 50 cups”, full from 100 servings (with one serving a day the same fill as in days), see [Product data](09-product-data.md#supply-in-servings-instead-of-days).


| Setting | Effect | Default |
|---|---|---|
| “Rating stars” | Stars and number of reviews below the title, see [Product page](06-product-page.md#rating-stars). | on |
| “Show color swatches” | Swatches on cards, in the variant picker and in filters. | on |
| “Show linked products on cards” | Varieties that are separate products (scent, flavor) as swatches below the title, see [Linked products on cards](#linked-products-on-cards). | off (Pumice style: on) |
| “Second image on hover” | With a mouse, the card crossfades to the second product image (only for products with at least two images). | off |
| “Second image on phones by swiping” | Swiping on the card image shows the second product image; two dots point to it. A tap still opens the product. Not in rows that scroll sideways. Needs “Second image on hover”. | off (Mortar style: on) |
| “Image motion on hover” | “No motion”, “Subtle zoom” or “Zoom that follows the mouse”. | Zoom that follows the mouse |
| “Underline title on hover” | Underlines the product title as soon as the mouse is over the card. | on |
| “Title color on hover” | “Accent”, “Text” (no color change) or “Secondary text” from the card's color scheme, or a brand color. | Accent |
| **Buying from product cards** | | |
| “Choose variants on the card” | Pick flavor, color or pack size right on the card. Off: compact cards, “Add to cart” opens a selection dialog (see [Compact cards](#compact-cards-without-variant-selection)). | on |
| “Quick add on product cards” | “Add to cart” or “Choose options” button on the card; sold-out products show a grey, disabled “Sold out” button in the same place. If the variant can only be pre-ordered, it says “Pre-order”. | on |
| “Shorter cards on phones” | See [Shorter cards on phones](#shorter-cards-on-phones). | off (Mortar style: on) |
| “Preferred option for cards”, “Pack size options” | Order and display of the option rows, see below. | – |

Custom badges and badge colors (see [Badges](#badges)) follow below.

**Key figures and price per day:** turn on the line with serving and servings for all lists at once: Theme settings → “Product data” → **“Show key figures (serving, servings)”** (off by default; only appears once a metafield for amount per serving or servings per pack is entered there). It applies to the collection page, “Products from collection” and search. **“Show price per day or serving”** exists in the theme settings and also as a switch in “Collection: product list” and “Products from collection”; the switch in the block only appears when the theme setting is on and the servings metafield is entered.

**Image ratio:** Theme settings → “Product data” → “Product cards” → **“Image ratio”** (20 : 21 by default, 1 : 1, 4 : 5, 9 : 16) and **“Image fit”** (“Show whole image” or “Fill frame (crop)”) apply to all lists without their own field: search, recommendations, “Recently viewed”, “Ingredient: products” and the product finder. “Collection: product list” and “Products from collection” have their own fields, which take precedence.

**Card detail:** set how much a card shows per list with **“Card detail”**:

| Value | The card shows |
|---|---|
| “As in theme settings” (default) | everything that is turned on under Theme settings → “Product data” |
| “Compact (no profile scales or ‘Compare’)” | as above, without profile scales and without the “Compare” checkbox |
| “Minimal (image, title and price only)” | additionally without supply bar, price per day, key figures, variant selection and linked products |

The unit price (e.g. “€16.86/100 g”) stays visible at every level: in the EU it is usually required wherever a price is shown for goods sold by weight, volume or length. The field is available in “Products from collection”, “Collection: product list”, “Search: results” (also for the suggestions on an empty search), “Ingredient: products”, “Recently viewed”, “Product finder” (results on the page) and in the “Product recommendations” section. **“Variant selection on the card”** stays a separate switch next to it (default: on, see [Compact cards](#compact-cards-without-variant-selection)); it does not appear with “Minimal”.

**Swipe row on phones:** “Products from collection”, “Collection list”, “Recently viewed” and “Product recommendations” have **“Layout on phones”**: “Grid” (default) or “Swipe row”. Below a window width of 750 px the cards then sit in one row you swipe sideways, with the next card peeking in; if the block sits directly in the section, the row runs to both edges of the screen. From 750 px up the grid stays. This saves height on home pages with several product rows. Cards in the swipe row are wider than in the two-column grid; “Columns on small screens” is hidden with “Swipe row”. “Recently viewed” has this setting only in the “Cards” display; the “Strip” can always be swiped on phones.

Product titles always show in full on cards, even long ones. Prices and buttons in a row stay aligned. In the cart drawer and in cart recommendations, very long titles end in “…”. Headings and titles only hyphenate a word when it doesn't fit on a line by itself.

### Image motion on hover

- **“Subtle zoom”** enlarges the image by a few percent.
- **“Zoom that follows the mouse”** zooms the same way and shifts the image a few pixels against the mouse movement – it feels three-dimensional without ever showing an edge.
- Both only work with a mouse – not on touch devices and not with reduced motion. They combine with **“Second image on hover”**: both images then zoom together.

### Title on hover

The whole card is a link. To show which card is about to open, it highlights the title as soon as the mouse is anywhere over the card – and also when someone tabs to the title with the keyboard:

- **“Underline title on hover”** turns the underline on or off.
- **“Title color on hover”** picks the color from the card's color scheme: “Accent” (the color of links and buy buttons), “Text” (color stays) or “Secondary text”. All three are easy to read in the scheme. The five brand colors are also available: if one is too weak on the card's background (below 4.5 : 1, e.g. accent 1 on the dark scheme), the card uses the scheme's text color there. There are deliberately no free colors, so the title stays readable on light and dark schemes.
- With “Text” and the underline off, the title stays calm; only the image motion (if enabled) then marks the card.

### Variants on the card

With **“Choose variants on the card”**, shoppers buy straight from the grid without opening the product page:

- Every option with several values appears as a **quiet row** above the button: the option name on the left (e.g. FLAVOR), the selected value next to it, a small edit icon (a pencil over a square) on the right.
- A click on the row shows the values below it as choices, or, with “Row in the info box” on desktop, as a strip at the bottom of the image; the product stays visible above it. The icon turns into an ×. Only one row is open at a time. After choosing, the row stays open so shoppers can compare at their leisure; it closes with the × (or Escape on the keyboard). The area behind the icon and the × follows the “Corners” setting (square, slightly rounded or round).
- Choosing updates the image (variant image), price, compare-at price and unit price. Sold-out or unavailable combinations are struck through.
- **“Add to cart”** adds exactly the chosen variant and opens the cart. If “Preselect subscription” is on and the variant offers a subscription, the subscription is added; the card then shows the subscription price (one-time price struck through), the price per day at the subscription price and the button “Subscribe”.
- Products with a single variant have no rows. If a product is only sold as a subscription, the button reads **“Choose options”** and opens quick view.

The same rows appear in **“Build a set”**, **“Often bought together”** and **quick view**. The product page keeps its own variant picker.

How to control the rows (applies to all four places):

| Setting | Meaning | Example |
|---|---|---|
| “Preferred option for cards” | Option names separated by commas. These rows come first, the others follow in product order. | `Flavor, Color, Variety` |
| “Pack size options” | The values of these options appear as text choices, even if they have swatches. All other options show the swatch next to the name if “Show color swatches” is on and the value has one. Prefilled with common names in five languages. | `Size, Pack size, Weight` |

Without JavaScript, the rows on the card are hidden and the button links to the product page.

### Shorter cards on phones

With **“Shorter cards on phones”** (Theme settings → “Product data” → “Product cards”) more products fit on one screen, and nothing goes missing:

- Pack size and price per day, serving or cup share one row: “100 g … €0.22 / cup”.
- The buy button becomes a plus next to the price. It adds the size shown above it to the cart and then shows a check mark. Screen readers still hear “Add to cart: product name”.
- Buttons that say something else (“Subscribe”, “Pre-order”, “Choose options”, “Sold out”) keep their text and their own row. The same goes for very long amounts (nine characters or more, such as “€1,194.00”).

From a window width of 750 px, nothing changes.

### Compact cards without variant selection

Where the option rows take up too much room – say, in a narrow row on the home page or in recommendations – turn off **“Variant selection on the card”** in the block (default: on). The switch is available in the same blocks as “Card detail”: “Products from collection” (also inside tabs), “Collection: product list”, “Search: results”, “Ingredient: products”, “Recently viewed”, “Product finder” (results on the page) and in the “Product recommendations” section. It only appears when “Choose variants on the card” is on in theme settings and “Card detail” is not set to “Minimal”; if it is off there, all cards behave as described here.

- The card shows no option rows and is shorter. Swatches (if “Show color swatches” is on) stay as a small preview.
- For products with several variants, **“Add to cart”** opens **quick view** as a dialog: image, price, the same option rows, subscription choice and quantity, in the order of the product page (without the facts table). On phones it slides up from the bottom as a full-width sheet; on desktop it sits in the center with the gallery on the left and the buy area on the right. Focus moves into the dialog to the first option row; Escape, the × or a click outside close it, and focus returns to the card’s button. After adding, the dialog closes and the cart opens.
- If quick view preselects a subscription (“Preselect subscription” on, or a subscription-only product), the card already shows its price (one-time price struck through, unit price and price per day or serving at the subscription price) – the same amount quick view shows next. The button still reads “Add to cart”, because it only opens quick view. With “From …” in front of the price (several sizes, “Price on the card”: lowest-priced variant), the card keeps the one-time price.
- For products with a single variant, the button adds straight to the cart.
- Without JavaScript, the button links to the product page.
- The button only appears with “Quick add on product cards”.

### Show a specific variant

Cards show the product's main image and the price set under [“Price on the card”](#price-on-the-card). A “Refills” collection then shows nothing but bottles at the bottle price. In “Collection: product list” or “Products from collection”, use **“Variant shown on the card”** to choose which variant the cards show: enter parts of the variant title or SKU, separated by commas, e.g. `Refill pouch` or `-RP`. Upper and lower case don't matter.

- The card shows the first matching variant that is available, in the product's order. Image, price (without “From”), unit price, supply bar, subscription discount, link, option rows and quick view then belong to it, and “Add to cart” adds exactly that variant.
- If all matching variants are sold out, the card shows the first of them with the “Sold out” button.
- Products without a matching variant look as before. When someone filters the list, only variants that match the filter count.
- Variant titles are translated: in multilingual stores, enter the words in every language (`Refill pouch, Nachfüllbeutel`) or part of the SKU, which is the same in every language.
- The image is the variant image in Shopify. Without one, the card keeps the product's main image.

### Linked products on cards

If you list every variety (scent, flavor, color) as its own product, the card can show the others too: **Theme settings → “Product data” → “Product cards” → “Show linked products on cards”**. A metafield says which products belong together, see [Product data](09-product-data.md#setting-up-linked-products).

- Up to four varieties appear as swatches below the title; the variety of the card has a ring around it. If there are more, “+2” follows. Without a color, the swatch shows the product image; without either, the name.
- Each swatch leads to the page of that variety. The rest of the card opens the product of the card, as always.
- The variant selection stays next to it: the variety (another product) at the top, the pack size below. Only if the product itself offers several colors with swatches do those stay instead – two rows of colors with different effects would be confusing.
- With “Card detail” → “Minimal”, the row is left out.
- With this setting, quick view shows the varieties too. There, a click switches the product in the same window.
- To keep pages fast, cards only look at the first five entries of the metafield. Put the most important varieties first. If more than five are linked, “+2” may also count products that are currently unpublished.

### Badges

**On the photo** you see what only a few products have: “Sold out”, “Sale −12%” and up to two custom badges from a `badge:…` product tag or a metafield (see [Product data](09-product-data.md#badges-on-product-cards)). **Below, with the text**, you see what many products have: the subscription discount as a row above the price (“Subscription · −10%”) and details from metafields such as “90 °C · 3 min” to the left of the price per cup. This keeps the photos clear and makes a sale stand out.

Wide cards show two badges, narrow ones (two columns on phones) the most important one: “Sold out” first, then “Sale”, then your own. Screen readers announce all of them.

**Shape:** **Theme settings → “Style” → “Photo badges”**

| Choice | Look |
|---|---|
| **“In a cutout”** (default) | The photo makes room for the badge. Without rounded corners this is a step that the card's frame follows too, with rounded corners a soft curve. |
| **“Paper tag”** | A tag with clipped corners and an eyelet in the heading font, also in a cutout (default in the “Mortar” preset) |
| **“Flush in the corner”** | A label on top of the photo, flush with the top-left corner. The right choice if there is a color gradient behind your cards: a cutout is always a single color. |

The shape also applies to the product image, the menu highlight, popup, quick view and info window (where the close button gets its own corner), the promo tile, the “Badge” and “Badges and certificates” blocks and everything that sits in a corner of an image: collection name, caption, play button of videos, carousel arrows, scroll story and video reels.

**Content and position:** **Theme settings → “Product data”**

| Setting | Effect |
|---|---|
| **“Card tag”** | “Subscription discount” or “Metafield”, for example for the brewing details of a tea |
| **“Tag position”** | “Below, with the text” (default) or “On the photo”. On the photo it is the first badge. |
| **“Also show the subscription discount above the price”** | Only with “Metafield”: shows the subscription row in addition to the metafield details. Cards become taller. |
| **“Show discount in percent on the “Sale” badge”** | “Sale −12%” instead of “Sale”. The number is rounded down, so it never promises more than the price delivers. It follows the variant chosen on the card. If the card shows the subscription price, it only says “Sale”, because the crossed-out price is then the one-time price. |
| **“Custom badge style”** | “Neutral”, “Accent color” or “Lead color” |
| **“Badges on the product image too”** | The same badges on the first image of the product page, in “Featured product” and in the quick view (on by default). They follow the selected variant; with a subscription selected, only “Sale” appears, without a number. |

If a product's subscription plans have different discounts, the card names the discount of the preselected plan – the one “Add to cart” uses; without a preselected subscription it reads “up to −15%”. In lists with the card detail “Minimal”, the subscription row and the metafield details are left out.

To give specific badges their own colors: **Theme settings → “Product data” → “Badge colors”**. Enter the badge text under **“Badge 1: text”** (e.g. `New`; case doesn't matter) and **“Background”** and **“Text color”** appear. Without a text color, the theme picks black or white, whichever reads better. You can color four badges this way.

### Price on the card

**Theme settings → “Product data” → “Price on the card”:** “Lowest-priced variant” (default) shows “From …” with the lowest price among the variants in stock, and the supply and price per unit of that variant. “Preselected variant” shows the price, supply and price per unit of the variant that is preselected on the card and that “Add to cart” adds – for tea, for example, the 100 g bag instead of the 25 g sample; “From” then only appears if that variant is the lowest-priced one. The preselected variant is the first available one in the product's order. The Refill and Mortar presets use “Preselected variant”, so the card and the shelf show the same pack. In lists that use [“Variant shown on the card”](#show-a-specific-variant), the price is that variant's price.

### Quick add on narrow cards

If “Add to cart +” does not fit on one line in narrow cards (two columns on phones), a short form is shown in languages with a long label, e.g. German “Dazu +”. Screen readers hear the short form followed by the full label and the product name, so the visible text is part of the name. Short labels such as English “Add to cart” stay as they are.

## Collection page

The `collection` template contains breadcrumbs, **“Collection: header”** (title, description and collection image – **“Image”** is set to “No image” in the included template; the block default is “Collection image (otherwise custom image)”), **“Subcollections”** and **“Collection: product list”**. On the “Collection” section itself, **“Width”** switches the grid from “Page width” (default) to “Full width”: on large screens it then uses the whole window width, and the page margin stays.

In the “Etikett” style the title is large in the heading font (on desktop, long names get smaller so they fit on about two lines; nothing is cut off), the count (“58 products”) sits next to it as a small label in the lead color, and the description is a little larger below. The included template shows the count and no image; with an image, it sits to the right of the text. Without an image in the header, the first row of cards loads immediately (**“First row images”** → “Immediately” in the product list).

### Designing the header

Block **“Collection: header”** (default as before: text left, image right):

| Setting | Effect |
|---|---|
| “Style” | **“Large”** (default) or **“Compact”**: the name on one line, the image small beside it, and a slim bar with count and sorting below. The first products are then visible without scrolling. “Image position”, “Overlay opacity”, “Height” and “Show product count” only exist with “Large”. The Mortar and Pumice demo stores use “Compact”. |
| “Show product count” | Small label “12 products” next to the title (below it when centered or right-aligned; off by default, on in the included template). |
| “Image” | “No image”, “Collection image (otherwise custom image)” (default) or “Always custom image”; **“Custom image”** is used for collections without an image. “Custom image”, “Image position” and “Overlay opacity” only appear with an image. |
| “Image position” | Right or left of the text, above the text or **“As background behind the text”**. |
| “Overlay opacity” | Background only: a layer in the color scheme’s background color between image and text, 65–95% (default 75%). From 65% on, text stays readable even on very light or dark images. |
| “Text alignment” | Left, center or right. |
| “Height” | “Fit content” (default) or Small / Medium / Large – minimum height of the image or header, based on screen height. |
| “Use own color scheme” | Header as a panel in the chosen scheme; with the background image it also sets the overlay and text color. |
| “Description on phones” | **“One line with ‘More’”** (default): long texts take one line, and a tap on “More” shows them in full. Products start higher up as a result. “Full text” shows everything, “Don’t show” hides the description on phones. Search engines and screen readers always find the full text. |

### Product list

**“Collection: product list”** block:

| Group | Settings |
|---|---|
| “Appearance” | “Columns on large screens” (2–5, default 4), “Columns on small screens” (1–2), “Image aspect ratio” (20 : 21 = 1 : 1.05 by default, 1 : 1, 4 : 5, 9 : 16), “Image fit” (“Fill frame (crop)” or “Show whole image” for cut-out products), “Card detail”, “Show price per day or serving”, “Variant selection on the card”, “Variant shown on the card” (see [Show a specific variant](#show-a-specific-variant)), “Tiles or list on phones” |
| “Filtering and sorting” | “Show filters”, “Filters on desktop”, “Show sorting”, “Default sorting” |
| “Pagination” | “Products per page”, “Pagination” |
| “End of the list” | “Close with a shelf”, “Heading”, “Page for wishes” |

Next to a filter sidebar, cards never get narrower than about 200 px; if space is tight, the grid shows one column fewer than you set. The gap between cards is 12 px on phones and 24 px from 750 px (style switch “Spacing” → “Airy”: a little more).

On phones, **“Filter”** and **“Sort by”** sit side by side in one bar, with the product count in the “Filter” field (“All 32”, or “14 of 32” with filters). Both open a sheet from the bottom. Shoppers keep them while scrolling: once the bar is out of view, “Filter” and “Sort” float along at the bottom edge and leave again at the end of the list. After a choice, the new list starts from the top. From 900 px the filters are a sidebar on the left, the count on the left and sorting on the right above the list. Filter groups open with plus/minus; each value is a row with a checkbox, selected values get the selection surface and a filled box. Active filters appear as chips with a cross above the grid.

**Tiles or list on phones:** with **“Tiles or list on phones”** (off by default), a small switch sits next to the count. As a list, each product takes one row: small image, name, size, supply, price and buy button. That helps with many products that shoppers know by name. The store remembers the choice for the visit, and with consent to preferences for the next one too. On desktop, the tiles stay.

**Filters on desktop:** with **“Bar above products”** (instead of “Column beside products”), every filter is a button in one line above the grid, next to the count and sorting, and the products use the full width. A click opens the filter's panel; a click elsewhere or Escape closes it, and only one is open at a time. Filters that don't fit on the line are behind **“All filters”**: the button opens all filters in a panel at the edge. Nothing changes on phones. The **“Search: results”** block has the same setting.

**No match:** if no product fits several filters at once, the list shows one row per filter: what would be on the shelf without it, with packs and count. Tapping a row removes that filter, so shoppers see right away which one was in the way. This also works in search and needs no setting. The packs arrive a moment after the text, because the store checks once per filter.

**Filters** are set up in the **Search & Discovery** app (availability, price, product type, options, metafields). Color values with swatches appear as swatches.

### Default sorting

Shopify sorts a collection the way it's set in the admin (Products → Collection → **Sort**). That's the fastest option. If you want collections to open with a different order without changing each one, pick a **“Default sorting”** in the block, such as “Best selling” or “Date, new to old”. If it differs, the theme redirects to the sorted address right away when the collection opens (one extra page request). “As set in the collection” turns this off. The default also applies when “Show sorting” is off.

**Recommended: set the sorting on the collection in the admin**, not in the block. The redirect is a stopgap: it costs loading time, and Shopify's robots.txt blocks sorted addresses (`/collections/…?sort_by=…`) for search engines – the collection can drop out of search results. In the theme editor the theme doesn't redirect; the preview shows the collection's own sorting.

### Page numbers, “Load more” or infinite scroll

**“Pagination”**:

| Value | Behavior |
|---|---|
| “Page numbers” | Classic pages 1, 2, 3 … |
| ““Load more” button” | Adds the next page to the list. |
| “Automatically on scroll” | Loads the next page just before the shopper reaches the end of the list. After five pages the “Load more” button returns so the footer stays reachable. |

Above the “Load more” button you see the count (“24 of 58”) and a slim fill bar. With “Load more” and “Automatically”, the address stays shareable (it reflects the last loaded page), and screen readers hear “Showing 36 of 60 products”. Without JavaScript, a link to the next page is shown. The **“Search: results”** block offers the same choice.

### End of the list

With **“Close with a shelf”** (off by default), a collection doesn't just stop. Once the last product has loaded, a shelf follows with what the visitor opened in this list: up to four packs, two on phones. Next to them, a gap leaves room for ideas. Its link leads to the **“Page for wishes”**, for example your contact form. Without a page, the gap is left out. Below, a link leads back to the top.

- **“Heading”:** if you leave it empty, it says “That's everything in …” with the name of the collection.
- The shelf appears in collections with more than eight products.
- Only the visitor's browser knows what they opened, and only with consent to preferences. It's the same list as in “Recently viewed”. Without it, the gap stands alone.

## Promo tile

A tile inside the product grid – for a promotion, a guide or a sample set. It's available in the **“Collection: product list”** block and the **“Products from collection”** block.

1. Expand the block → **“Add block”** → **“Promo tile”**.
2. **“Placement”**: **“After product no.”** (0 = before the first product) and **“Width”** (“1 column” or “2 columns”).
3. **“Content”**: **“Image”** (with **“Image fit”** once an image is chosen), **“Heading”**, **“Text”**, **“Link”** and – once a link is entered – **“Button label”**.
4. **“Appearance”** → **“Color scheme”** (default Scheme 5 “Label”: the lead color; quieter is Scheme 4 “Ink”).

Good to know:

- In the “Etikett” style the tile has the border of the product cards, the heading is large in the heading font, and the button forms the foot of the tile (level with the card feet). An image is possible but not intended.
- You can add several tiles, each with its own position – **at most one per twelve products**: a tile placed fewer than twelve products after the previous one (the same position counts) is hidden in the store. In the theme editor it stays visible and selectable, with a hint.
- In collections, tiles only appear on the first page. “Load more” and infinite scroll append products without tiles; after filtering or sorting, the tile is back in its place.
- If the position is higher than the number of products, the tile goes at the end.
- **“Visible from”** and **“Visible until”** only show the tile during this time. For the time after, add a second one at the same position, see [Offers with an end](03-sections-and-blocks.md#offers-with-an-end).
- With a link, the whole tile is clickable. Without heading, text and image it stays hidden in the store; the editor shows a hint.
- Like the foot of the product cards, the button sits below the tile area, in line with the card feet in the same row.
- Keep button labels short: in one column on a phone (390 px) about 18 characters fit on one line, e.g. “About subscriptions”. Longer labels wrap.
- If a 2-column tile lands in the last column of a row, the next product card moves into the gap. If the rows don't add up on phones with two columns, a 1-column tile spans both there. On phones, a tile that stands alone in its row is at least half the grid width tall.

## Subcollections

The **“Subcollections”** block shows a bar of collections as chips above the product list. Sources, in this order:

1. A **collection metafield** on the current collection (recommended – each collection gets its own subcollections),
2. otherwise **“Collections (fallback)”** – the same selection on every collection page without the metafield,
3. otherwise a **“Menu”** (only shown while no fallback collections are selected).

**Set up the metafield:**

1. Admin → **Settings → Metafields and metaobjects → Collections → Add definition**.
2. Name it, e.g. “Subcollections”, with namespace and key `custom.subcollections`.
3. Type **Collection**, **List of values**, save.
4. Open the parent collection (Products → Collections) → under **Metafields** at the bottom, pick the subcollections. Their order there is the order of the chips.

The chips sit in one row that scrolls sideways when there are many (on desktop too); the current collection is an ink surface with light text. The first chip, “All”, links to the current collection. If you use a different key, enter it in the block under **“Data source” → “Metafield: subcollections”**.

**Style:** instead of chips, the collections can also be shown differently:

| Value | Effect |
|---|---|
| “Chips” (default) | A bar of chips, as described above. |
| “In the heading” | The collections form the page heading: the current one large, the others as a list. On desktop the list sits to the right of the title, on tablets below it; on phones it is a single row of chips to swipe. The title in the collection header is then only there for screen readers. |
| “Tabs” | Index-card tabs: the current collection opens seamlessly into the area with title and description, the others sit next to it. If the current collection isn't in the list, it comes first; instead of “All”, the first tab shows the name of the parent collection. Works with the large and the compact header. |

For “In the heading” and “Tabs”, place the block **directly above “Collection: header”**.

| Metafield | Resource | Type | Used for |
|---|---|---|---|
| `custom.subcollections` | Collection | Collection (list) | Chips in the subcollections bar |

## Collection list

**“Collection list”** block: collections as tiles; left empty, every collection with products. On the “All collections” page the list is paginated (**“Number of collections”** per page). **“Layout on phones”**: “Grid” (default) or “Swipe row”, one row of tiles you swipe sideways (see [Product cards](#product-cards); on pages with page navigation it is always the grid). **“Columns on small screens”** applies to the grid: 2 (default) or 1 for large stacked tiles on phones. **“Image aspect ratio”** (1 : 1, 20 : 21, 4 : 5, 4 : 3, 3 : 2) and **“Image fit”** (“Show whole image”, the default – nothing is cropped – or “Fill frame”). The name sits in the free corner at the bottom left of the photo, long names on two lines and smaller, very long ones below the photo. With the style switch “Photo badges” → “Flush in the corner”, all names sit below the photo. The number of products is only read out by screen readers. Like product cards, the tiles have a 1 px border (style switch “Cards” → “Tile”: no border).

**“Display” → “Shelf”:** Instead of tiles, each collection gets a shelf: its name on the left, up to eight packs next to it and the number of products on the right. The whole row links to the collection. **“Shelves side by side”**: 1 or 2 (always stacked on phones), **“Pack size”**: small, medium or large. The first products are shown in the order of the collection, as many as fit the width. This works best with cut-out packs (PNG or WebP with transparency); photos with a background appear as small tiles. With “Shelf”, columns, swipe row, aspect ratio and image fit no longer apply.

## Search page

The “Search” template contains **“Search: header”** and **“Search: results”** with filters, columns, “Card detail” and the same **“Pagination”** as collections (page numbers, “Load more”, “Automatically on scroll”). Image ratio and key figures of the cards come from the theme settings (see [Product cards](#product-cards)). On the “Search” section, **“Width”** switches the grid to “Full width”, as for collections. Quick search in the header is covered in [Header and navigation](04-header.md#search).

**The search term is the heading:** after a search with results, the term sits large on a line and is the search field at the same time – click it, change it, press Enter. Next to it are the number of results, a cross to clear the field and the search button; below are the tabs “All”, “Products”, “Pages” and “Articles” and, on desktop, sorting on the same line. With no results and on the 404 page, the usual field stays.

**Matching article:** when a search only shows products, the best blog post for the term appears as a wide card after the first row. There is nothing to set up; the post needs an **image** (Blog posts → post → “Image”). Without a matching post, or with fewer products than one row, the list stays as it is.

**No results:** if you don't carry what someone is looking for, tabs, filters and the count disappear. A shelf takes their place: the search term is the dashed gap (“not on the shelf”), next to it stand your suggestions, below them categories and the button to all products. Under **“No results”** you can set:

| Setting | Effect |
| --- | --- |
| “Suggestions when empty” | The collection for the shelf, five products on desktop, two on phones. Empty: a hint about the spelling instead of the shelf. |
| “Suggestions without results (menu)” | The categories below, eight at most. Empty: the collections in your main menu, otherwise those of your store. |
| “Page for wishes” | Pick your contact page. The search then asks, for example, “Should we stock guarana?”, and the link takes the word along: it is already in the message of the contact form. This is how you learn what your customers are missing. Empty: no question. |

If your store only searches products by default and there is a page or blog post for the term, the search switches to the “All” tab. If only the selected filters leave nothing, tabs and filters stay.

## Product comparison

Customers put two to four products side by side: price, unit price, price per day or serving, supply, data table values, any metafields, profile, rating, availability, subscription and “Add to cart”.

1. **Turn on the “Compare” checkbox:** Theme settings → **“Product data”** → **“‘Compare’ checkbox on product cards”** (on in the Mortar and Pumice presets, off in Refill and without a preset; the Refill template has the checkbox on the product page). On the product page, add the **“Compare checkbox”** block, e.g. below the buy buttons. In individual blocks with product cards you can hide the checkbox with **“Card detail”** → “Compact” (see [Product cards](#product-cards)).
2. **Design the comparison view:** Theme editor → Templates → Search → **compare**. The **“Product comparison”** block contains the rows as blocks (**“Comparison row”**): choose the content, the label is optional. “Price per day or serving” uses the serving metafields from Theme settings → “Product data” (only for products with one price).
3. **“Compare” page (optional):** Create a page with the **compare** template. At the top there are four slots for the customer's own selection: the plus in an empty slot leads to all products, where every card shows the “Compare” checkbox even if it is off on cards elsewhere; a chosen product sits in its slot with name, image and a cross. From two products on, the “Compare” button is added. Below, your **“Suggested comparisons”** appear as tiles with the product images: one comparison per line in the format “Title | handle-a, handle-b, handle-c” (2–4 product handles). Shopify provides images for up to 20 different products per page; beyond that the tile has no images. Without JavaScript only the tiles are shown. The page works well in the menu.

**Good to know:**

- The selection is kept for the browser session, up to four products. A bar at the bottom shows it and leads to the comparison view. In the “Etikett” style the bar is an ink surface with the products as small tiles and “Compare” in the lead color; the checkbox on the card sits below the name.
- **On phones** up to three products fit side by side without swiping: the label sits above the values, and the best value has a colored background. With four products, two are fully visible and the others follow by swiping. Availability only appears there if not everything is in stock.
- The cross in the corner of the image removes a product from the comparison.
- The checkbox needs JavaScript; without JavaScript it is hidden. The comparison view itself also loads without JavaScript.
- **Best value:** in the rows “Price per day or serving” and “Unit price” the lowest value gets a small label **“Lowest”**, in the row **“Supply (days per pack)”** the highest gets **“Lasts longest”** – only when the values differ, and for the unit price only with the same reference quantity (e.g. per 100 g). Supply is calculated like on the product card: servings per pack divided by servings per day.
- Rows without a value for all shown products are hidden. **“Highlight differences by default”** gives rows with differing values a background (card surface, bold); on phones the rows with equal values recede instead. With **“Show ‘Highlight differences’ switch”**, customers can toggle this themselves; without the switch, your setting always applies.
- **“Column spacing”** and **“Row spacing”** (section “Design”) set the space between the cells; “Default” gets a little tighter on phones. The **“Comparison table”** block has the same settings.
- The comparison view has its own address like `/search?view=compare&type=product&q=handle:a OR handle:b`. You can link to it yourself, e.g. from a blog post. Search engines don’t index it.
- Only published products are shown; unknown handles are dropped.

## Wishlist

Refill has no built-in wishlist: Shopify's Theme Store rules treat wishlists as app functionality. For a wishlist, install a wishlist app and add its app blocks in the theme editor under **“Add block” → “Apps”** (for example on the product page).
