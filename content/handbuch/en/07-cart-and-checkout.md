# Cart and checkout

Refill has a slide-out cart (drawer) and a cart page. Both show the same content and update without reloading. Checkout is provided by Shopify; it is not part of the theme.

## Cart drawer

- Opens when customers add a product to the cart or click the cart icon.
- Layout from top to bottom: header “CART · 2” with a close cross, progress bar, items, free sample and “Goes well with” (on card), and at the bottom the footer with subtotal, subscription savings, tax note and **“Checkout →”** across the full width.
- Below “Checkout” there is one line in the data font: **“Delivery date +”** and **“Gift options +”** (when turned on, see [Preferred delivery date](#preferred-delivery-date) and [Gift options](#gift-options)) and **“View cart”**. A click opens the field at the top of the footer, above the subtotal; only one is open at a time. This keeps “Checkout” visible on phones without scrolling with one item.
- With many items only the list scrolls; subtotal and “Checkout” stay at the bottom. Long product titles take up at most three lines.
- On phones the drawer fills the screen; on computers it is 480 px wide.
- When someone adds an item, the drawer opens with the click and shows it with photo and name; prices and the total follow with the store’s answer. If the store declines, the item disappears again and the message is shown.
- When someone removes an item, **“Undo”** stays there for eight seconds. With the mouse or keyboard on it, it stays.
- On phones, items can also be swiped away, see [Swiping items away](#swiping-items-away-on-phones).
- Items from an app that belong together (warranty, engraving, bundle) name their product or their components. If the app locks quantity or removal, the buttons for it are left out.
- Closes with Escape, a click outside or the close button; focus returns to where it came from.
- Without JavaScript, the cart icon leads to the cart page.

The drawer follows the theme settings under **“Cart”** and the **“Page background color scheme”**.

## Cart after adding

Theme settings → **“Cart”** → **“Cart type”** sets what happens after adding:

| Option | After “Add to cart” | Cart icon |
|---|---|---|
| **“Drawer”** (default) | The drawer opens. | opens the drawer |
| **“Notification”** | A card appears at the top right below the header with the label “Added to cart”, the product name, “Cart” and “Checkout”. Customers keep shopping without interruption; the notification closes with Escape, a click outside or the close button. | opens the drawer |
| **“Page”** | The cart page opens. | links to the cart page, no drawer |

With “Notification”, screen readers hear “Added to cart: product name”; focus stays on the buy button. Without JavaScript every purchase leads to the cart page. On landing pages (“Landing” template, header without drawer) the cart page always opens.


## Cart count

Theme settings → **“Cart”** → **“Cart count”**. The style applies to the header, the cart drawer title and the cart page alike and updates without reloading when items are added or changed.

| Style | Header | Drawer title and cart page |
|---|---|---|
| **“Automatic”** (default) | “Cart · 2” as a dark field | drawer: “CART · 2”; page: label “2 items” on the right |
| **“In brackets (2)”** | “(2)” after the word or icon | “Cart (2)” |
| **“Bubble with number”** | colored bubble on the icon or after the word | bubble after “Cart” |
| **“Dot without number”** | dot on the icon or after the word | bubble with number after “Cart” (a dot in the title looked like an error marker) |
| **“Number only”** | “2” after the word or icon | “Cart 2” |

**“Bubble and dot color”** (for “Automatic”, “Bubble” and “Dot”): “Scheme: accent” (default), “Scheme: text” or one of the brand colors; the number on it is automatically black or white. The rounding follows “Corners”. An empty cart shows no count in the header. Screen readers hear “Cart, 2 items”.

## Cart page

The “Cart” template with the **“Cart”** section and two blocks:

- **“Cart: items”**: large “CART” title, below it one row per item with image, name, variant (for example “30 capsules”), subscription plan, quantity, price and the cross to remove it. **“Show free sample”** places the [free samples](#free-sample-in-the-cart) as a bar above the items. **“Show recommended products”** (on by default) adds “Goes well with” below the items.
- **“Cart: summary”**: progress bar, large subtotal below a heavy rule, subscription savings, tax and shipping note, **“Checkout →”**. Below it a line **“Order note +” · “Delivery date +” · “Gift options +”**: each opens its field above the line; an order note that has already been written stays open. Settings: **“Show order note”**, **“Show dynamic checkout buttons”** (below the line).

On computers the items sit on the left and the summary on the right as a card with a thin border that stays in place while scrolling. On phones the summary sits below the items; subscription plan and quantity share one line there, below image and name.

**Subscription savings:** if the cart contains subscription items, the drawer and the summary show a line “SUBSCRIPTION SAVINGS −€1.99” below the subtotal: the price without subscription minus the subscription price, times the quantity, added up. Without subscription items it is left out.

**Tax and shipping note** (cart summary and drawer): follows your tax settings and the customer's country. With tax-inclusive prices it reads “Taxes included. Shipping calculated at checkout.”, otherwise “Taxes and shipping calculated at checkout.” If you have a shipping policy (Settings → Policies), “Shipping” links to it. If the cart only contains items without shipping (for example gift cards), the shipping part is left out. You can change the wording under Online Store → Themes → … → **Edit default theme content** (search for “taxes”). To turn it off: Theme settings → “Product data” → **“Show tax and shipping note”**; this also applies to the quick view and “Featured product”, see [Compliance](11-compliance.md).

### What each item shows

| Detail | Example |
|---|---|
| Line price, large, on the right, with the regular price struck through above it for discounts or subscriptions | ~~€19.90~~ €17.91 |
| Unit price from quantity 2 | “€19.90 each” |
| Unit price per measure | “€23.43/100 g” |
| Subscription plan with the savings in the lead color; a click opens the selection | “Every 30 days · −10%” (see [Subscriptions](10-subscriptions.md#6-subscriptions-in-the-cart)) |
| Supply and next delivery for subscription items, with a narrow fill bar between them (cart page only) | “LASTS 30 DAYS · NEXT: 12/28” |
| Without a subscription, if the variant has a plan | “SUBSCRIBE AND SAVE €1.99” |
| Remove | Cross at the end of the row; on phones, at quantity 1, the trash can in the quantity field, or [swipe the row away](#swiping-items-away-on-phones); in the drawer on computers the text link “Remove” |

The fill bar shows how far the delivered quantity lasts until the next delivery: full if it lasts at least that long (quantity 2 lasts twice as long). This needs **servings per pack** on the product (optionally servings per day, see [Product data](09-product-data.md)); without them the bar and “Lasts …” are left out, “Next: …” stays.

**Stock:** If Shopify tracks a variant's inventory and overselling is off, the quantity can't be raised above stock – instead of a request, “Only 4 items available.” appears right away. If stock has dropped in the meantime or the item is sold out, the line shows “Only 2 items available.” or “Sold out – please remove it to check out.” above the quantity. In all other cases Shopify corrects the quantity and the theme shows its message.

**Quantity rules (B2B):** If variants in a catalog have a minimum, increment or maximum (Shopify B2B “quantity rules”), the line shows “Minimum: 6 · Increments of 6”. “+” and “−” count in that increment, “−” at the minimum removes the line, and an entry like 7 is set to 6 (with a notice). The quantity field on the product page works the same way; without a quantity field, “Add to cart” adds the minimum. Quick add, routine, “Often bought together”, set and gift wrap do the same. If stock doesn't cover the minimum, the theme doesn't offer the purchase: product page, cards, quick view and product comparison show “Unavailable”, video reels and “Shoppable image” show only the link to the product, “Goes well with” leaves it out, and the quick order list shows the rule instead of the quantity field. With volume pricing, a “Volume pricing” list appears below the buy button (“1+ €9.90 each · 10+ €8.90 each”).

Discounts, stock and error messages use the status colors, which adapt to the color scheme – readable in a dark drawer too (see [Getting started](01-getting-started.md#colors)).

### Swiping items away on phones

Below a window width of 750 px, every row in the drawer and on the cart page can be dragged to the left (to the right in right-to-left languages). A **“Remove”** area appears underneath. From about a third of the width, or with a quick swipe, the item is removed; otherwise the row slides back. **“Undo”** then stays for eight seconds, on phones on the cart page too, below the title; it brings back quantity and subscription. The trash can in the quantity field stays, so nobody has to swipe. If an app locks removal, the row does not move. There is no setting for this.

### Checkout bar on phones

On the cart page on phones, a bar with the subtotal and **“Checkout”** sticks to the bottom of the screen while the items scroll past; with one item it sits right below it, before recommendations and the free sample – so “Checkout” is visible without scrolling. As soon as the summary's checkout button comes into view, the bar disappears – there are never two checkout buttons on screen. The bar has no setting; on large screens the summary already sits next to the items.

### Gift wrap

1. Create a “Gift wrap” product with a price – with no shipping and in no collection, so it does not show up in product lists.
2. Theme editor → cart page → **“Cart: summary”** block → **“Gift wrap (product)”**: select this product.

The cart page then shows a toggle “Gift wrap (+€2.50)” that adds or removes the product as its own item. For a gift message, turn on **“Show order note”**; customers write the message in the order note. For gift wrap and a gift message in the drawer too, see [Gift options](#gift-options).

### Empty cart and search without results

The **Cart: items** block (cart page) and the **Search: results** block (search page) have a setting **Suggestions when empty**. Pick a collection with at least five products, for example “Bestsellers”. Instead of an empty page, visitors then see a shelf: a dashed gap first, next to it packs with their name and the price per day, cup or use. Cut-out product images look best here, as in the [Shelf](03-sections-and-blocks.md) block.

- **Cart page:** the gap says “Lasts 0 days”, or, with **“Count reach in”** set to “Servings”, for example “Makes 0 cups”. Next to it stand the two products the visitor viewed last, then your suggestions, five in total. On phones they are spread over two boards. “+ Add” puts the pack shown into the cart; below the price per day, cup or use, the tag says in small type what the whole pack costs, with its unit price. Where something has to be decided first (several variants without servings, subscription only, pre-order, gift card), the button leads to the product. Sold-out products have none.
- **Drawer:** the same shelf with two packs, above it the empty bar towards free shipping with its tiers. It uses the collection of the cart page; there is no separate setting. The shelf only loads when someone opens the empty cart, and it also appears as soon as the last item is removed.
- **Search without results:** the search term fills the gap on the shelf, next to it stand five products from the collection, see [Search page](05-collections.md#search-page).

Above your suggestions it says “Bestsellers” if the collection is sorted by best selling in Shopify, otherwise the name of the collection. Recently viewed products are stored in the visitor's browser only, and only with consent (see [Mandatory information](11-compliance.md)).

Without a collection, only the message and the button to all products appear; in the cart, the shelf still shows as soon as there are recently viewed products.

## Preferred delivery date

Customers choose the day they would like their delivery in the cart. The date field is collapsed: in the drawer and on the cart page, **“Delivery date +”** sits below “Checkout”, and a click opens the field. If the field is required and still empty, it is open from the start; if someone clicks “Checkout” without a date, it opens with the message. The date is saved to the order as a cart attribute and appears there under “Additional details”, in the format YYYY-MM-DD. Shopify checkout is not changed.

Theme settings → **“Cart”** → **“Show preferred delivery date”** (off by default). Then these settings appear:

| Setting | Effect |
|---|---|
| **“Attribute name”** | How the date is named on the order (default “Delivery date”). Don’t change the name after launch if packing slip templates or apps read it. |
| **“Required”** | See below. |
| **“Lead time (working days)”** | Earliest date: today plus this many working days (Monday to Friday, excluding blocked dates), then the next delivery day. |
| **“Latest date (days from today)”** | How far ahead customers can choose a date. |
| **“No deliveries on”** | Weekdays without delivery: none, Sunday, Saturday and Sunday, Sunday and Monday, or Saturday to Monday. |
| **“Blocked dates”** | One date per line as YYYY-MM-DD, e.g. public holidays (2026-12-25). These days don’t count as working days either. Enter them again every year. |
| **“Note”** | Shown below the field. Empty: “This is a preference, not a guaranteed delivery date.” The theme adds blocked weekdays and holidays automatically, e.g. “No deliveries on Sundays. No deliveries on public holidays either.” |

If someone picks a blocked day, the field shows “There are no deliveries on this day. Please choose another date.” “Checkout” only continues with a valid day. The date is a preference: the theme does not promise delivery on that day. You plan shipping yourself, e.g. with the attribute in your packing slip template.

**Required:** If the field is required, the theme hides every way to checkout that bypasses the field:

- the express checkout buttons (e.g. Shop Pay, PayPal) on the cart page,
- “Buy it now” on the product page, in quick view and in the “Featured product” block,
- “Checkout” in the notice after adding (it then leads to the cart).

The date still cannot be enforced, because checkout can be opened directly. So check orders without a date yourself.

## Gift options

Customers mark an order as a gift in the cart (drawer and cart page). The choices are saved to the order as cart attributes and appear there under “Additional details”. Shopify checkout is not changed.

Theme settings → **“Cart”** → **“Show gift options”** (off by default). Then turn on the individual parts:

- **“Gift wrap” checkbox:** Without a gift wrap product, the checkbox only saves “Yes” as an attribute. It is free and the value is the same in every language.
- **“Gift wrap product”** (optional): With a product, the checkbox adds the gift wrap to the cart as its own line item with a price, e.g. “Gift wrap (+€2.50)”. Create the product as described under [Gift wrap](#gift-wrap). If a gift wrap product is already set in the “Cart: summary” block, that one applies on the cart page.
- **“Gift message” field** with **“Maximum characters”** (default 200). A counter below the field shows the characters written. Unlike the free-form order note, the message has a character limit and a fixed name on the order.
- **“Hide prices on the packing slip” checkbox:** only saves the request, see below.

In the cart the gift options are collapsed in the line below “Checkout” (“Gift options +”). They are closed while nothing is chosen and open as soon as wrapping, a message or “Hide prices” is set. If the gift wrap product toggle from the “Cart: summary” block is active, it stays above “Checkout” on the cart page.

Under **“Attribute name”** you set how each choice is named on the order (defaults “Gift wrap”, “Gift message”, “Hide prices”). Don’t change the names after launch if packing slip templates, Flow or apps read them. The checkboxes always save “Yes”. So in Flow and in the packing slip template, check for “not empty”, not for a specific value.

### Hide prices on the packing slip

The checkbox only saves the request as an attribute. Shopify creates the packing slip from your template; the theme cannot change it. For the packing slip to follow the request, go to **Settings → Shipping and delivery**, open the **“Packing Slip”** template under **“Documents”** at the bottom, and wrap the price columns in a condition, e.g.:

```liquid
{% if order.attributes["Hide prices"] == blank %} … price … {% endif %}
```

Use the attribute name you have set. You can print the gift message there with `{{ order.attributes["Gift message"] }}`. The packing slip can read the order’s attributes (verified with a test order). Shopify’s default packing slip shows no prices; you only need the condition if your template prints them. Check your template with a test order: open the order → “Print” → “Print packing slips”.

## Gift card

Recipients open their gift card from Shopify’s email. The card shows the personal message from “Send to someone else”, the amount, the code with a copy button, the QR code and, if set up in your store, the Apple Wallet button. Once part of it is spent, a bar shows what is left: “€32.10 left · of €50.00”. Expired, disabled and used-up gift cards say so in one sentence; the code stays readable, the QR code and buttons are gone. Printed, the card and the shelf fit on one sheet.

Below the card, a shelf can show how far the amount goes, e.g. “€50.00 makes: Earl Grey, 350 cups (7 × 100 g)”. Set it up under **Theme settings → “Gift card”**:

- **“Shelf below the gift card”:** Choose a collection. The first five suitable products appear, four on tablets and three on phones, the one that goes furthest first. Empty = no shelf.
- **“Size to count with”:** Without an entry, the first available size the amount pays for counts for each product. For a different one, enter part of the variant title or SKU, e.g. “Refill pouch”.

The math uses whole packs at the one-time price, without shipping. The unit (days, cups, uses) follows **“Price per”** under “Product data”, see [Key figures](09-product-data.md#key-figures-serving-price-per-day-supply-duration). Products without servings, sold-out products and products that cost more than the amount are left out.

To check it, issue a gift card to your own address in Shopify and open the link in the email.

## Progress bar with tiers

The bar shows how much is left until the next reward – for example free shipping from €49, a free sample from €75 and 10% off from €100.

**Theme settings → “Cart” → “Progress bar”:**

| Setting | Meaning |
|---|---|
| “Free shipping threshold” | Tier 1, amount in your store currency, e.g. `49`. `0` = off. |
| “Higher tier threshold”, “Higher tier reward” | E.g. `75` and “Free sample”. Tier 2 appears once tier 1 is above 0; “reward” once its own threshold is above 0. |
| “Highest tier threshold”, “Highest tier reward” | E.g. `100` and “10% off”. Tier 3 appears once tier 2 is above 0. |

All thresholds default to `0` (off). A threshold you have entered always stays visible.

In the cart, the bar (14 px, thin border, ink fill) runs up to the highest tier with vertical markers for the others. Above it a line in the data font reads “€19.79 more for the next reward: 10% off” (for tier 1, “€12.10 more for free shipping”, with the threshold “€49.00” on the right); with two or more tiers a list below shows each amount, with a check mark on a square in the lead color once reached. When everything is reached, it says “All rewards reached”. With a single threshold, it stays the simple free shipping note; once reached it reads “Free shipping” with a square in the lead color in front.

**Important:** the theme only shows progress. You set up each reward in Shopify yourself:

1. Free shipping: **Settings → Shipping and delivery** → a shipping rate with the condition “from €49”.
2. Gift or discount: **Discounts → Create discount** → an automatic discount with a minimum order value (e.g. “Buy X get Y” for a free sample, or 10% off from €100).
3. Keep the amounts in the theme and in the discount identical. Only promise in the text what a discount actually delivers.

**Other currencies (Markets):** if someone pays in another currency, the bar converts the thresholds with the current rate and rounds up to whole amounts. Shopify rounds prices per market on its own, so the bar is an approximation there. If the browser can't determine the rate, the bar stays hidden.

The free shipping threshold also feeds the structured data, see [Performance and SEO](14-performance-and-seo.md).

## Free sample in the cart

From a certain order value, customers choose a free sample from a collection in the cart – e.g. a protein sample sachet, 10 g of tea or a trial size of a cream. The sample is added as its own line item (marked “Free sample”, quantity at most 1).

**1. Create sample products.** The theme does not change prices. To make the sample free, there are two ways:

- Create sample products with a **price of 0** (recommended). Shipping as needed; track inventory so empty samples don’t appear.
- Or sample products with a price plus an **automatic discount** (e.g. “Buy X get Y” or 100 % off the sample collection from a minimum order value). The editor flags samples that have a price.

Don’t add samples to other collections. Convenient: an **automated collection** with the condition “Product tag is equal to *sample*”. The setting **“Hide samples in product lists”** (on by default) keeps them out of collection pages, “All products”, search and predictive search, product recommendations, “Frequently bought together”, “Goes well with” and the “Product grid” block – only the sample collection’s own page shows them. Limits: Shopify still counts samples in “24 products” and the number of pages (a page may then show one or two cards fewer), and the first 50 products of the sample collection apply. To remove a sample from search entirely (also for search engines), use the metafield `seo.hidden` = 1.

**2. Theme settings → “Cart” → “Free sample”:**

| Setting | Effect |
|---|---|
| “Sample collection” | Without a collection the feature is off. Up to 8 available products appear. |
| “Minimum order value” | Amount in store currency **without** samples, e.g. `40`. `0` = no minimum (at least one other product must be in the cart). |
| “Samples per order” | 1–3, default 1. |
| “Show selection in cart drawer” | On by default. On the cart page the selection is a bar above the items (below them on phones): **“Cart: items”** block → **“Show free sample”**. Alternatively in the summary below the progress bar: **“Cart: summary”** block → **“Show free sample”**. Turn on only one of the two. |
| “Hide samples in product lists” | On by default. See above. |

**What customers see:**

- **Below the threshold** the [progress bar](#progress-bar-with-tiers) shows the tier “Free sample” and “€12.10 away from a free sample” – there is no separate notice, so nothing appears twice. Tier and selection only appear while at least one sample is in stock.
- **From the threshold, cart page:** a bar “Pick your free sample” shows the samples with image, name and a plus; one click adds the sample to the cart. After that only the chosen sample stays, and “Swap” opens the others. If two or three samples are allowed, chosen ones carry a check mark and another click removes them. This keeps “Checkout” visible on computers without scrolling. If all samples start with the same words up to a colon (“Sample: …”), the bar leaves that part out.
- **From the threshold, cart drawer:** the label “FREE SAMPLE” appears on card with “Choose your free sample.” and the samples as small tiles (image, title, “Free”, button “Choose”). A chosen sample is marked “✓ Selected” with “Remove”. With one sample allowed, “Swap” exchanges it for another.
- **If the cart drops below the threshold** (quantity reduced, item removed), the theme removes the sample and shows “Free sample removed: the order value without samples is below €40.00.” If there are more samples than allowed or a sample twice, it corrects this without a notice.
- **Other currencies (markets):** the threshold is converted like the progress bar; without an exchange rate the selection stays hidden.
- **On a sample's product page** (variant at €0, product in the sample collection) there is no quantity field and no “Buy it now”; the button adds one sample to the cart.
- **Without JavaScript** samples can be chosen (the page reloads), but not swapped, and automatic removal does not happen. For a hard limit at checkout, set up the automatic discount with a minimum order value (option 2 above).

## Recommended products (“Goes well with”)

In the cart drawer and on the cart page, “Goes well with” suggests more products below the items on card, each with “Add +”. **Theme settings → “Cart” → “Recommended products”:**

| Setting | Effect |
|---|---|
| “Source” | “Automatic (Shopify recommendations)” (default): products that match the item added last. “Recently viewed”: the products this shopper viewed most recently (only with consent, see [Mandatory information](11-compliance.md#8-what-the-theme-stores-in-the-browser)). “Fixed selection”: only your list. |
| “Recommendation type” | Only with “Automatic”: “Related products” or “Complementary products” (maintained in the Search & Discovery app; without entries the theme falls back to related products). |
| “Number of products” | 1–4, default 2. |
| “Fixed selection” | Products such as trial sizes or accessories. With the other sources they fill any empty slots; without JavaScript only they appear. |

Products already in the cart are never recommended. Titles take up at most two lines. Products with several variants or subscription-only products get “Choose options” (a link to the product page) instead of “Add”. On the cart page, turn the area off in the “Cart: items” block with **“Show recommended products”**.

For recommendations on the product page, use the **“Product recommendations”** section (“Recommendation type”: “Similar products” or “Complementary products”) and the **“Often bought together”** block, see [Product page](06-product-page.md#often-bought-together).

## Build a set

Customers choose several products from a collection and add them to the cart together – for example “3 teas of your choice, 10 % off”.

1. Create a collection with the products for the set.
2. On any page, add the **“Build a set”** section template (or the **“Build a set”** block).
3. Settings:
   - **“Collection”**
   - **“Number of products”** – how many products of the collection are offered
   - **“Minimum quantity in the set (pieces)”**
   - **“Minimum number of different products”** – prevents reaching the minimum with a single product
   - **“Maximum quantity per product (pieces)”**
   - **“Offer text”** – describes the discount
   - **“Discount as a number”** – appears next to it in the lead color, e.g. “−10%”. The offer text then only needs the condition, e.g. “3 or more products”. If empty, the offer text stands alone.
   - **“Offer set on subscription”** – see [Set on subscription](#set-on-subscription)
4. Under **Discounts**, create a matching **automatic discount**, e.g. 10 % on products in this collection from 3 items. The theme does not apply any discount itself – the offer text must match the discount rule.

Each product sits in a row of fixed height: image, name, below it the variants, below that price and unit price, quantity on the right (next to the price on mobile). Products with several available variants show their values as buttons in one row – one click chooses, several options sit side by side, and when space is short the row can be swiped sideways (a fade at the edge shows this). Values that are sold out entirely are disabled, combinations that don’t exist are struck through. With **more than two options** or many or long values (together more than about 42 characters, counted with padding) a dropdown with all combinations appears instead, e.g. “Vanilla / 500 g”. Products without a choice show the variant name in the same place (“500 g”). Without JavaScript the dropdown is always shown.

**The set fills up visibly:** The bottom of the window shows what is already in the set. There is one place for each piece of the minimum quantity: empty, it is a dashed gap; chosen products stand in it as packs. Next to it the theme shows “2 of 3” and what is still missing (“One more to go”, “from at least 3 different products”, “The set is complete”), plus the total and the button. Cut-out images stand on a board, photos with a background appear as tiles. The bar stays at the bottom while customers scroll through the list and ends with the set. With a minimum quantity above eight pieces, a fill bar shows the progress instead.

**“Display”:** **“Rows”** (default, above) or **“Tiles”** – one tile per product with image (4 : 3), name on two lines, price, a fixed area for two options and the quantity across the full width. All tiles in a row are the same height; the number of columns follows the width (at least about 144 px per tile: two on mobile and in a third of the page, three in half the page). Tiles need more height than rows – good for a few products with strong images. Items already in the cart are kept. If the products that can currently be ordered are not enough to fill the set (too few pieces or too few different products), the store hides the block; in the editor it stays visible with a note. Customers cannot choose more than is in stock, and quantity rules from the B2B catalog apply here too.

Below the list is a cell in the lead color: at the top “2 / 3 selected” with a narrow fill bar that fills with each choice (full at the minimum), below it the total of the selected products in large type and the button. The total uses the regular prices; Shopify deducts the discount in the cart. Until the minimum is reached, the button is outlined and disabled. Without JavaScript the bar stays empty and the total is hidden; the form still works.

### Set on subscription

With **“Offer set on subscription”** (default: off), customers choose between “One-time purchase” and your subscription plans for the whole set, for example “Every 30 days”. The choice sits between the list and the cell in the lead color; “One-time purchase” is preselected. With a subscription selected, all prices, the unit prices and the total show the subscription price, the button reads “Add subscription to cart”, and every product is added with this plan. From five plans on, a dropdown replaces the rows.

To make the choice appear:

1. In your subscription app, assign **the same** plan to **all** products and variants in the set. Two plans with the same name do not count as one.
2. Turn on **“Offer set on subscription”** in the block.
3. If the choice is missing, a note in the editor names the product without a shared plan.

Only plans count where every delivery costs the same and is paid for separately. Prepaid plans, prices that change after some deliveries and pre-orders are left out because the total of the set would not be right for them.

**Subscription-only products** are part of the set as soon as the choice is there. For a one-time purchase they are disabled and carry the note “Subscription only”. The set must also be fillable without them, otherwise it hides itself.

**Discount:** automatic discounts in Shopify often apply to one-time purchases only. With an “Offer text”, the line “The quantity discount applies to one-time purchases.” therefore appears below the choice, and the offer text disappears while a subscription is selected. If your discount also applies to subscriptions, turn on **“Discount also applies to subscriptions”**.

Without JavaScript the choice does not appear; the set can then be bought once.

## Quantity tiers

**“Quantity tiers”** block on the product page, **“Tier type”**:

### Pack sizes (variants)

1. Create pack sizes as variants, e.g. an option “Pack size” with “1 tin”, “3 tins”, “6 tins”.
2. In the block, enter the option name under **“Variant option”** (empty: the last option).

The block shows price, unit price and the saving compared to the smallest pack for each size (only if both unit prices use the same unit, e.g. per 100 g). A click switches the variant.

### Quantity discount

1. Under **Discounts**, create an automatic quantity discount, e.g. 10 % from 3 items, 15 % from 6 items.
2. Enter the same tiers in the block under **“Tiers”**, one tier per line: `quantity | discount in %`, e.g.

```
1 | 0
3 | 10
6 | 15
```

The selection sets the quantity; Shopify calculates the discount in the cart (“The quantity discount is applied in the cart.”). Always keep the tiers in the block and the discount rule identical.

**“Preselected tier”**: “Smallest tier (minimum quantity)” (default), “Second tier” or “Largest tier” – this preselects the pack of 3, for example; quantity and the total in the buy button follow when the page loads. Only tiers allowed by the product’s quantity rule count. “Largest tier” is the last line of the list, so enter the tiers in ascending order.

**Where the discount applies:** The block only shows a discount where the cart actually deducts it – set it up to match your discount in Shopify. **“Discount also applies to subscriptions”** (default: on): turn this off if your automatic discount does not apply to subscriptions; with a subscription selected, the tiers then show the quantities without a discount or badge, plus the line “The quantity discount applies to one-time purchases.” **“Discount only for variants”**: if the discount only applies to certain variants (e.g. refill pouches, not the bottle), enter parts of the variant title or SKU, separated by commas, e.g. `Refill pouch` or `-RP`. The SKU is the same in every language, which makes it the safe choice for multilingual stores. Empty: all variants.

**Tiers per product:** if individual products need different tiers, enter a product metafield in the block under **“Metafield: tiers per product”** (format `namespace.key`, e.g. `custom.quantity_tiers`):

1. **Settings → Metafields and metaobjects → Products → Add definition**, type **“Multi-line text”**. Also readable: “List of single line text” (one entry per tier) and “Single line text” (one tier only).
2. On the product, enter the tiers as in the “Tiers” field, one tier per line: `quantity | discount in %`, e.g. `3 | 5`. The quantity is a whole number above 0, the discount 0–99.
3. If a product has the metafield with at least one readable quantity, it replaces the block’s tiers for that product. If it is empty, has another type (e.g. number or JSON) or contains no readable quantity, the block’s tiers apply.

The discount is still calculated by the automatic discount in Shopify; it has to match the product’s tiers. Both settings only appear with “Quantity discount”.

## Fixed bundles

For bundles sold as their own product (e.g. with the “Shopify Bundles” app), there is the `product.bundle` template with the **“Set contents (bundle)”** block. It lists the included products and their quantities in rows like the set and shows the saving compared to buying them separately in a cell in the lead color.

The block reads the variant metafields **“Metafield: products in the bundle”** (default `custom.component_reference`) and **“Metafield: quantities”** (default `custom.component_quantities`). Without this data it is hidden.

## Reorder

The **“Reorder”** block shows signed-in customers their last order (**“Number of items”**) and adds all available items back to the cart with one click. If less is in stock than was ordered then, or a minimum quantity applies by now, the row shows the quantity available today and the reason. It is hidden for guests and customers without orders. Requirement: customer accounts are turned on. The packs stand next to each other on a board, with name, quantity and variant (“2 × 180 capsules”) below and notes such as “Sold out” or “Pre-order: mid-December”. On phones, five or more items can be swiped sideways.

### Remaining supply

With **“Show remaining supply”** (default: off; on in the home pages of the Refill and Mortar presets), the block estimates how long each item still lasts. The pack is then filled to that level: pale above, full below, with a line in between. Next to it, “About 8 days left” stands in large type; once it is used up, the line reads “Ran out about 5 days ago”. This needs a cut-out product image (PNG or WebP with transparency) or, with the theme setting **“Blend product photos on white into the background”**, a studio photo on a plain light background. Other photos are shown in full with a narrow fill bar below.

The estimate uses **servings per pack** times quantity, divided by **servings per day** (one if not set), see [Product data](09-product-data.md). It counts from the day you marked the item as fulfilled, otherwise from the order date. If your store counts supply in servings, the line reads “About 16 cups left”; this needs “servings per day” on the product.

These show no estimate:

- products without servings per pack
- subscription items – they read “Ordered on subscription”
- free samples, canceled and refunded orders, and pre-orders that have not shipped yet
- items that should have run out more than 90 days ago

**“Item order”**: “As ordered” (default) or “Most urgent first”. The latter puts items that have already run out or run out next at the top, and **“Number of items”** counts in this order.

This is an estimate, which is why it always says “about”. The theme only sees the last order: customers who use a product irregularly or restock elsewhere will see a number that is too high or too low.

### Short hint

**“Display”** → **“Short hint”** shows only the item that runs out next instead of the list: image, name, remaining supply and the “Reorder” button, which adds exactly this item in the ordered quantity to the cart. A link leads to the whole order. The hint appears when the item lasts no longer than the number of days under **“Show when this many days are left”** (default 14) or has already run out. Before that, the store shows nothing, not even an empty section. Items already in the cart are skipped. This is how the block is set up on the home page of the Pumice preset.

In both cases, **“Show with sample data in the editor”** helps with the design.

## Dynamic checkout buttons

Buttons such as PayPal, Apple Pay or Shop Pay are turned on separately:

- Product page: **“Buy buttons”** block → **“Show dynamic checkout buttons”** (on by default; always hidden for products with subscriptions, and for gift cards while “Send to someone else” is selected).
- Cart page: **“Cart: summary”** block → **“Show dynamic checkout buttons”**.

Which payment methods appear is set under **Settings → Payments**.

**Appearance:** In the **“Buy buttons”** block, **“Style of the “Buy it now” button”** sets how the button without a brand logo looks: **“Outline (like secondary buttons)”** (default, so “Add to cart” stays the most prominent button), **“Filled (like primary buttons)”** or **“Shopify default”**. Corners and height always follow the theme buttons (Theme settings → “Layout” → “Corners” → “Buttons”). Shopify renders branded buttons such as Shop Pay, PayPal, Apple Pay or Google Pay in a closed area: the theme can only adjust their corners and height (in the cart too); colors, font and hover are set by the payment provider.
