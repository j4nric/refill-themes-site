# Changelog

Versions follow semantic versioning. From version 1.0.0 on, settings and block types are never renamed, removed or changed in meaning, only added – your customizations are kept when you update. Until then, every change that can alter the look of an existing store is listed here under **“Please check”** or **“Changed”**, with the step that restores the previous look.

## 1.0.0 – December 2026

First version for the Theme Store. From now on settings and block types are only added, never renamed, removed or changed in meaning.

### December 27, 2026 – Special moments

**Please check**
- **Sold-out size:** in place of the disabled button it says what is available instead, with price, supply and its own button. Only what is in stock is suggested: the same amount in smaller packs, another variety or a product with the same key ingredient. Purchase options, quantity, delivery date and free shipping progress no longer appear there. To turn it off: “Buy buttons” block → **“Offer a substitute when sold out”**. See [Product page](06-product-page.md#sold-out-variants-substitute-and-back-in-stock-request).
- **After a form is sent,** a receipt replaces the empty form: what was sent when, and when to expect a reply. Fill in **“Heading after sending”** and **“When the reply comes”** in the “Contact form” block. Printing the page only prints the receipt. See [Sections and blocks](03-sections-and-blocks.md#forms).
- **Search without results:** tabs, filters and “0 results” are gone. The search term is a gap in a shelf, next to your suggestions. See [Search page](05-collections.md#search-page).
- **Empty cart:** the drawer and the cart page show a shelf with a gap (“Lasts 0 days”), next to it the products viewed last and your suggestions, each with a plus to add it and the price of the whole pack including its unit price. See [Empty cart](07-cart-and-checkout.md#empty-cart-and-search-without-results).

**New**
- **No match in the filters:** if nothing fits several filters at once, the list shows for each filter what would be on the shelf without it. One tap removes it. See [Product list](05-collections.md#product-list).
- **End of the list:** after the last product of a collection there can be a shelf with what someone opened there, and room for wishes. Turn it on with **“Close with a shelf”** in the “Collection: product list” block. See [End of the list](05-collections.md#end-of-the-list).
- **Page for wishes:** below the end of the list and below a search without results, a link leads to your contact form; the search term is already in the message.
- **Page not found:** on the 404 page, the “Shelf” block can guess: it shows products whose name contains words from the address. Turn it on with **“Match the missing address”**. See [Sections and blocks](03-sections-and-blocks.md#products-and-collections).
- **“Notify me” gives a clear answer:** after sending, the pack appears faded in its gap, next to it what happens now, and below what is in stock until then. The request reaches you by email as before.
- **Gift card:** the page shows the personal message, what is left as a bar and, if you like, how far the amount goes, e.g. 350 cups. Choose the collection under Theme settings → **“Gift card”**. See [Gift card](07-cart-and-checkout.md#gift-card).
- **Shared links:** when someone passes on a product, the preview shows the whole pack on your store’s color, with how long it lasts and the price per day or cup below. Links that were already sent often keep their old picture. See [Shared links](14-performance-and-seo.md#shared-links).
- **Offers with an end:** sections, announcements, “Image with text” and promo tiles have **“Visible from”** and **“Visible until”**. Set up the version for afterwards right away; the page then switches on its own. See [Offers with an end](03-sections-and-blocks.md#offers-with-an-end).
- **Countdown with a “Start date”:** after the end the bar stays there empty, with start and end below it.
- **Events:** if none is coming up, the last one stays as a look back, next to a sign-up for the next. Set the heading, text, link and customer tags in the block. See [Events](09-product-data.md#events).
- **Buying without a connection:** if the internet drops, the pack waits at the button and is in the cart once the connection is back, exactly once. There is nothing to set up.
- **Newsletter signup:** the button has its own label.
- **Shelf with names:** when sizes have different prices, the tag names the size the price is for, e.g. “€8.90 / 40 g”.

### December 27, 2026 – Phones, full rows, centered logo

**Please check**
- **Collections on phones:** long descriptions take one line with “More”, the product count sits in the “Filter” field, and with “In the heading” the other collections are a row to swipe. Your products start higher up as a result. **“Description on phones”** → “Full text” keeps showing the whole text. See [Designing the header](05-collections.md#designing-the-header).
- **Sticky buy bar on phones:** price and buy button sit at the bottom of the screen from the start, not only after the first scroll. When the page’s own buy button comes into view, the bar makes way.
- **Footer on phones:** each menu with a heading shows only its heading and opens when tapped; several can stay open. The icon (plus or chevron) follows “Disclosure icon”.
- **Collapsibles are plain again:** each row shows only its title and icon. Results, designation and manufacturer are inside; the “Short answer” on FAQ entries and collapsible entries is gone.
- **Quantity field:** how long the quantity lasts now only shows with **“Reach in the quantity field”** (Theme settings → “Product data”). In the Pumice style it is off.
- **“Menu left, logo centered”:** the logo is centered only once the menu fits beside it on one line. On narrower windows it sits on the left. Before, longer menus wrapped to two lines there and the header got taller. See [Header and navigation](04-header.md#desktop-appearance).
- **Collections with a promo tile:** the last row no longer holds a single product. It appears with “Load more”, and the count follows.
- **Button placed directly in a section:** it is as wide as its text. It used to be as wide as the page; you still get that with **“Width”**.
- **Header on small iPads and in narrow windows:** if your menu does not fit beside the logo and actions on one line, the menu button takes its place up to a window width of 1,200 px at most. Before, the menu wrapped to two lines. See [Header](04-header.md#desktop-appearance).
- **Subcollections “In the heading”:** on desktop, the other collections sit to the right of the title instead of below it. Your products start higher up as a result.
- **Page titles** of the blog, “All collections”, product comparison and policies are as large as on your other pages and sit on the left.

**New**
- **Filter and sorting stay within reach on phones:** once the bar is out of view, “Filter” and “Sort” float at the bottom edge until the end of the list. After a choice, the new list starts from the top.
- **Bar at the bottom on phones:** menu, search, account and cart sit at the bottom edge of the screen, within reach of the thumb, and stay there while scrolling. Only the logo remains at the top. Turn it on under Theme settings → “Layout”. See [Bar at the bottom on phones](04-header.md#bar-at-the-bottom-on-phones).
- **Mobile menu “Shelf”:** with **“Open the first tab right away”** in the “Menu” block, the categories are already there when the menu opens.
- **Tiles or list on phones:** a small switch above the products, turned on with **“Tiles or list on phones”** in the “Collection: product list” block.
- **Shorter cards on phones** and **Second image on phones by swiping:** two new settings under Theme settings → “Product data” → “Product cards”. See [Shorter cards on phones](05-collections.md#shorter-cards-on-phones).
- **Product media on phones:** the “Product media” block has a new **“Layout on phones”** setting. “Next image peeks in” shows the start of the next image at the right edge; “Edge to edge” fills the full width right below the header, and the back arrow sits in the corner of the image.
- **Collection list on phones:** **“Layout on phones”** → “Swipe row” puts the tiles in one row to swipe sideways. Swipe rows placed directly in a section run to both edges of the screen.
- **Cart on phones:** items can be swiped away to the side, a “Remove” area appears underneath. “Undo” is now also available on the cart page on phones.
- **Templates of all three styles:** home pages, product pages, “About” and subscription pages are shorter and lead to products sooner. [Theme styles](02-presets.md#overview) lists how the styles differ in header, cards, cart and footer. Existing stores don’t change.
- **Data table:** new setting **“Heading level”**.

**Fixed**
- **Page past the end of a collection:** an old link shows the way to the first page. It used to say “No products match these filters”.
- **Gift card page and password page:** with large rounded corners, the QR code no longer sticks out of a circle, and the colored area of the password page fills the whole window.
- **“Compare” on the card** no longer pushes the content past the card’s border on very narrow phones.
- **Cart count:** as a bubble or dot it is now visible on the filled button, in your store’s lead color. It used to have the color of the button.
- **Profile scales on product cards:** long names such as “Intensity” no longer break in the middle of the word on phones, and the number no longer touches the card next to it.
- **Social networks** with icon and name sit side by side.
- **Fill bar on phones:** “30 days until the next pack” is no longer cut off in any language.
- **Facts label:** long words such as “Magnesium bisglycinate” no longer break up the label on phones.
- **Full-width shelf:** prices no longer wrap with seven or eight packs. On phones, three packs sit side by side.
- **Carousel with controls on the slides:** if images have a caption, the controls move to the top and no longer cover it.
- **Pop-up, quick view and info window:** only the content scrolls now. The close button, border and handle stay put, even when the iPhone bounces at the end.
- **Large headings** shrink a little in narrow columns instead of breaking in the middle of a word.
- **Product lists with four or eight cards** show four side by side on tablets. Before, one card was left alone in the last row.
- **Empty cart and shelf with studio photos:** the photo's background no longer covers the price tag.
- **Buy button on phones:** with supply shown in the quantity field and a subscription selected, the button sits below the quantity at full width.
- **Cart on phones:** “Just added” no longer covers the “Undo” bar while scrolling.
- **“Frequently bought together” as a shelf:** the chosen size is shown in full, on two lines if needed.
- **Set builder, rows:** small packs are shown larger, in the list and in the slots below it.
- **Counter bar with cells:** the values line up, even when one label needs two lines.
- **In-store pickup:** the time is short (“in 1 hour”), now also in German, French, Spanish, Italian, Dutch and Polish.
- **Event calendar:** long names can be read in full.
- **Gift card for someone else and password page:** labels are back above the fields, and all fields have the same width.
- **Category bar:** on phones, the current collection is fully visible on load, even if it sits far back in the row.
- **Product cards in a row** read like a table: size, price per unit, subscription and price each line up. On phones and tablets the unit price always sits below the price.
- **Variants on the card:** on desktop, the choices open as a strip at the bottom of the image. The product stays visible while your customers choose.
- **Promo tile on phones:** no empty space remains next to it or next to the last product. If the rows don't add up, it spans both columns.
- **Empty cart:** the packs start on the left, below the heading.

### December 26, 2026 – Ninety improvements to blocks and sections

**Please check**
- **Spacing between sections:** if two sections share the same background, only the larger of the two spacings counts between them, so pages get a little shorter. To go back: turn off Theme settings → “Layout” →
  **“Single spacing between sections with the same background”**.
- **New styles** only apply to newly added blocks and the theme’s templates. Your existing blocks stay as they are until you change their “Style”.
- **Product media:** landscape photos now fill their tile instead of standing between two empty strips. Packs stay whole. The focal point in Shopify (Content → Files) decides which part is visible. See [Product media](06-product-page.md#product-media).
- **Quotes** are larger and use the heading font, in italics in stores that highlight words in italics. Too large or too bold? **“Font size”** and **“Font weight”** in the “Quote” and “Carousel” blocks work as before.
- **“Video” block:** videos from Shopify now also start with their cover image and a large play button. The **“Text next to the play button”** (previously “Button label”) is now visible beside it.

**Product page and subscriptions**
- **Subscription or one-time purchase as tabs:** the “Purchase options” and “Featured product” blocks have a new “Tabs” style. Both options appear side by side with price and unit price, with the delivery intervals below. It is on in the templates; existing stores keep the rows until you switch.
- **Key figures:** the number is large, the unit small next to it, the label below.
- **Variant picker:** with the “Rows” style, each pack size shows how long it lasts and what one day costs. Image tiles can show price, unit price, and number of servings (“Show prices”).
- **Quantity:** the line below the number shows how long the selected quantity lasts.
- **Linked products:** new “Color cards” style with large color areas.
- **Sticky buy bar:** on large screens with image, name, and unit price.
- **Featured product:** new “Card” style that fits pack, key figures, size, purchase option, and button on one screen.
- **Fill bar with reserve:** The bar below the purchase options, in the cart, in the facts label and in the “Fill bar” block now shows the whole pack: dark until the next delivery, light for what is left then. There is nothing to set up; for custom values there is a “Reserve text” field.
- **Calculators you can read:** “At 2 cups per day, one pack lasts 25 days.” Your customers change the number inside the sentence. The savings calculator shows one large number with two bars below it. With “Pack in the sentence” you write “one tub” or “one pouch”.
- **Usage, profile scales, subscription in steps and the sustainability balance** have a new look: one card instead of two panels, one row per property, the schedule first, the saving as a gap in the bar. Your content stays as it is.
- **Countdown:** Choose “Row” to show the time left in a single row. Enter the start of your offer with “Number boxes”, and a bar shows how much time is left.
- **Data sheet below the buy button:** in the templates, only rows follow the buy button: delivery, badges, then everything that opens. The supply and savings calculators and the profile scales have a “Collapsible” setting for this.
- **Delivery as a list:** stock status and delivery date share one row (“Show stock status” in the “Delivery date” block), followed by shipping costs, pickup, and “Compare”. Pickup at several locations opens a list.
- **Free shipping progress:** on product pages, the selected pack already counts, with size, subscription, and quantity; what is in the cart appears in front of it.
- **Info pop-up and legal guarantee:** new “Row” style; the info pop-up comes with a short answer and can open in place instead of in a window.
- **Badges and certificates** are small tags in the shape of your badges.
- **In existing stores:** your templates stay as you set them up. For the new layout, turn on “Collapsible” and arrange the blocks as described in the docs under “Data sheet below the buy button”.
- **Carousel:** **“Controls position”** › “In the corner” puts the arrows into a free corner of the last visible slide and shows quotes on cards with a name tag.
- **Customer voices:** **“Layout”** › “One large” sets your first voice large on the lead color, with the others in rows next to it.
- **Product media:** the slider arrows are always visible, not only on hover. Videos and 3D models show their whole image and start with a click anywhere on it.
- **Video reels:** on phones, the next video peeks in at the edge.

**Collections, cards and search**
- **Product cards:** size, price per day and subscription savings are matching lines directly above the price. Products with only one version now show their size too.
- **Collection page:** the header has a “Compact” style: name on one line, small image beside it, first products visible without scrolling. **Subcollections** can be shown as index-card tabs (“Style” → “Tabs”).
- **Filters on desktop:** in “Collection: product list” and “Search: results”, choose between the column beside the products and a bar above them.
- **Search page:** the search term is the heading and the search field at the same time. When a search only shows products, the best blog post for the term (with an image) appears in between.
- **Ingredient pages:** “Ingredient: products” can show products as rows for comparison, with amount, supply, price per day and price on one line (“Display” → “Rows”). Existing stores keep cards until you switch.
- **Often bought together:** “Display” → “Shelf” stands the packs next to each other on a board, with a checkbox on each and plus signs in between.
- **Build a set:** The bottom of the window now shows how the set fills up: one place per piece, “2 of 3”, what is still missing, the total and the button.
- **Reorder:** The packs are filled to the level that is left, with the days in large type next to them. Photos with a background keep the narrow bar.
- **Collection list:** “Display” → “Shelf” gives each collection its own shelf with name, packs and product count.
- **Shelf:** New settings “Use full width” and “Show names on the price tags”, and up to six products from a collection. Cut-out packs now always stand on the board, even if the image has a transparent margin.
- **Counter bar:** “Style” → “Shelf” stands the numbers very large on a line across the page.
- **Recently viewed:** “Display” → “Strip” shows image, name and price small in one row. New blocks start this way, your existing ones stay with cards.
- **Product recommendations and “Recently viewed”:** With only two or three cards, the heading moves to their left from 990 px.

**Cart, quick order and comparison**
- **Cart page:** every item is one row with image, quantity, price and a cross to remove it. On phones, subscription and quantity share one line.
- **Free samples** appear on the cart page as a bar above the items, one click adds the sample; “Checkout” is visible on computers without scrolling. In existing stores: turn on “Show free sample” in the “Cart: items” block and turn it off in the “Cart: summary” block.
- **Quick order list:** the product appears once, with all sizes below it. A bar at the bottom counts items and total and adds everything to the cart at once.
- **Product comparison on phones:** up to three products fit side by side without swiping, the label sits above the values, the best value is highlighted. A cross in the image removes a product.
- **Compare page:** four slots for the customer's selection and your suggested comparisons as tiles with the product images. The plus leads to all products, where every card shows the “Compare” checkbox.

**Content and journal**
- **Heading:** the eyebrow text can sit as a tab on the top edge of the section (“Eyebrow text style”). **Group:** when a card starts with a badge, it moves into a free corner and the content starts level with its neighbors. **Columns:** “Keep short column in view” keeps a short introduction visible next to a long list.
- **Buttons** with a product show the price in a large field of its own. **Numbered lists** in texts appear as steps with large numerals.
- **New “Topic list” block:** collects the headings of your FAQ blocks in a list that stays in place while scrolling and shows the current topic.
- **Team** has the “ID card” style. **Blog posts:** “List” now looks like a table of contents, and “First post large, list beside it” is new. **Blog post:** title, introduction and featured image can sit side by side. **Pages:** “Subheadings beside the text” makes long pages easier to scan.
- **Collections:** The name now sits in the free corner of the photo instead of a line below it. Long names get smaller or move below the image.
- **Product finder:** With “Show images”, your customers see the answers as image tiles. Images come from the collection or from the new field on the answer.
- **Image:** new “Caption” field.
- **Image with text:** new “Photo shape” setting. “Label” gives the photo the shape of your style, for example a paper tag with a string.
- **Icon with text:** new “Label” layout: the tile becomes a paper tag, a label row or a soft card.
- **Timeline:** Short points in time such as “Day 30” or “1” sit large on the line. From 15 characters on, dots remain.
- **Routine “Side by side”:** large product images with the step number in the corner. The image links to the product.
- **Ingredient spotlight:** With an image, the name sits in the corner of the photo.

**Forms, events, stores and origins**
- **Forms:** contact, withdrawal, cancellation and comments now appear as one sheet: the label sits inside the field, optional fields are marked, errors appear at the field.
- **Glossary:** long lists run in columns like an index. On an ingredient’s page the name stands large, with links to the previous and next entry below.
- **Events:** the next event stands large with photo and button, the others are rows that open. A new “Few left” field on the event shows the places on a tag.
- **Store locator:** the city stands large at the start, a “Route” button opens Google Maps, or Apple Maps on Apple devices, with “Call” next to it on phones. With one column each location is a row.
- **Shoppable image:** “Add all products to cart” turns legend and shopping into one list with the marker numbers. New layout “Lines: labels left and right”.
- **Origin map:** one place is always open, with image, altitude and products in the free corner of the map; a thread leads to its point, arrows browse. New: “Place shown first” and the land color “Scheme: background”.

**Header and footer**
- **Desktop menu:** the open menu item turns into an index tab and runs into the submenu without a line.
- **Packs in the menu:** with **“Show packs”** in the “Menu” block, short menus with small images show up to five products of the collection in each row. The images load when the menu opens.
- **Image tiles in the menu:** if the menu only spans the content width, seven or more items run four across; a feature without a product fills the free spot.
- **Announcement bar:** several messages share one line. If they do not fit, they take turns.
- **Breadcrumbs:** on phones, a single step back to the level above.
- **Footer:** new setting **“Position of the shop name”**: at the bottom, the name fills the full width as the last thing on the page. Long link lists run in two columns, the bottom bar has three clear rows, and the payment icons no longer sit in boxes.
- **Newsletter signup:** new style **“Line”**: the address appears large in the heading font on a line.
- **Age verification:** the minimum age stands huge next to the question.

**Motion**
- **Dimming:** Behind the cart, filters, sorting, windows and the size picker on phones, the page now darkens and brightens softly, in time with the movement in front of it.
- **Info popup and quick view** are ready after about 0.3 seconds with every motion character instead of up to a second. When closed, windows fold into their close button.
- **Size picker on product cards** rolls open from its row on computers. On phones it now slides out again as well, and so does the compare bar.
- **Page transition:** The product image also travels back into its card on the way back. With “Calm” and “Soft”, the old page leaves first, then the new one arrives, and the header stays put.
- **Comparison table:** The highlighted column runs down in one go, in dark colors too.
- **“Portion band”** finishes in about 1.5 seconds instead of just over 3.
- **Motion character “Soft”:** Surfaces with photos and text appear as a whole. With every motion character, markers in headings only sweep across the words once they are in place.
- **“Scroll story”:** The slide number rolls on like a counter.
- **Tabs:** If the new content is shorter or longer, the edge below glides to its place instead of the page jumping.
- **Paper tags** on photos swing once on hover. To turn this off: Theme settings → “Animation” → **“Hover and buttons”**.
- **Cart drawer:** It no longer opens empty. The item is there with the click, with photo, name and size; prices and the total follow as soon as the store has answered.
- **Cart:** Lines fold closed when removed and open when added instead of vanishing and appearing. The progress bar runs to its new level, and a tier changes color once the bar reaches it.
- **“Checkout”** fills with the lead color after the click until the checkout loads.
- **Product cards:** The photo answers the click right away, until the product page is there.
- **Filtering and sorting:** Cards that remain glide to their new place, new ones fade in.
- **Buttons:** On hover, the label changes color along the same edge as the button. To turn this off: Theme settings → “Animation” → **“Hover and buttons”**.
- **Purchase options:** The selected area travels between “Subscription” and “One-time purchase” and from interval to interval.
- **Gallery:** A thumbnail leads straight to its image; the images in between no longer roll past.
- **Phone menu:** It rolls down, and the announcement bar and header glide along instead of jumping. In the “Shelf” menu, the tiles of a section drop in one after another.
- **Country and language:** The list unfolds at its button in 0.2 seconds.
- **“Nordform” style:** Menu and search roll down instead of cross-fading (“Header” section → **“Animation”** is set to “Slide down”). Existing stores keep their setting.

**Fixed**
- **Page transition:** If the same product also appeared in the menu, its image did not travel.
- **Product finder on phones:** The list vanished abruptly when closed.

### December 26, 2026 – One style for every corner

**Please check**
- **Badges on the product image:** “Sale”, “Sold out” and custom badges now also appear on the first image of the product page, in “Featured product” and in the quick view. To switch this off: Theme settings →
  “Product data” → **“Badges on the product image too”**.
- **“Photo badges”** (under “Style”) now also shapes the popup, quick view, info window, menu highlight, promo tile, “Badge” block, scroll story and video reels. With “Flush in the corner”, everything there stays
  as it was. See [Badges](05-collections.md#badges).

**New**
- **Cart:** subscription and discount share one row per item; clicking it opens “Change subscription”.
- **“Build a set”:** The **“Discount as a number”** field shows the benefit on the right in the lead color, e.g. “−10%”. See [Build a set](07-cart-and-checkout.md#build-a-set).

**Changed**
- **Tabs:** The active tab merges into its panel. **Comparison table:** your column visibly lies on top. **Volume pricing:** the saving sits in a field at the edge.
- **Long product names** in “Goes well with” (cart page) and in the quick order list are shown in full.

**Fixed**
- **“Buy it now”** with the “Outline” style was filled.
- **Wide submenus** covered parts of the search and account links.
- **Search:** The “All” tab shows products, pages and articles.
- **Ingredient glossary:** “Vitamin B2” comes before “Vitamin B12”.
- **“Image with text”** across the full width: The text starts at the same edge as the rest of the page.
- **Collection list** with the “Frame” card style: no more gap below the photo, tiles in a row are the same height.
- **Pickup** with a single location is shown once, and ingredient lists no longer show servings.
- **Popup, info window and quick view** jumped to the top left corner when closing.
- **Phone:** Tapping next to the filters, sorting or size picker only closes the panel and no longer opens the product underneath.

### December 25, 2026 – Badges, subscriptions, linked products, EU requirements

**Please check**
- **Badges on product cards:** The subscription discount and details from metafields now appear below, next to the price, instead of on the photo. The
  photo makes room for “Sale”, “Sold out” and custom badges. To go back to the previous look: set **“Photo badges”** (under “Style”) to “Flush in the
  corner” and **“Tag position”** (under “Product data”) to “On the photo”. See [Badges](05-collections.md#badges).
- **“Preselect subscription”** is off in new stores and when you switch the style; Shopify recommends showing the one-time purchase when a page first
  loads. Your saved value does not change. To turn it back on: Theme settings → “Product data” → **“Preselect subscription”**.
- **Accessibility panel removed:** Shopify no longer allows themes to include features that replicate an app. If the panel was switched on in your
  store, its button disappears; an app from the Shopify App Store can replace it. The theme itself follows the settings of the device, see
  [Accessibility](13-accessibility.md).

**New**
- **Linked products:** If you list every variety (scent, flavor, color) as its own product, a metafield brings them back together: on the product page
  as a choice above the pack size and, if you like, as swatches on product cards and in quick view. Without an entry, nothing changes. Setup: [Product
  data](09-product-data.md#setting-up-linked-products).
- **“Reorder” knows what is about to run out:** With **“Show remaining supply”**, every item of the last order reads “Lasts about 8 more days” with a
  fill bar, most urgent first if you like. **“Short hint”** shows only the item that runs out next, with a button to reorder it. Your products need
  “servings per pack” for this. See [Remaining supply](07-cart-and-checkout.md#remaining-supply).
- **“Build a set” on subscription:** Turn on **“Offer set on subscription”** in the block and customers choose between a one-time purchase and your
  subscription plans for the whole set. All products and variants in the set need the same plan. See [Set on
  subscription](07-cart-and-checkout.md#set-on-subscription).
- **Prepaid subscriptions and introductory prices:** if your customers pay for several deliveries at once, or if the price changes after the first
  deliveries, the theme now says so everywhere: “€48.00 upfront for 6 deliveries”, “First delivery €8.00, then €9.00”. Comparisons always use the price
  of one delivery. See [Prepaid subscriptions](10-subscriptions.md#prepaid-subscriptions).
- **Many delivery intervals:** from five plans in a group, a drop-down replaces the long list. With several subscription groups, their names appear
  above the rows.
- **“Subscription policy” link** below the purchase options as soon as you have entered a subscription policy under Settings → Policies.
- **Contact form with your own fields:** add **“Form field”** blocks to the “Contact form” block: text, dropdown, checkbox, date, number or phone
  number. Name, phone and message can each be shown and made required. Introduction, button and the text after sending are up to you, and the
  confirmation can show the date, the time and a copy of the answers. After an error, all entries stay in place.
- **Two page templates:** `withdrawal` (“Withdraw from contract here”) and `cancellation` (“Cancel contracts here”).
- **Footer:** two highlighted links and a **“Cookie settings”** button that reopens Shopify's cookie banner. You set up both in the **“Bottom bar”**.
- **Legal guarantee (EU):** the new block shows the official EU notice on the legal guarantee in 24 languages. New stores already have it on the product
  page; in existing stores, add it yourself.
- **Handbook:** what applies since when, what the theme contributes and what it cannot do is explained under [Mandatory
  information](11-compliance.md#9-withdrawal-withdraw-from-contract-here). It is not legal advice.
- **Badges:** Three shapes, the discount in percent on the “Sale” badge (can be turned off) and **“Lead color”** for custom badges.
- **Tax note can be turned off:** Theme settings → “Product data” → **“Show tax and shipping note”** applies to the quick view, the cart and “Featured
  product”. The switch for the product page stays in the “Price” block. In Germany the note is mandatory: keep both on there.

**Changed**
- **Buy button:** with a subscription selected it reads “Add subscription to cart”, also in the sticky buy bar and in quick view.
- **Increased contrast:** Visitors who switch this on for their device see text over videos and accent areas on a calm background.
- **Quick order list:** It no longer appears for products with a single variant.

**Fixed**
- **Minimum quantities (B2B):** If stock doesn’t cover the minimum, cards, quick view, comparison, reels, “Shoppable image” and “Goes well with” no
  longer offer the purchase.
- **Subscription only:** Variants without a plan no longer show a price of 0 and can’t be chosen. Assign a plan to every variant.
- **Buying on a poor connection:** A click on “Add to cart” is no longer lost when a script fails to load.
- **“Show account”:** Turned off, the account also disappears from the mobile menu.
- **Announcement bar:** Without an announcement, no empty strip remains. In the editor you still find the bar, with a note.
- **Country and language in the announcement bar:** The editor only shows settings that work there.
- **Carousel:** Texts and forms use the full slide, and the page count is right.
- **Links:** Ctrl- or Cmd-clicking a video or “Load map” opens a new tab.
- After sending the contact form, the confirmation and the error message are no longer hidden under the sticky header.

### December 25, 2026 – Review of the whole theme

**Please check**
- **“Recently viewed”:** If your store requires consent, the theme only remembers viewed products after visitors accept in the cookie banner. Entries
  expire after 30 days. The details for your privacy policy are in [Compliance](11-compliance.md#8-what-the-theme-stores-in-the-browser).
- **“Heading level (SEO)”** now only changes the structure, never the look. If yours is not set to the default, the title now looks like the default again.
- **“Quick links” in search:** Without a choice of your own, an empty search field shows your main menu. To go without links, remove the menu from the field.
- **Empty blocks:** Collapsible content, tabs, carousels and entries without content no longer appear in the store. In the editor, a note says what is
  missing.

**New**
- **Custom Liquid and apps:** The “Custom Liquid” block is also available in the header, the footer and “Featured product”, app blocks also in tabs and
  the carousel.
- **More choices:** “Usage” now has a **“Heading level (SEO)”**; “Product comparison” and “Quick order list” offer more levels there. The “FAQ” heading
  comes in six sizes, and blog posts, collection list and team share the same four image formats.
- **Facts table “Food”:** **“Column header 2”** now applies there too, for example “Per 100 ml” for drinks.
- **Badge on menu items:** also on third-level items and in the “Shelf” mobile menu.
- **Shoppable image:** Products on sale show the old price.

**Changed**
- **Card titles:** Product and article cards no longer shorten titles. Prices and buttons in a row stay level. The routine shows full product names too.
- **Videos from YouTube and Vimeo:** In the product media too, the player only loads after a click.
- **Less data:** iPad, Safari and Firefox load smaller image files, and ingredient images on phones are sharper. Pages with many variants are smaller.
  Collection and search start with less JavaScript.
- **Product page while loading:** The purchase area no longer jumps.
- **Load pages ahead:** This now also works in language folders such as `/de`. Policies, sign-in and files such as PDFs are no longer loaded ahead.
- **Easier to tap on phones:** links in the vertically changing announcement bar and collection names in the heading.
- **Buttons on phones** no longer keep their hover color after a tap.
- **Events and store locations:** The calendar no longer goes back past the current month. Visitors from the US and the UK see distances in miles.
- **Search engines:** Unit price and old price follow the form Google expects. Shipping details only apply to your store’s country, events need a
  location, and the home page names your return policy.
- **Freshly installed:** Home page sections that only show something with your content are switched off. “Refill” (on phones) and “Pumice” have a button to all products in the hero.

**Fixed**
- **Cart:** A delivery interval that was chosen but not yet applied is no longer lost, and “Undo” always appears.
- **Pre-order:** “You save … per delivery” only appears on subscriptions.
- **Narrow phones:** Long words, button texts, large amounts, customer voices in a row and carousels no longer make the page wider than the screen.
- **Popup:** Anyone who closed it or signed up in another tab does not see it again.
- **Quick paging:** In carousels, product media and full screen, every click counts. The counter no longer jumps back and forth.
- **Product media in full screen:** The zoomed area no longer jumps at the edge. Closing returns to the right image.
- **Header on scroll:** Just below the top of the page it no longer keeps switching between large and small.
- **Forms:** Screen readers announce the confirmation after sending.
- **Menu on click:** It opens exactly below its menu item.
- **Search:** After typing on from an arrow-key selection, Enter searches for the text, not for the old suggestion.
- **Numbers and units:** “Lasts 1 day” instead of “1 days”, with the right form in every language. Amounts read “0.5 l”, “60 pc.” and “2 m²”.
- **Your own serving name:** The facts label shows your word, and the supply calculator no longer cuts off long names.
- **Product comparison:** A row with a metafield but no label now has a readable name.
- **Key figures:** The date below the supply no longer touches the value.
- **Accessibility:** The focus is visible everywhere, also in Windows contrast mode, and is no longer lost after the quick view or after copying a code. The
  “Shelf” mobile menu works entirely with the keyboard. Comment and notification forms report the result like the contact form. Screen readers no longer
  read hidden content. The chapter [Accessibility](13-accessibility.md) has been rewritten.
- **Older browsers** (Safari 16, Firefox up to 124): Country and language open in front of the menu, not behind it. The notice after adding to the cart can
  be closed on phones, and markers on the origin map lead to their details.
- **Printing:** Sticky buy bar and header no longer sit in the middle of the page.
- **Theme editor:** When you set **“Sticky header”** to “Scrolls with the page”, sticky columns sit in the right place at once, not only after reloading.

### December 25, 2026 – Pre-order, minimum quantities, set

**Changed**
- **Pre-order:** Cards, image markers, video reels and the product comparison now say “Pre-order” too. Routine, “Often bought together”, set and
  “Reorder” name it with its date in the row. Each of these orders carries the “Pre-order” property; before, only purchases from the product page
  and the quick view did. Without a date it says “Ships when available”.
- **Build a set:** It only appears when enough products can be ordered to reach the minimum. Customers cannot choose more than is in stock.
- **Subscriptions on reduced products:** The one-time price is struck through next to the subscription price everywhere. Cards, image markers, video
  reels and the product comparison showed the old, higher price there.
- **Load pages ahead:** The “Refill” preset is set to “Fully prepare”, like “Mortar” and “Pumice”. Existing stores keep their setting.

**Fixed**
- **Minimum quantities (B2B):** Set, routine, “Often bought together” and gift wrap add the minimum quantity, and the total includes it. Before,
  Shopify rejected the purchase.
- **Stock below the minimum:** The buy button on the product page says “Unavailable” and gives the reason below.

### December 24, 2026 – Buying and prices

**Changed**
- **“From” prices:** Cards, search, menu, comparison and shelf show the lowest price among the variants in stock. Shelf, empty cart and events
  add “From” when the sizes have different prices.
- **Unit price:** It now also appears on image markers, video reels, in the submenu feature, on the shelf and in the empty cart.
- **Reorder:** If less of an item is in stock than was ordered then, the list shows today’s quantity and the reason. Before, the click only led to an
  error message.
- **Subscriptions by name:** Routine and “Often bought together” name the subscription when a product is only sold as one.
- **Pre-order and try before you buy from apps:** The theme no longer treats them as subscriptions. If less than the price is due at checkout, “Due
  today” is shown.
- **“Undo” in the cart:** It stays as long as the mouse or keyboard is on it.
- **Gift card for a recipient:** A wrong email address is reported at the field right away, not only by the cart.
- **Free sample and “Build a set”:** Both only appear when something is in stock. **“Number of products”** counts only products that can be ordered.
- **Quick view:** now with the note on taxes and shipping. “plus shipping” only appears on products that are shipped.
- **Routine as tiles:** The narrow row layout names the variant that goes into the cart when **“Variants selectable”** is off.
- **Items from apps:** In the cart, warranties and engravings name their product, bundles their components. What the app locks no longer has buttons.

**Fixed**
- **Items in the cart twice:** This happened with “Add all to cart” and in the quick order list when there was too little of one item, and after a lost
  connection during a purchase.
- **Volume discount:** Changing two items in the cart in quick succession lost the second change.
- **Buy button:** The total is right with volume prices from your B2B catalog, and right after switching between one-time purchase and subscription.
- **Delivery date:** It is also right when someone returns to an open tab hours or days later.
- **Messages:** If “Undo”, gift wrap, order note or swapping a sample fails, the cart now says so.
- **Discounts with decimals:** “12.5%” now follows the notation of each language everywhere.
- **Quantity tiers:** The saving per pack only compares unit prices with the same unit.
- **After the order:** “Back” no longer shows the old cart.

### December 24, 2026 – Cards can show the refill pouch

**New**
- **Variant shown on the card:** In “Collection: product list” and “Products from collection” you choose which variant the cards show, for example “Refill
  pouch”. Image, price and buy button then belong to that variant. If the field is empty, nothing changes.

**Changed**
- **Search without results:** If nothing is selected under **“Suggestions without results (menu)”**, the collections from the main menu appear
  instead of the product types.
- **“Matches your pack”:** The hint now appears on a subscription only if the pack really lasts until the next delivery and not much longer. The
  preselected subscription stays the same.
- **Supply calculator:** If a pack lasts much longer than the longest delivery interval, it recommends a one-time purchase.
- **Savings calculator:** It appears once a variant with a subscription is selected, and says so if the subscription delivers more than is used.
- **Quantity tiers:** If the discount doesn’t apply to subscriptions, this is now stated.
- **Quick order list on phones:** Pack size and SKU are shown in full; the rows are slightly taller.
- **Facts table:** The line “Servings per pack” uses your own term, for example “Applications per pack”.
- **First image:** “All collections”, the blog and your own pages show the first image sooner, even without **“Load immediately”**. If you turned
  the setting on for an image, that image still comes first.
- **Filters, sorting and “Load more”:** The store now reloads only the product list instead of the whole page.
- **Collection page on phones:** The image behind the heading loads in a suitable size instead of full size. With a vertically changing
  announcement bar or a centered header, the page appears sooner.

**Fixed**
- **Micrograms:** In capital letters, “µg” turned into “MG”. This affected, for example, dosages in small headings.
- **Videos:** Still images were blurry.
- **Long words on phones:** Names in the routine and titles were split in the middle of a word or without need.
- **Store locator:** The example in the search field matches your locations. Links to directions work reliably.
- **Look:** full-width images without rounded corners, quotes in columns, cut-off letters in large titles.
- **Quantities at checkout:** Customers who removed an item from the cart and went straight to checkout could get wrong quantities for the remaining items.
- **Checkout on iPhone and Mac:** Right after a change in the cart, the button led back to the cart in Safari instead of to checkout.
- **Links on iPhone and Mac:** Customers who changed a size, filter or quantity and tapped a link right away did not reach it in Safari.
- **“Back” to the product page:** The selected size was not always the one that ended up in the cart.
- **“Subscribe and save X” in the cart:** With a quantity discount, the stated saving was too high. It now compares with the price currently paid.
- **Discounts with decimals:** Quantity tiers with “12.5%” are now calculated exactly; before, 12% applied.
- **Two buy blocks on one page:** Each button uses the quantity next to it.
- **Thumbnails:** The page scrolls again while the mouse or finger is on them.
- **Keyboard:** The buy button on cards shows when it is focused. In the phone menu with the “Shelf” layout, the space bar opens and closes each tab.
- **Promo tile:** The link no longer changes color on hover. The fill in the buy button on cards sits exactly on the button.

### December 23, 2026 – Bug hunt across the theme, less JavaScript

**Changed**
- **Account on phones:** An account icon now sits next to the cart on phones, too. Long store names get smaller to make room;
  on very narrow phones the cart shows a bag instead of the word.
- **“Image with text”:** In narrow columns and in the carousel, the image now sits above the text instead of next to it.
- **Price without purchase options:** If a page has no **“Purchase options”** block, it shows the one-time price, even if a
  subscription is preselected. The amount now matches the cart.
- **Quantity tiers:** **“Preselected tier”** now also works when the quantity field is on.
- **Count in the collection header:** It always shows the size of the collection. The count after filtering is above the grid.
- **Less JavaScript on load:** The product page loads about 40% less JavaScript at the start. Fullscreen, quick view,
  options on product cards and the country and language selectors load only when someone reaches for them.
- **Cart drawer:** It opens faster. The store loads its contents only when someone reaches for or opens the cart; until
  then, gray areas show briefly.
- **Quantity fields:** “+” now goes to the next valid quantity everywhere, even if the number typed in doesn’t match the
  increment. In the quick order list, “+” is locked at the maximum quantity.
- **Custom scripts:** If a script of your own reads the items in the cart drawer, it finds them only after the drawer opens.
- **Theme editor:** Labels and hints reviewed and improved in eleven languages. Your settings keep their values.
- **Safari:** Pages with product cards (collection, search, home page) load, filter, and sort much faster on iPhone, iPad, and
  Mac. The look stays the same.
- **Collections in the heading with image:** On phones, the collection image now loads before the product images.
- **Background video:** Load time measurements now reliably count the still image as the largest image, not the video that
  starts later.
- **Search page:** Screen readers can tell the search field on the page from the one in the header.

**Fixed**
- **Phone menu:** After scrolling, it could no longer be closed in Chrome.
- **Cart:** Quick clicks on “+” and “−”, half-typed numbers and the note no longer get lost when the store responds slowly.
  “Check out” now also waits for the gift wrap.
- **Volume discount:** Quantity tiers and the buy button round to the cent exactly like the cart.
- **Subscription-only products:** They can now be bought without the “Purchase options” block, too.
- **Collections:** The page responds right away while filtering. Sorting keeps filters and brand, and loaded products stay.
- **Cards:** Quick view opens with the selected size. **“Blend product photos on white into the
  background”** now works with the second image.
- **Narrow phones:** The cart page and long product names no longer make the page wider than the screen.
- **Sections with an app block or “Custom Liquid”:** They no longer disappear in the store.
- **Tabs:** A link to a question opens the right tab, and a video with sound stops when you switch tabs.
- **Events, store locator, supply calculator, countdown, facts label:** several wrong values in rare cases.
- **Search engines:** Descriptions show characters such as the apostrophe correctly again.
- **Variant and quantity changes:** They now really load only the sections they need and are noticeably faster. Until now,
  the whole page was loaded anyway.
- **No double purchase after a connection error:** Another click on “Add to cart” could add the same item a second time.

### December 22, 2026 – Faster add to cart, faster pages

**Changed**
- **Cart opens right away:** “Add to cart” opens the cart drawer with the click, showing a short “adding” line. If it
  doesn’t work (for example, sold out), the message appears there and next to the buy button.
- **Less data:** Changing variants, adding to the cart and changing quantities load only the sections they need instead
  of the whole page.
- **Scrolling:** Pages scroll more smoothly, especially when the header doesn’t stick.
- **Ready sooner:** On slow connections page features such as the gallery, variant picker and buy button are ready
  earlier. Next to a header that shrinks while scrolling, columns that scroll along (such as the gallery) sit about 7 pixels lower.
- **Animations:** Pages now load only the motion they need. Look and settings stay the same.
- **Images:** Product pages and product cards load better-fitting image sizes, above all on desktop and on iPhones. Search
  loads the first results right away, “Recently viewed” only when someone scrolls near it.
- **Second image on hover:** It now loads only on devices with a mouse.
- **“Back to top”:** on desktop, too, the button now only appears when scrolling up and no longer covers links while reading.
- **Customer voices:** new entries start without stars. Saved values stay as they are.
- **Theme editor:** The same setting now has the same label in every block. Your values stay, only the label changes, for
  example:
  - **“Show image”** and **“Show description”** everywhere instead of “Image”, “Show images” or “Description”.
  - **Header:** “Logo” instead of “Logo image”, “Show country/region selector” and “Show language selector” as in the
    footer.
  - **Customer voices:** “Layout” instead of “Display”. **Collection list:** “Number of collections” instead of
    “Maximum number”.
  - **Scroll story:** “Eyebrow text” instead of “Label”, “Media position” instead of “Image (desktop)”.
    **Window view:** “Layout on phones” instead of “On mobile”.

**New**
- **Subscription in steps:** The example schedule can now count in days. For plans such as “every 30 days”, set
  **“Interval unit”** to “Days” and **“Interval in days”** to 30. Existing blocks keep counting in weeks.

**Fixed**
- **Background video on phones:** The still image appears at full size right away instead of as a narrow strip first.
- **Menu and cart right after loading:** If someone taps right away, they no longer appear unstyled for a moment; they
  open as soon as their styling has loaded. The search field in the header shows at full width right away on desktop.
- **Mega menu:** Clicking a menu item no longer closes the menu you just opened with the mouse.
- **Cart without a response:** If the store doesn’t respond, a message appears after 20 seconds and further changes
  remain possible.
- **Variant changes, filters and quick view without a response:** If the store doesn’t respond for 20 seconds, the regular
  page opens instead of the area loading endlessly.
- **Long words in headings** are now hyphenated even if your font loads after the page is built.

### December 19, 2026 – Product finder as a sentence: older browsers, faster first image

**Improved**
- **Older browsers** (Safari and iOS 16.4 to 16.x, Firefox 115 to 124): the answer lists in the sentence stayed
  open there and could not be used. They are now closed and open on click as a panel below the tag – on phones
  too, where newer browsers show a sheet from the bottom. Nothing changes in newer browsers.
- **Without JavaScript**, Safari 16.4 now shows the questions as a form as well.
- **Faster first image:** when the sentence is the main heading at the top of the page (heading level **H1**), the
  image next to the sentence and the image of the first match load right away instead of lazily. With any other
  level everything stays as it was.
- **Accessibility:** with H1, an invisible subheading “Results” stands before the matches so that no heading level
  is skipped.

**Fixed**
- Hero made of two halves over a background video: in Firefox before version 121 the space for the pause button
  appeared twice.

### December 14, 2026 – Portion band and figures from the product

**New**
- **“Portion band” block:** shows a pack as a row of portions – used ones empty, the rest full, the next one in a
  “Today” frame. With your own images (empty and full) or, without images, as a drawn scoop. An image can stand at
  the end, e.g. the next pack. On load the portions empty once, one after another; with “reduce motion” the final
  state shows at once. See [Sections and blocks](03-sections-and-blocks.md).
- **Counter bar:** a counter can take its value from a product – how long it lasts, price per day or serving, or
  the same price with a subscription (**“Value from”**). “Columns on mobile” now also offers 3.
- **Button:** with a **“Product”** chosen, the button can show its price or its subscription price with delivery
  interval after the label (**“Price after the label”**). Without a link of its own it leads to the product.

Existing counters and buttons stay as they are.

### December 14, 2026 – Product finder as a sentence

**New**
- **Product finder → “Display”: “Sentence”.** The questions form one sentence in the heading, each answer is a
  tag that opens a list, and matching products appear right below. You write the sentence yourself and put `[1]`,
  `[2]`, `[3]` where the first, second and third question belong, for example
  `I’m looking for something [1], [2], ready in [3].` Optionally an image on the right with a “Best match” tag.
- **Question → “Preselected answer”:** number of the answer that is selected on load. Empty: the first one in the
  sentence, none in the “Steps” display.
- The shape of the tags follows **Theme settings → Style → Price tag** (“Plate” or “Hang tag”).

Existing product finders stay as they are: the default is “Steps”.

### December 14, 2026 – Two-half hero, routine as tiles

New options, all switched off or defaulting to the previous look. Existing stores do not change.

**New**
- **Columns → “Spacing between columns”: “None”.** The columns touch, e.g. two colored halves.
- **Group → “Background opacity”** (with its own color scheme): below 100 %, the section's background image or video
  shows through in the group's color. Check that text stays readable over your image.
- **Group → “Alignment on mobile”** and **“Name for screen readers”.**
- **Heading → “Additional text for screen readers”** and **“Hide from screen readers”** (with “Normal text”): for a
  headline that runs across two blocks and is still read out as one heading.
- **Routine with products → layout “Tiles with large image”**, plus **“Variants selectable”**, **“Button label”**,
  **“Show total in the button”** and **“Show cheapest pack per use”**. Each step can have its own **“Image”**.
  Details: [Product page → Routine with products](06-product-page.md#routine-with-products).

### December 14, 2026 – Small fixes

**Fixed**
- **Cart on phones:** Note, delivery date and gift options no longer show a sign when open – the same as when closed.
  On desktop the plus/minus or the chevron stays.
- **Older browsers:** On collection and search pages, Safari before version 17 kept the “Sort by” sheet fixed at the
  bottom of the screen; it now shows only the usual dropdown. In the “Shelf” mobile menu, Firefox before version 121
  showed an extra bar in the footer.

### December 13, 2026 – Prices that keep their promise

**New**
- **Quantity tiers – where the discount applies** (block “Quantity tiers”): “Discount also applies to subscriptions”
  and “Discount only for variants”. The block now only shows a discount where your discount actually applies in the
  cart. **Please check:** if your automatic discount does not apply to subscriptions, or only to some variants, set
  that here. Default: as before (discount shown everywhere).

**Fixed**
- **Product cards:** When a card shows a preselected size with “Add to cart”, it shows the price of exactly that
  size – no longer “From …” of the smallest one.
- **Quick order:** Quantities above stock or the maximum are limited right away, with a message on the row.
- **Build a set:** The progress bar is only full once enough different products are selected; the disabled button
  stays readable when tapped.
- **Cart:** The frame around “Just added” follows the card radius (with round corners it was an ellipse); “Free
  sample unlocked” is no longer cut off in long languages on mobile.
- **Collections in the heading (mobile):** Umlaut dots in multi-line titles stay visible.
- **Product comparison (mobile):** Two products fit side by side; long words break at the syllable.
- **Card style “Tile”:** The lines of the size picker end at the card.

### December 13, 2026 – Fixes

**New**
- **Blend product photos on white into the background** (Theme settings › Product cards): The white of your packshots
  takes on the colour of the section and the photos fill their frame without a margin – in product cards, product rows
  (“Frequently bought together”, “Shop the look”) and the hotspot list. Only for photos on white; scenes and coloured
  photos would be tinted. Default: off.

**Fixed**
- **Product card badges** sit slightly inset with rounded corners and are no longer cut off by the curve.
- **Product rows on mobile:** The variant selector sits in the same place next to the name for every product.
- **Cart:** “Just added” is more visible – a dashed frame around the line, the label centred on the bottom line. It no
  longer appears when several products are added at once (bundle, routine, “Add all to cart”).

**Please check**
- **Accordion:** Several entries can now be open at the same time (“Only one open” is off by default and in the
  included templates). For the previous behaviour, turn on “Only one open” in the Accordion block – the clicked entry
  no longer jumps.

### December 13, 2026 – More data for search engines and AI assistants, faster buy area

- **Reach and price per unit, machine-readable:** The product’s structured data now states how long a pack lasts, what it costs per day or serving, and which subscription plans exist. Search engines keep showing the one-time price.
- **Collection pages** describe themselves as a product list with the products shown, in the order shown.
- **Product videos** appear in the structured data (up to three per product).
- **Description in search results:** Products and collections without a description of their own get a sentence built from their data instead of the general shop description. Your own descriptions stay as they are.
- **Loading speed:** On product and collection pages the stylesheet for title, price and buy button loads first; stylesheets and scripts for content further down wait.

None of this changes how the shop looks. There are no new settings.

### December 12, 2026 – Settings reviewed: merged, extended, tidied up

We went through the settings of all blocks and sections. Several switches have become one field each, the editor hides
fields that have no effect, and there are new options for layout, cards and the header. The included templates look
the same as before, and every new default matches the previous look. If you changed one of the following settings in
your store, please go through the items under “Please check”.

**Please check**
- **Alignment of Heading, Text, Countdown and Counter bar:** “Use group alignment” is gone. Instead, **“Alignment”**
  has the new value **“Same as group”** (default). Blocks where you once changed the alignment and set it back to
  “Left” are now fixed to the left and no longer follow the group: choose “Same as group” there. The same applies to
  blocks **inside a group** with their own alignment “Center” or “Right”: with the checkbox on (default) they used to
  follow the group, now they stay centered or right-aligned – choose “Same as group” if they should follow the group.
  Outside a group nothing changes. (Added on December 14.)
- **Footer, column headings:** “Font”, “Size”, “Bold” and “Uppercase” are one field, **“Style”**: “Label” (default, as
  before), “Heading” or “Plain”. The color remains a separate field. If you had changed font, size, bold or uppercase,
  the footer shows “Label” again – even if your choice matched “Heading” exactly: choose the style again.
- **Section → Accent, strength:** “Intensity”, “Size” and “Opacity” are one field, **“Strength”**: “Subtle”, “Medium”
  (default, as before) or “Strong”. Sections with adjusted sliders show “Medium”: choose the strength again.
- **Section → Accent, animation:** “Animate” and “Animation style” are one field, **“Animation”**: “None” (default),
  “Fade in”, “Parallax” or “Moving elements”. For sections where you had turned “Animate” on or off, choose the
  animation once again.
- **Logo:** “Size logo by”, “Logo width” and “Logo size when sticky” are gone. The logo always follows the height. If
  “Size logo by” was set to “Width (previous)”, the heights 32 px (desktop) and 28 px (mobile and when sticky) now
  apply: set “Logo height on desktop”, “Logo height on mobile” and “Logo height when sticky”.
- **Feature in submenu:** you now create the feature only as a **“Submenu feature”** block inside the “Menu” block. If
  you had entered content, product, collection, image, heading, link, eyebrow text or “Only for these menu items”
  directly in the “Menu” block, add a “Submenu feature” block for it (one per menu item). The meaning of a block with
  an empty “Menu item” is new as well: it applies to all submenus without their own feature; before, it was not shown
  in the store. Only “Position” stays in the “Menu” block. This also applies to the **header shipped with the theme**
  up to this update: its product with the label “Neu im Sortiment” sat directly in the “Menu” block and is missing after the
  update until you add a “Submenu feature” block. (Added on December 14.)
- **Key figures on cards:** “Show key figures (serving, servings)” now appears once under Theme settings → “Product
  data” and applies to the collection page, “Products from collection” and search together. Off by default. If you had
  turned key figures on for a list or never touched the field, the line is missing now: turn it on in the theme
  settings. Per list, you can only differ with “Card detail”.
- **Product lists, card detail:** one field, **“Card detail”**, replaces “Show profile scales”, “Show unit price”,
  “Show ‘Compare’ checkbox” and “Show supply bar”: “As in theme settings” (default), “Compact” (no profile scales,
  “Compare” or key figures) or “Minimal” (image, title, price and unit price only). Applies to “Collection: product list”, “Products from
  collection”, “Search: results”, “Product finder”, “Ingredient: products”, “Recently viewed” and “Product
  recommendations”. Lists where you had turned off one of the four switches show the full card again: choose “Compact”
  or “Minimal” there. The unit price stays visible at every level (legally required price indication), even where it
  was turned off before.
- **Tile background:** the field now appears once on the block instead of on every tile: “Benefit list (USPs)”,
  “Counter bar”, “Timeline”, “Routine with products”, “Ingredients: spotlight” and “Video reels”. If you had chosen a
  background on individual tiles, choose it again on the block; it then applies to all tiles. “Icon with text” keeps
  its own field.
- **Collection: header:** “Show collection image” and “Image source” are one field, **“Image”**: “No image”,
  “Collection image (otherwise custom image)” (default) or “Always custom image”. **The “Collection” template shipped
  with the theme had the image turned off as well:** after the update, collection pages with an image show it above
  the product list. To keep the previous look, choose “No image” in the “Collection” template (and in templates of
  your own where you had turned it off). (Corrected on December 14.)
- **Product finder:** “Vertical alignment” per answer is gone. Instead, **“Answer alignment (vertical)”** is set once
  on the question and applies to all its answers. Set differing values again on the question.
- **Pre-order:** the field “Metafield: expected ship date (pre-order)” in the “Buy buttons” block is gone. The
  metafield is now only set under Theme settings → “Product data” (default `custom.preorder_date`) and applies to the
  product page and the quick view. If you had entered a different metafield in the block, enter it there.
- **New defaults:** “Only one entry open at a time” is on in “Collapsible content” (reverted on December 13: off by
  default again). Location names in the location
  list are level 2 headings instead of level 3. Blocks where you never touched these fields follow the new default.

**New**
- **Product rows as a swipe row on phones:** “Layout on phones” on “Products from collection”, “Product
  recommendations” and “Recently viewed”. “Swipe row” shows one row you swipe sideways below 750 px width, with the
  next card peeking in. Home pages with several product rows become much shorter on phones. “Columns on small screens”
  only appears with “Grid”.
- **Header layout:** “Layout” on the “Header” section: “Logo left, menu next to it” (default), “Logo left, menu
  centered” or “Menu left, logo centered”. Applies from 990 px width. “Menu left, logo centered” suits short menus
  (about four items); longer menus take two lines there.
- **Product page:** **“Image / content split”** on the “Product” section (50 / 50 to 67 / 33), as on the “Featured
  product” block. **“Media position”** on both: “Right” swaps gallery and buy area; the chosen split stays. On phones
  the media stay on top.
- **Quantity tiers:** **“Preselected tier”** (smallest, second or largest tier); quantity and the total in the buy
  button follow when the page loads. **“Metafield: tiers per product”** takes a product metafield (text or list of
  text) in the same format as “Tiers”; products without the metafield keep the block’s tiers.
- **Disclosure icon:** Theme settings → “Style” → “Disclosure icon”: “Plus / minus” (default) or “Chevron”. Applies to
  accordion, FAQ, the collapsible blocks on the product page, the filters and the extra fields in the cart.
- **Image ratio of product cards:** Theme settings → “Product data” → “Product cards”: **“Image ratio”** and **“Image
  fit”** apply to all product lists without their own field: search, recommendations, “Recently viewed”, “Ingredient:
  products” and the product finder. “Collection: product list” and “Products from collection” keep their own fields.
- **Columns:** **“Split”** for two columns (33 / 67, 40 / 60, 60 / 40, 67 / 33) and **“Vertical alignment”** (equal
  height, top, middle, bottom).
- **Section and Group:** **“Visibility”**: everywhere, desktop and tablet only (750 px and up) or mobile only. The
  content is only hidden and still loads. It stays visible in the theme editor, with a note.
- **Collection and Search:** **“Width”** on the section: page width or full width. The page margin stays.
- **Collection list:** **“Columns on small screens”** (1 or 2).
- **Blog posts:** **“Image aspect ratio”** (3 : 2, 1 : 1, 4 : 5, 16 : 9).
- **Button:** **“Width”**: fit to text or full width of the column or group.

**Changed**
- **Fewer fields:** the editor hides fields that currently have no effect – for example the mega menu fields with
  “List like dropdowns”, “Collapsible” in metafield content without a heading, or “Variant selection on the card” with
  “Minimal”. Hidden fields keep their value.
- **Order:** in many blocks related fields now sit together, e.g. “Appearance (desktop)” in the “Menu” block directly
  below the menu.
- **Renamed:** in the header, the color pickers for “Background when sticky” and “Text when sticky” are now called
  “Custom background color” and “Custom text color”. In the product title, “Brand position” is now “Label line
  position”. The pre-order metafield in the theme settings is called “Metafield: expected ship date (pre-order)”; the
  value is kept.

**Fixed**
- **Window view:** “Load immediately (section at the top)” only applies with an image or video, not with color or
  pattern.
- **Countdown:** the text after the end only appears with a one-time end.
- **Variant picker:** “Tiles without border” no longer applies in the “Rows” style.
- **Quantity tiers:** the heading can contain highlighted words (`[[word]]`).
- **Custom Liquid:** the anchor is cleaned up as in all sections.

### December 8, 2026 – Decisions before the release

**New**
- **Image on mobile:** In Window view and Image with text you can choose a separate image for phones, e.g. a portrait
  one. Phones load only this image, desktops only the existing one. If you leave the field empty, nothing changes.

**Fixed**
- **Line price in the cart:** After a quantity change, the line price rolls as quickly as the other prices again.

**Changed**
- **Free samples:** A sample's product page (€0, product in the sample collection) no longer has a quantity field;
  the button adds one sample to the cart.
- **Breadcrumbs:** Without a metafield and without a collection in the address, the breadcrumb shows the collection
  with the alphabetically first handle (collections with an image first), no longer the first by title. It is now the
  same in every language. **Please check:** To show a specific collection, set the “Parent collection” metafield.

### December 7, 2026 – Functional test

**Fixed**
- **Gallery without JavaScript:** With “Thumbnails left”, the product image was tiny on desktop without JavaScript. It
  now appears as large as with JavaScript.
- **Long collection names:** In the “Collections in the heading” style, long names wrap instead of making the page
  scroll sideways.
- **Sorting:** The sort field shows the order the collection is actually sorted by.
- **Ratings for search engines:** Stars only appear in the structured data when the product page also shows them
  (title with rating or the “Rating” block), as Google requires.
- **Store name and price for search engines:** An “&” in the store name appears correctly in the structured data; link
  previews of a product page show the price of the displayed variant.

- **Subscription products with variants without a subscription:** If the selected variant offers no subscription, the
  “Purchase option” block with only “One-time purchase” and a duplicate price no longer appears. If the product requires
  a subscription and the variant has none, it is marked “Unavailable”.
- **Free samples:** At price 0 there is no “Buy it now” any more, which bypassed the sample threshold.
- **Theme editor:** The announcement bar, product finder and popup respond as expected after moving sections and when
  selecting blocks; the language selector in the announcement bar appears only once.
- **Long texts:** Long variant values and pack sizes (product page, product card, “Frequently bought together”)
  wrap instead of being cut off or widening the page on mobile. On pages in Arabic, Hebrew, Persian and Urdu, numbers
  and units as well as prices appear in the right order.
- **Search:** If it only finds hidden free samples, the “no results” note with suggestions appears.
- **Without JavaScript:** Reels show their still image instead of a dark area. Controls that do nothing without
  JavaScript (quantity −/+, selects in “Routine” and “Frequently bought together”) are hidden then.
- **Mobile buy bar for sold-out products:** leads to the “Notify me” form instead of showing a disabled button. Without
  that form it does not appear.

**Please check**
- **Email address for search engines:** Without an entry in Theme settings › Structured data › “Email for customer
  inquiries”, no email address appears in the data for search engines any more (before: the store email, often a
  private one). Enter the address there if it should appear.

### December 7, 2026 – Product page loading time

**Improved**
- **“Preselect subscription” without reloading:** The product page and “Featured product” come from the server with the
  preselected subscription – price, button and buy bar show the subscription right away, the page no longer reloads
  itself. Without JavaScript the subscription now also goes into the cart (before: one-time purchase).
- **Gallery:** The image of the selected variant is in view immediately in Chrome and Edge, not only once the gallery
  script runs. On a slow connection the main image appears several seconds earlier.
- **Fonts:** With the “Italic” highlight, the “Tube” fill level sets its text in the same italic style as the
  highlight. The shop loads one font file less (about 95 kB with Fraunces).
- **Rating stars:** no longer use embedded graphics; they look the same. Collection pages get about 30 kB smaller.
  Custom CSS that targets the stars as SVG needs updating.
- **Gallery:** On phones with AR, the “View in your space” button is there right away; content below no longer
  shifts. Shopify loads the AR part only once the button comes into view.

### December 6, 2026 – Review and visual check of the three demo shops

**Fixed**
- **Product gallery:** “Grid”, “Stacked”, “Mosaic” and thumbnails “Left” or “Right” now also apply on desktop with a narrow page
  width (1200 px). Before, the gallery stayed a swipe strip there and only the first of several media was visible.
- **Product card:** With cut-out product images the first image showed through under the second one on hover. The
  line under the card image is back on all cards, also without the variant picker in the image. In rounded styles the card footer follows the
  corners of the card.
- **Collections in the heading or as chips:** If the collection is not in the chosen menu, the heading shows only the
  title; chips show only the collections of the menu (before: all menu items).
- **Quantity field:** no separate frame around the number in rounded styles.
- **Announcement bar:** no cut-off arrow on phones when only one text is shown.
- **Search:** no stray line next to the close button (“expanded”); long placeholders end with “…”; the reach is a
  full sentence in all languages.
- **Newsletter:** gap between field and button in rounded styles.
- **Mobile menu:** tiles with padding around title and text.
- **Product page:** The total in the buy button follows a switch between one-time purchase and subscription when a
  quantity tier is selected.
- **Cart:** The page no longer jumps to the note on load.

**Changed** (decisions after the visual check)
- **Cart drawer:** more compact – “Remove” sits to the right of the product name and lines have less padding; each
  line is 15–50 px shorter, depending on content. Changing the quantity keeps the line height. “Change subscription” no longer wraps onto
  two lines. The cart page is unchanged.
- **Large headings:** slightly more line height (1.08 instead of 1.0) in the display sizes. The dots over Ä, Ö and Ü no
  longer touch the line above in multi-line headings. Large headings become slightly taller.
- **Product card:** A badge always stays on one line and leaves some image free on the right. On narrow cards it gets
  tighter and, with long text, smaller (down to 11 px); only very long text ends with “…”.
- **Search “in the header”:** The search field stays visible with a long menu, a filled cart and longer translations,
  and gets narrower for it (at least 128 px). The header no longer jumps when adding to the cart. Menu items in the
  “Filled” style move slightly closer when space is tight.
- **Milde demo:** Hero heading one size smaller, wider text column – both buttons are on the first screen.
- **Dropdowns as pills:** With round fields (Flakon style), the value and label of the sort order and the
  country/language selector move in around the curve; before, the start of the value was cut off.
- **Search “expand” and “in the header”:** The results card rounds its corners like the style and, with cards in the
  “Tile” style, has a soft shadow. In the Etikett style it stays square with an offset shadow.
- **Image with hotspots:** List entries have side padding; the number no longer touches the frame of the shown entry.
  The frame rounds like the style.
- **Search “expand”:** Menu items covered by the expanded field are hidden completely instead of cut off.
  Suggestions, collections and pages have a heading on desktop as on mobile. Arrow down follows the visible order of
  the results; one Escape closes the results and collapses the field.
- **Search page:** No sort order without results; only one line below the tabs. Tip: Otherwise the chips under
  “No results” show all product types of the shop (including “Gift card”) – choose your own menu under “Suggestions
  without results (menu)” in the “Search: results” block.
- **Cart:** The arrow after “Subscribe and save …” no longer wraps onto a line of its own. For free samples, the
  buttons in a row line up, and “10 g” stays together. The reached progress bar no longer shows small edges at its
  round ends.
- **Quick view:** The quantity field has “−” and “+” as on the product page.
- **Product page:** In “Routine with products” and “Set contents (bundle)” the price is now emphasised, with the
  unit price below as in “Often bought together”; in the routine the unit price rolls along when the size changes. In the set builder with two
  columns, the neighbouring column starts at the top and stays visible while scrolling. The “Ingredients: spotlight”
  heading no longer leaves a gap next to a taller column. The line under tabs ends flush with the content. The gallery
  counter sits above the video controls.
- **Motion:** Filter groups, the plan selection in the cart, gift options, delivery date and note open as smoothly as
  the other accordions. Rating stars fill faster (240 ms at most).
- **Milde (Flakon):** Below the breadcrumbs of the product page, the spacing now matches the other styles; an
  accordion directly below product details no longer shows a double line. For your own shop: in the “Product”
  section, set “Spacing above and below” to “Small”.
- **Hyphenation:** Promotion tiles and large headings only hyphenate a word when it does not fit on the line by
  itself. Table headers only hyphenate long words and keep at least four letters per part.
- **Pack sizes:** In “Routine with products” the selector sits below image and name across the full width. In
  product cards, long values (“Bottle 300 ml”) wrap instead of ending in “…”. In “Often bought together” the
  dropdown sits below the image on phones.
- **Number and unit:** “70–80 °C”, “2 g / 250 ml” in the “Usage” block, the date “Dec 22” in the metrics and variant
  names such as “300 ml” no longer break between number and unit. When a product has only one value, the chip is as
  wide as its text.
- **Footer:** Payment icons spread evenly across rows; none sits alone in the last row.
- **Product grid:** With a promotion tile in the row, cards without a “Makes” line no longer have a gap. In the
  “Tile” card style, the price lines up with title and rules, and the compare-at price has some space above the price.
- **Option chips:** 40 px tall on phones and evenly spaced; the selected chip is no longer bold.
- **Menu:** In the mega menu, the product count follows a wrapped title. In the mobile menu, “Show all” is left out
  when a sub-item opens the same page; the Tab key reaches the menu before the logo.
- **Blog:** A separator sits between blog name and date; the rules under post cards line up. The eyebrow above the
  blog title is left out when it says the same.
- **Ingredients:** A single last card spans the full width on phones.

### December 5, 2026 – Firefox 115

**Fixed**
- In Firefox 115 (ESR) the close button of the search panel was missing on desktop, the rating above the name overlapped
  the product name, and “Highlight differences” in the product comparison, the names in the quick order list and the
  country menu on phones were missing their styling. All now look as in other browsers.

### December 5, 2026 – Cart tag, headings, page transition

**Fixed** (only with a motion character, except for the page transition)
- **“Just added” tag** now only marks the item added last. Before, with “Notification” as the cart type, on the cart
  page and after adding another item from the open cart drawer, every item added before carried it too. If a customer
  adds the same item again while the drawer is open, the tag appears again with its motion.
- **Headings:** Descenders (g, p, y, j) are no longer cut off until the end of the build-up and no longer jump back at
  the end; they show as soon as their line has arrived. Visible mostly with “As typed” as the heading case and in
  Fraunces or Jost.
- **Page transition “Rise” and “Slide”:** The “Animation tempo” now also applies to the product image that moves from
  the card into the gallery (before, it always ran at the same speed).

### December 4, 2026 – Animation tempo, fast feedback

**New**
- **“Animation tempo”** (Theme settings › Animation): “Slow”, “Medium” or “Fast” for everything that appears while
  scrolling and for the page transition. “Medium” is the previous tempo and the default – your store looks the same
  after the update. “Fast” takes about half as long, “Slow” about one and a half times as long.

**Changed** (only with a motion character; “Standard (as before)” is unchanged apart from the animation tempo)
- **Feedback is as fast again as before the doubling,** whatever the animation tempo: confirmation in the buy button,
  cart counter, rolling prices when the plan, size or quantity changes, delivery details, the fill bar when it changes,
  quantity tiers, sticky buy bar and “Back to top”, tabs, carousel, calculators, and errors and success in the contact
  form and newsletter.
- **“Add to cart”:** The button no longer turns grey while waiting; a small bar shows that the store is working. The cart
  drawer shows the item right away (the lines no longer build up one after another), and the subtotal rolls at once.
- **Stars** appear together with the number and fill right afterwards in one sweep (before, the number briefly stood
  next to empty or half-filled stars).
- **No animation takes longer than 4 seconds** from appearing to its final state.

**Fixed** (only with a motion character)
- The frame of the facts panel and the tags on the shelf were complete only seconds after the motion had ended.
- Headings with several lines briefly lay over the content below while building up (for example the fill bar of the
  timeline); in Safari, headings outside sections jumped in height while building up.
- Cart: after a quantity change the line moved (the “Just added” tag disappeared, “each” appeared from two items on, in
  Safari the line jumped when the numbers stopped rolling). The tag now stays while the drawer is open; “each” sits to
  the right of “Remove”.

### December 3, 2026 – Small texts, fill bar marks, right to left

**Fixed**
- **Marks below the fill bar** no longer run past the bar (e.g. “Day 21: next bag” at 84% on phones). A mark now sits proportionally at its position: left-aligned at the start, centered in the middle, right-aligned at the end.
- **Corner radius “20” (style Flakon):** price tags on the shelf, image tiles of the size picker and the fields of the supply calculator no longer cut off text. Tags and image tiles are rounded like cards instead of as a pill, the fields indent their text a little further.
- **Key figures:** labels only break between words, no longer in the middle of a word (“APPLICATIO / N”). In narrow cells on phones the label is slightly smaller for that (not below 11 px).
- **Supply calculator:** if the label of the number field (“Number of daily doses”) does not fit next to the period selector, the two fields stack instead of shortening the label.
- **“Frequently bought together”:** the name of the product being viewed is shown in full; “This item” now sits next to the variant instead of before the name.
- With a motion character: rolling prices keep the right digit order in right-to-left languages, and after clicking a jump link the sections further down appear with their motion again.

**Changed**
- **Sticky buy bar on phones:** the purchase type (“90 capsules · Every 30 days · 10% off”) now spans the full width of the bar, with price and button below. Before, it was shortened next to the button (“90 CAPSULES · EVERY 30…”). The bar gets about 15 px taller. On desktop it is unchanged.

### December 3, 2026 – Compact product card shows the subscription price

**Changed**
- **Product cards without variant selection** (section switch “Variant selection on the card” off or theme setting “Choose variants on the card” off) for products with several variants: with “Preselect subscription” on, or for subscription-only products, the card now shows the subscription price (one-time price struck through, unit price and price per day or serving at the subscription price) – the same amount the quick view shows after “Add to cart”. Before, the card showed the one-time price (e.g. €10.90) and the quick view then the preselected subscription at €9.27. The button still reads “Add to cart”, because it only opens the quick view. Cards with a “From …” price are unchanged. Previous look: turn off “Preselect subscription” (Theme settings › Product data, or the product's metafield); card and quick view then show the one-time price.

### December 3, 2026 – Rolling prices and purchase form

**Fixed**
- With a motion character, rolling prices briefly showed wrong characters: a doubled currency sign (“€€8.42”) when a price gains a digit, and letters instead of the price on product cards with a size picker. Even when the store answers again while a price is rolling, it now rolls cleanly to the new amount.
- When switching plans, the rolling number in the add-to-cart button stopped after a fraction of a second and jumped to the new price, because the purchase form was rebuilt with every answer from the store. It now stays in place; only what changed is updated.
- Anyone who raised the quantity, picked a quantity break or entered a gift card recipient right after switching plan or size lost that input as soon as the store answered (the cart then got the old quantity). These inputs are now kept.

### December 3, 2026 – Hover and closing fast again, fixes

**Changed** (only with a motion character; “Standard (as before)” stays unchanged)
- **Hover, closing and loading run as fast as before the doubling again:** cards on hover and the hover fill of buttons (“Calm” 384 ms instead of 768 ms, “Soft” 510 ms instead of 1020 ms, buttons with “Cut” 180 ms), closing the newsletter pop-up, age verification, info pop-up, quick view and country/language (“Cut” 261 ms, “Calm” 420 ms, “Soft” 520 ms) and the loading bar (one run half as long). They respond to an input and are therefore not doubled. Opening dialogs and all other gestures stay twice as long.

**Fixed** (only with a motion character)
- Printing: headings, paragraphs, images and videos further down the page were missing from the printout unless you had scrolled to the end first.
- Headings outside sections (e.g. product page, blog post) turned briefly transparent while appearing; they now only slide in from the edge, as in sections.
- Country and language picker in older browsers (Safari 16.4 to 16.x, Firefox 115 to 124): the open list stayed invisible with “Calm” and “Soft” and sat too high with “Cut”. There it now opens without motion.
- “Load more” and quick view buttons with “Hover and buttons”: with the mouse on the button while it was loading, its label could not be read (text in the color of the background). The button now keeps its hover color, the loading bar runs on top.

### December 3, 2026 – Quick buy with subscription in hotspots, reels and comparison

**Fixed**
- **Subscription-only products:** hotspots (“Shoppable image”), video reels and the product comparison now show the subscription price in quick buy (one-time price struck through) and the button “Subscribe” – like the product card. Before, they showed the one-time price and “Add to cart”, but the cart then held the subscription at the subscription price (e.g. €24.90 shown, €22.41 in the cart). In the product comparison, unit price, price per day or serving and the “Lowest” label follow the subscription price. Products with one-time purchase and products with several variants (“Choose options”) are unchanged.

**Changed**
- Template “Collection with the collection image in the header” (`collection.featured`): default sorting “As set in the collection” instead of “Price, low to high”. After installation, the template no longer redirects to a sorted address (one extra page request, blocked for search engines). Set a different order on the collection itself in the admin (Products › Collections › collection › Sort).

### December 3, 2026 – Cards and search show the same pack

**Fixed**
- **Supply on the card matches the price:** when a product card shows the subscription price of a size (subscription preselected), supply and key figures now refer to that size as well. Before, products with a cheaper size without subscription (e.g. a travel size) took them from that size, such as “12 days” next to the price of the large bottle.
- **Search suggestions follow “Price on the card”:** with the setting on “Preselected variant”, predictive search and the suggestions in the header show its price and unit price like the cards, no longer “From …” of the cheapest size (e.g. a sample).
- On narrow cards, the “Add to cart” button of a card without size picker now shows the short form for long labels (German “Dazu +”) also when a subscription is preselected, like the other cards in the same row.
- Home page after installing: example amounts have no currency sign (“0.00 a day” instead of “$0.00 a day”).

### December 3, 2026 – Prices roll everywhere

**Changed** (only with a motion character; “Standard (as before)” stays unchanged)
- **Every price that changes rolls:** not only on the product page and in the cart, but also in “Frequently bought together” (also when you pick another size above), the routine, the bundle, quick view and quick order, on product cards with a size picker, in the free-shipping progress and in the calculators. All amounts of one change roll together; prices that appear new simply show up. With “Reduce motion” and in the theme editor they change without motion; screen readers read the real amount as before.
- Fixed: “Frequently bought together” did not always follow another size in the product form (the price of its own line and the total stayed).

### December 3, 2026 – Purchase area folds open, motion twice as long

**Please check** (only with a motion character; “Standard (as before)” stays unchanged)
- **All gestures of the motion character take twice as long** (provisional, approval still pending): sections, shelf, panel, fill bar, rolling numbers (Etikett 560 ms instead of 280 ms), line changes, confirmation in the add-to-cart button, dialogs, sticky buy bar, images, videos, cards, tabs, carousel and page transition. With “Cut”, a section is complete after about 1.8 s instead of 0.9 s. Hovering over cards and the hover fill of buttons belong to the motion character and take twice as long as well; other hover effects (links, fields), focus and waiting times (the store's answer, sending a quantity change, how long “Added” stays) remain the same. There is no setting for the previous length; “Intensity: Subtle” shortens it by about a seventh, “Standard (as before)” turns the motion character off entirely.

**Changed**
- With a motion character: when switching between one-time purchase and a plan, the fill bar and supply note fold open or closed right after the click instead of jumping. If the add-to-cart button sits at the bottom edge, the page scrolls along so it stays in view. With “Reduce motion”, the area changes at once.

**Fixed**
- The sticky buy bar follows the add-to-cart button on slow devices too while the purchase area folds open or closed: it sometimes stayed over the visible button or did not appear although the button had left the screen.

### December 3, 2026 – Instant plan changes

**Changed**
- **Choosing another plan takes effect at once:** the price on the add-to-cart button, price and purchase type in the sticky buy bar, the price block, the fill bar and the supply note show the new plan right after the click, without waiting for the server. Syncing with the store happens in the background. With several quick clicks, the last one wins.
- The sticky buy bar stays in place when the plan or size changes and no longer slides in again.
- Key figures no longer jump to a larger font for a moment after a change.
- With a motion character: the fill bar moves to its new level without an intermediate state. Numbers roll more evenly and visibly (Etikett 280 ms), also from plan to plan; they start as soon as the new value has been drawn.

### December 2, 2026 – Size and plan changes without stalling

**Changed** (with every animation setting, including “Standard (as before)”)
- **Changing size or plan on the product page hardly stalls any more:** new prices and details are inserted without the browser recalculating the whole page several times. On slower phones the page now freezes for a much shorter time than before.
- Focus stays on the selected size or plan (the same control); the announcement of price and availability is unchanged. The sticky buy bar no longer disappears briefly during the change.
- Only details that actually change are replaced; everything else is left untouched. Opened mandatory information stays open during the change, and with a motion character the price in the visible sticky buy bar rolls as well.

### December 2, 2026 – Calmer numbers and images

**Changed** (only with a motion character; “Standard (as before)” is unchanged)
- **Smoother size and plan changes:** rolling numbers now cost hardly any processing time, so the page no longer stalls because of the motion. All numbers of one change roll at the same time and settle within half a second; numbers outside the visible area show the new value right away. Key figures keep their size while rolling, the purchase area keeps its height.
- **Images without bounce:** with “Cut”, the image of a product card (and of a line in the cart drawer) is uncovered from below in one go instead of being set in with a bounce. Images that load later appear in one go instead of in steps with “Cut”, and only move if they are in the visible area when they load. Dialogs and the packs on the shelf still settle briefly.

### December 2, 2026 – Cards, page changes, tabs, calculators, carousel and hero

**New**
- With a motion character and “Hover and buttons”, **cards and tiles respond on hover** (“Cut” jumps into an offset, “Calm” and “Soft” lift slightly); the hover color of buttons slides in per motion character, carousel arrows give when pressed. See [Animation](08-animation.md#motion-character).
- **Page transition per motion character:** hard cut (“Cut”), the new page lifts (“Calm”) or fades in slightly enlarged (“Soft”). The product image still travels into the gallery.
- **Tabs, calculators and carousel** move per motion character: the line travels to the new tab, calculator results and the carousel page number roll, with “Cut” the carousel jumps hard and sets the slides in.
- **The shelf in the hero greets once per visit**, shortly after loading; nothing is hidden for it.

**Please check**
- With “Standard (as before)” nothing changes. With a motion character, only “No transition” applies under “Page transition”; the kind (crossfade, rise, slide) is set by the motion character. In the Pumice style “Hover and buttons” is now on (applies to new installs; your saved setting stays).

### December 2, 2026 – States in motion

**New**
- **Loading as a bar** when a motion character is chosen: filtering, sorting, paging, “Load more”, quick view, product finder, recommendations and cart show a bar at the top edge; the area stays readable (before, it faded). See [Animation](08-animation.md#motion-character).
- **Images, dialogs, videos, sticky buy bar, “Back to top” and announcement bar** move per motion character: the placeholder gives way when an image loads, one gesture for opening and closing all dialogs, a transition from the still image into the video, the bars appear and disappear, messages change as a line.

**Please check**
- With “Standard (as before)” nothing changes. Recommendations and cart recommendations now tell screen readers that they are loading (aria-busy); this is only visible with a motion character.

### December 2, 2026 – Numbers in motion

**New**
- **Numbers roll** when a motion character is chosen: price, unit price, supply and price per day when the size or purchase option changes, quantity tier totals, subtotal and line price in the cart, the countdown and the number in the quantity field. Delivery date, pickup and stock change as a line, and the chosen quantity tier snaps into place. See [Animation](08-animation.md#motion-character).
- **The quantity field shows its limits** (in every motion character): at the smallest quantity “−” is locked, at the largest “+”. In the cart “−” stays available (it removes the item).

**Please check**
- With a motion character, changing the size loads without fading the page (the numbers move by themselves). With “Standard (as before)” this is unchanged; only the lock in the quantity field is added there.

### December 2, 2026 – Feedback when buying

**New**
- **The buy button confirms by itself** when a motion character is chosen: on the product card, the product page and in the sticky buy bar it briefly shows a check mark and “Added” on the lead color after adding – only once the store has accepted the item. The cart counter rolls to the new number, the drawer builds up its lines and marks the new one “Just added”, the subtotal rolls. Contact form and newsletter show errors and success in the motion character. See [Animation](08-animation.md#motion-character).

**Please check**
- Stores on the motion character “Standard (as before)” are not affected. With a character, the cart reloads after a change without fading the page (counter and drawer move by themselves). If you don't want the confirmation: set “Motion character” to “Standard (as before)”.

### December 2, 2026 – Signature elements in motion

**New**
- **Shelf, facts panel, fill bars, stars and scales build up** when a motion character is chosen: the shelf sets board, packs, price tags and finally the gap one after another, the facts panel is drawn open and its main value counts up, the fill bar grows and moves to the new level when the plan, size or quantity changes, stars and scales fill. See [Animation](08-animation.md#motion-character).

**Changed**
- With a motion character, key figures, timelines, routine steps and benefits appear entry by entry instead of fading in; body text and small headings outside sections (product page, blog) come out of an edge instead of being drawn open. On product, cart and blog pages these elements now also build up when only “Reveal sections” is on.

**Please check**
- Stores on the motion character “Standard (as before)” are not affected. If you chose a character and want no motion on the product page: turn off “Reveal sections” and set “Text animation” to “Headings only” or “Off”.

### December 2, 2026 – Motion character

**New**
- **“Motion character”** (Theme settings → “Animation”): gives scroll motion the feel of the style – “Cut – sharp and fast” (Label), “Calm” (Counter) or “Soft” (Flacon). Sections build up in a fixed order (heading, main element, text and button), headings line by line, text is never shown half-transparent (except with “Soft”), product cards rise row by row, in the comparison table only the highlight draws in, and the footer builds up too. A section is complete after about one second. See [Animation](08-animation.md#motion-character).

**Please check**
- Your store stays on “Standard (as before)” after the update; nothing changes until you choose a character. The styles (presets) come with their character: installing a style gives you its character. In the Flacon style, “Intensity” is now “Normal” instead of “Expressive” (the “Soft” character is already slower). To keep the previous behavior: set “Motion character” to “Standard (as before)”.

### December 1, 2026 – Main menu at medium window widths

**Fixed**
- **Main menu on one line:** between about 1,150 and 1,440 px window width (e.g. 1,280 px), a menu with six items next to the logo, country/language, search, account and cart wrapped onto a second line. Now the items first move closer together and the text shrinks smoothly (never below 14 px) before the menu wraps. At 1,440 px and wider nothing changes. Nothing gets larger than before – a menu that fitted on one line still does.
- **Current menu item (“Underline on hover” link style):** the arrow now sits inside the lead-color label instead of sticking out to the right, and the item's text sits on one line with the other items (before: slightly higher). The label reaches to the middle of the gap to its neighbor.

### December 1, 2026 – Sorting, savings calculator, facts table, menu

**Fixed**
- **Facts table when switching sizes:** “Servings per pack” in every facts table now follows the selected size without reloading the page – also with several facts tables on one page. Before, the value of the starting size stayed.
- **Highlighted menu items on dark and yellow color schemes** (schemes 4 and 5 of all styles): without a color of your own they now use the surface's text color on highlighted surfaces – the mega menu on hover and the active link, the badge in the “Filled (like buttons)” link style – instead of the accent color (before: yellow on yellow in scheme 4). A brand color or custom color you picked stays.
- **Theme editor:** with a different “Default sorting” in the “Collection: product list” block, the preview no longer reloads to the sorted address; it shows the collection's own sorting. Nothing changes in your store.

**Changed**
- **Note on “Default sorting”:** now recommends setting the sorting on the collection in the admin and says why: Shopify's robots.txt blocks sorted addresses for search engines, so the collection can drop out of search results. If you use a different sorting in the block: set the sorting on the collection (Products › Collections › collection › Sort) and choose “As set in the collection” in the block.
- **Savings calculator:** the note below the result (“Show estimate note”) now also says that packs beyond your subscription deliveries are counted at the one-time price. The calculation itself is unchanged.

### December 1, 2026 – Prices with your own money format everywhere

**Fixed**
- **Prices with HTML in the money format** (e.g. `<span class=money>${{amount}}</span>` for currency apps): texts with an amount in them now show the price correctly too – “From …” on cards, in search, on hotspots, reels and in the product comparison, price per day and unit price, per-item prices (quantity tiers, quantity price breaks), “You save … per delivery”, bundle savings, in the cart “… each”, “Subscribe and save …”, “… more for free shipping” and the other tiers, gift wrap, and the original value on the gift card. Before, the tags showed as text there (“<span class=money>…”). Product names and your own tier names are still shown as text.

**Please check**
- These texts have new keys ending in `_html` (e.g. `products.card.from_price_html` instead of `products.card.from_price`), same wording. If you changed one of them under Online Store → Themes → … → **Edit default theme content**, enter your version for the new key. The old keys are kept.

### December 1, 2026 – Review: installation, prices with your own money format, Mortar preset

**Fixed**
- **Prices with HTML in the money format** (Shopify admin: Settings › General › Store currency › Change formatting, e.g. `<span class=money>${{amount}}</span>` for currency apps): shelf tags, the shelf in the empty cart and the footer of the facts label now show the price correctly. Before, the tags showed as text on the tag (“<span class=money>…”). Your own text on tags and in the footer is still shown as text.
- **Home page after installing** (all three presets): packs on the shelf no longer have a fixed tag – once you choose products, every pack shows its price per day or price from the product data. Before, one of four packs had a fixed example price that stayed even after you chose a product. Example prices on the home page are now all placeholders (“$0.00”).

**Changed**
- **Mortar preset:** “Card tag” is set to “Subscription discount” instead of “Metafield”. The brewing details came from metafields (`custom.brew_temperature`, `custom.brew_time`) that a new store doesn't have, so cards showed no tag. To show brewing details: Theme settings › Product data › Card tag: “Metafield”, then enter your own metafields under “Tag metafields”. Existing stores keep their saved setting.
- **Example text of new blocks without a currency symbol:** the gap on the shelf suggests “0.81 a day”, a new row of the facts label “0.90” (before “€0.81 a day” and “€0.90”, also in stores selling in dollars or pounds). Saved text stays.

### December 1, 2026 – Review: search engine data, header, long values, loading

**Fixed**
- **Product price in search engines:** the structured data now lists only the one-time price for each variant. Before, subscription prices were listed as equal offers, and Google could show the subscription price as the product price. Subscription-only products list the price of the first plan.
- **Products with many variants:** the structured data lists at most the first 25 variants (admin order) and sits at the end of the page instead of in the head before the stylesheets. Before, 50 variants with three subscription plans added about 300 kB that loaded before the first paint.
- **Header on dark and yellow color schemes** (scheme 4 and 5 of all styles): text on highlighted areas – menu style “Filled (like buttons)” on hover and when open, the active link in the mega menu, search suggestions, country selector and “Next” in the mobile menu – is now readable (before white on yellow). Tiles in the mobile menu: the title uses the lead color only where it stands out enough, otherwise the tile’s text color; the description text is easier to read.
- **Long values in the facts label and the shelf:** a long value in the large last row of the facts label (e.g. “1 234,56 Kč”) no longer sticks out of the label, and the label next to it is no longer split into single letters. Values on shelf tags and in the gap never get smaller than 14 px (before down to about 6 px); if there is not enough room, they wrap to two lines.

**Please check**
- **Shelf on phones:** long tag values like “€0.81 a day” now show at 14 px on two lines instead of tiny on one. Shorter values (“€0.81”) stay on one line. For one line, shorten the text under “Price tag” › “Value” of the pack or gap.
- **Long values in the last row of the facts label** appear slightly smaller than before so they fit in any heading font. Short values like “€0.81” are unchanged.

### December 1, 2026 – Review: compare-at price, subscription discount, checkout, servings per size

**Fixed**
- **Compare-at price on subscription products:** the “One-time purchase” row of the purchase options now shows the variant’s compare-at price struck through next to the price. Before, it was missing on the product page because the price row is hidden on subscription products.
- **Subscription discount in percent is the same everywhere:** for plans with price stages (“10%, 15% from the 4th delivery”), product card, product page, cart and product comparison now all show the discount from the first delivery (−10%). Before, card and comparison showed the highest stage and the cart the last one.
- **“Check out” in the cart drawer right after changing a quantity:** the new quantity now reaches the cart before checkout opens. Before, it could get lost if “Check out” was clicked within half a second of “+” or “−”.
- **Servings per size:** data table, structured data for search engines and the metrics row of the product card show the servings of the selected size (variant metafield) instead of the product’s servings for every size. As everywhere: if a larger pack has no metafield of its own, no number is shown rather than a wrong one.
- **Servings per day as a decimal** (metafield type “Decimal”, e.g. 2.0, with “Count reach in: Servings”): fill bars show whole numbers (“40 cups left”), before “40.0 cups left”.

**Changed**
- **Price per day on product cards with “Preselect subscription”:** when the card shows the subscription price, “… per day” is calculated with it too (also after a size change on the card). Before, the subscription price stood next to a price per day based on the one-time price.

### December 1, 2026 – Review: quick add, cart, fill bar, text areas

**Fixed**
- **Double click on “Add to cart”** (product card, quick view, “Goes well with”, hotspots, video reels, product comparison): adds only one item. A second click while the item is being added is ignored – as on the product page.
- **Quantity in the cart:** clearing the quantity field right after pressing “+” could remove the line by accident. Now only the counted quantity is sent; an empty field changes nothing.
- **Fill bar with text** (“Fill bar” block, facts label, purchase options, timeline, calculator): if the filled part is shorter than the text, the overflowing part now uses the text color on the background instead of the lead color – before it was hard to read and invisible on dark color schemes.

**Changed**
- **Quick add on product cards with “Preselect subscription”:** when “Add to cart” adds the subscription, the card now shows the subscription price (one-time price struck through) and the button reads “Subscribe” – before, it showed the one-time price although the subscription was added. Also after changing the size on the card. Unchanged without “Preselect subscription”.
- **Multi-line text fields** (contact form, order note, gift message) with “Layout” › “Corners” › “Input fields”: “Pill” (Pumice style): rounded by at most 20 px instead of oval; single-line fields stay pills. Other settings are unchanged.

### December 1, 2026 – Numbers after a change (review M2, M3, M4, M7)

**Fixed**
- **Card with size picker:** after a click on another size, the supply bar and the price per day show the values of that size (Magnesium “180”: “Lasts 45 days”, €0.78 per day) instead of those of the starting size. If a size has no servings, both disappear until a size with values is chosen.
- **Facts label and “Fill bar” block** use the subscription plan the customer picks (“45 days’ supply”, “Day 60: next delivery”) instead of always the preselected plan; the facts label’s “With subscription” row shows the price of the chosen plan. Without a choice the preselected plan applies as before; a facts label with a fixed product keeps it.
- **Fill bar and facts label after a size change:** now appear even if the starting size has no values (before, only after reloading the page).
- **Cart, “Lasts … days” for several packs:** multiplies by the quantity first and rounds down afterwards (two packs of 45 servings at 2 a day: 45 days, before 44).

### December 1, 2026 – Code review: quantity, calculators, quick view, header, focus

**Changed**
- **Quantity after a variant change:** if the new variant has a minimum quantity, an increment or little stock left, the entered quantity adjusts (e.g. 4 → 6 with a minimum of 6, 6 → 2 with 2 in stock) and screen readers hear the note. Before, the old quantity stayed and the purchase failed.
- **Supply calculator:** the recommended delivery interval is calculated in whole days, like the supply shown and the preselection in the purchase options. Example 77 servings, 3 a day: calculator and purchase options now both recommend 14 days (before, the calculator recommended 4 weeks).
- **Savings calculator:** “Subscription” counts only as many subscription deliveries as the plan delivers in a year (365 days ÷ delivery interval); what the plan does not deliver counts at the one-time price. Example pack lasts 22 days, plan every 30 days, €24.90, −10 %: savings €29.88 instead of €42.33. The one-time purchase is still based on usage.
- **Quick view:** if two products are clicked quickly one after the other, the quick view shows the last one clicked, and focus returns to that button on close.
- **Header “Show on scroll up”:** while keyboard focus is in the header, it no longer hides when scrolling down; if focus moves into the hidden header, it appears.
- **Focus ring on lead-color areas:** in color schemes 4 and 5 the focus ring was invisible on lead-color areas (mega menu highlight, mobile menu head, facts label, calculator result, popup and age check head, highlighted column in the comparison). It now uses the text color of the area.

### December 1, 2026 – Phase 10: price per unit, cards, journal, shelf, “Often bought together”

**Changed**
- **Price per unit below one cent:** if the price per day or per serving rounds to €0.00 (e.g. drops or tabs in large packs), the card, shelf, key figures, facts label and product comparison leave it out instead of showing “€0.00 per day”. The facts label then shows the price per day without the subscription row.
- **Rating on narrow cards** (two columns on phones): the number of reviews (“(128)”) is hidden so stars and price per day take two lines instead of three. Screen readers still hear the number.
- **Blog posts “First post double width”:** on phones (one column) the first post uses the same title style as the others; the large heading appears only when it is wider than the others.
- **Facts table in columns:** ends with its content instead of stretching to the height of the neighbouring column.
- **Shelf gap:** the lines above and below the value keep a distance from the dashed frame; with long words their font gets slightly smaller instead of breaking the word.
- **“Often bought together” and “Shop the look”:** if a row’s variant buttons do not fit its width, the row shows the dropdown instead of cutting values off. “Build a set” is unchanged.

## 0.9.0 – November 2026

First complete version of all pages and core features.

### November 30, 2026 – Visual review: line breaks, tags, header

**New**
- **Theme settings → “Product data” → “Price on the card”:** “Lowest-priced variant” (default, as before) or “Preselected variant” – price, supply and price per unit of the variant that “Add to cart” adds. See [Collections](05-collections.md#price-on-the-card). The Refill and Mortar presets use “Preselected variant” (new installs only).

**Changed**
- **Card subscription tag:** if the plans have different discounts, the tag shows the discount of the preselected plan (“Subscribe −10%”), or “Subscribe up to −15%” without a preselection – before, always the highest (“Subscribe −15%”), even when the preselected plan gives 10%.
- **Quick add on narrow cards:** a short form (e.g. German “Dazu +”) when the full label does not fit on one line (screen readers hear the full label).
- **Shelf:** the gap text no longer breaks words; the font follows the longest word, and if the space is not enough the gap grows taller (board and tags stay on one line). A tag value stays on one line and gets smaller when it is long.
- **Heading with a link in a “side by side” group** (e.g. “Bestsellers” with “All products →”): if the longest word does not fit next to the link, the link moves below instead of the word being broken.
- **Timeline “Steps”** on phones: the time column is as wide as the longest entry (“Anytime”); words are not broken.
- **Savings calculator** in narrow columns: one-time and subscription side by side, the saving below across the full width.
- **Facts label:** the value of the last row never wraps and is smaller in narrow labels.
- **Purchase options:** marks under the fill bar on two lines in narrow columns (today and next delivery on top, arrival below).
- **Product page with purchase options:** price per unit, calculator results and the “Often bought together” total on card stock instead of the lead color – one lead-color surface per screen. See [Product page](06-product-page.md#one-lead-color-surface-per-screen).
- **Cart page on phones:** the bar with subtotal and “Checkout” appears from one item on, right below it.
- **Back to top** on phones: only appears when scrolling up and no longer covers cards while reading. Unchanged on desktop.
- **Header on phones:** cart field on one line and slightly narrower, smaller gaps – longer wordmarks like “Kessel & Blatt” stay on one line.
- **Quick search on phones:** price below the name instead of next to it (it was cut off).

**Please check:** a shelf gap with long texts is now taller than the packs. Shorter texts keep it at pack height.

### November 30, 2026 – One scale for fill bars, one rule for servings

**Changed**
- **Fill bars from product data** (facts label, “Fill bar” block with source “Product”, supply calculator): the same scale as the purchase options and the cart – the whole bar is the subscription interval, the fill is the supply. If the pack runs out before the interval, a gap remains (“22 days’ supply”, mark “Day 30: next delivery”); before, it said “Refill on day 22” although delivery comes on day 30.
- **Servings with several pack sizes:** every place now applies the product's servings only to variants with the same price or to the first variant. A larger pack without its own variant metafield shows no supply and no price per day instead of a wrong value. The product comparison now shows “Price per” with differing prices too (cheapest variant, like the card).

**Please check:** products with several sizes – fill in `custom.servings_per_container` for every variant (see [Product data](09-product-data.md#key-figures-serving-price-per-day-supply-duration)).

### November 30, 2026 – Italic highlight, supply in servings, card tag from metafields, subscription per product

All four settings are new and default to the previous behavior; existing stores look and calculate the same. The Mortar preset uses them.

**New**
- **Theme settings → “Typography” → “Highlight style”:** “Marker” (default) or “Italic” – words in `[[…]]` in italics in the heading font, without a stroke. See [Highlighting text](03-sections-and-blocks.md#highlighting-text).
- **Theme settings → “Product data” → “Count reach in”:** “Days” (default) or “Servings” – card, mega menu, facts label, fill bar, key figures, purchase options and cart then show “Makes 50 cups” instead of “Lasts 30 days”. See [Product data](09-product-data.md#supply-in-servings-instead-of-days).
- **“Card tag”:** “Subscription discount” (default) or “Metafield” with **“Tag metafields”**, e.g. brewing details “90 °C · 3 min”. See [Badges on product cards](09-product-data.md#badges-on-product-cards).
- **“Metafield: preselect subscription”** (default `custom.subscription_default`, true or false): “Preselect subscription” per product. See [Subscriptions](10-subscriptions.md#3-preselect-subscription).

### November 30, 2026 – flacon style: Pumice preset

Applies to new installs with the Pumice preset; existing stores keep their settings and templates.

**Changed**
- **Theme settings:** “Compare” checkbox and profile scales on product cards off (compare from the product page), cart as “Drawer” instead of “Notification”, cart count “Automatic” (“Cart · 2”), text-link button underlined in ink instead of a tinted fill.
- **Home page:** shelf hero with a gap, facts label with fill bar, benefits bar, bestsellers, product finder, comparison, refill-plan timeline, “Raw materials in focus”, volume offer (switched off), FAQ, blog posts – see [Presets](02-presets.md).
- **Templates:** collection with four columns in 20 : 21, header with product count and no image, subcollections; product grids in 20 : 21; square product images; key figures below the product title; no dividers between sections; 404 page with a shelf; header with a rule, footer in fir green.

### November 30, 2026 – label style: Refill preset

Applies to new installs with the Refill preset; existing stores keep their settings and templates.

**Changed**
- **“Compare” checkbox** only appears on the product page in Refill (Theme settings → “Product data” → “‘Compare’ checkbox on product cards” off), so the cards stay short. **Cart count** “Automatic” (“Cart · 2”).
- **Templates:** collection with four columns in 20 : 21, header with product count and no image; product grids in 20 : 21; no dividers between the product page sections; 404 page on paper with a shelf; sticky header in the colors of the color scheme; key figures on the subscription page as cells.

### November 30, 2026 – label style: search, blog, pages

**New**
- **“Search: header”:** large search field with button, after a search tabs “All”, “Products”, “Pages”, “Articles”; without results the title “No results for …” in large type. New setting **“Show title”** (default on) – off shows only the search field, e.g. on the 404 page.
- **“Search: results”:** suggestions as chips when there are no results; new setting **“Suggestions without results (menu)”** (empty: the store’s product types).
- **“Blog posts” → “Layout” “First post double width”.** The default stays “Grid”.
- **“Blog post: content” → “Show reading time”** (default off). **“FAQ” → “Size”** of the heading (default “Medium” as before). **“Shelf” → “Collection”:** without packs of its own, the first three products of a collection.

**Changed**
- **Search results:** products as cards on top, pages and articles below as rows (previously mixed in the grid).
- **Blog cards** with a fine frame, date and category (first tag) in the data font, title in bold body font; the first post with “First post large” has a large title in the heading font. Topic filters as chips, the current topic in ink.
- **Blog post and page:** large title with a line for blog, date and author above it; subheadings in the text in bold body font instead of the heading font; quotes with a bar on the left; tables with a heavy line on top.
- **Contact form:** name and email always stacked; confirmation as a line with a filled square.
- **Gift card** as a facts label in the lead color (follows theme settings › Style › “Label”), large amount, QR code on a light field.

**Please check**
- **Password page:** the block’s “Heading” now appears as a small label above the store name; the store name is the large main heading (with a logo for screen readers only). Ideally shorten long headings to two or three words (“Opening soon”).

### November 30, 2026 – label style: special features

**New**
- **“Comparison row” → content “Supply (days per pack)”.** In the product comparison the best value per row gets a small label: “Lowest” for price per day or serving and for the unit price, “Lasts longest” for supply. See [Product comparison](05-collections.md#product-comparison).

**Changed**
- **Product finder:** label line, “Question 1 of 3” with a thin fill bar and the large heading on the left, the answers as rows with a checkbox on the right (description as keywords on the right); selected in the lead color with a filled box. The “Product finder” section template starts on color scheme 2 (card).
- **Product comparison:** heavy line above the table, rows with ink lines; highlighted differences in card surface and bold instead of the selection color; the “Highlight differences” switch is a square box.
- **Store locator:** search field and “Near me” in one row, selected features in ink, locations as rows with the distance large on the right, map with a frame. **Events:** date as a cell on the left (large day, small month), calendar with lines, today with a strong border, days with events marked with a square in the lead color; selected view and type in ink.
- **Origin map:** outline as a line on card, square points, the selected point in the lead color. **Video reels:** tiles with a frame, play button and full-screen buttons as ink squares. **Quick order:** total as a sticky row with a large amount, compact quantity fields. **Scroll story:** slide headings large (5xl).
- **Accessibility panel:** button as an ink square, toggles as rows with checkboxes. **“High contrast”** shows buttons in black and selection in yellow (previously blue) and now also covers the lead color, lines and body text of dark color schemes.
- **Image with hotspots:** text of the shown entry on the lead color in the matching text color.

**Please check**
- **“Window” → “Placed content” → “Panel behind the text”:** the new default is **“Solid”** (previously “None”) so text doesn’t sit freely on the image. It applies to content without a saved value; choose “None” to keep the previous look (e.g. on a color or pattern background).

### November 30, 2026 – label style: data blocks

**Changed**
- **Facts table** in the lead color like the facts label: large title above a bar, large values on the right, heavy line at the bottom. New setting **“Surface”** (“Label (lead color)” or “Paper with frame”). See [Product data](09-product-data.md#setting-up-the-facts-table).
- **Counter bar:** values in the heading font. New setting **“Style”**: “Lines” as before or “Framed cells”, plus “Last cell in the lead color”. Newly added counter bars start with cells.
- **Usage:** key values (temperature, time, amount) and steps as columns with a large number. **Supply calculator:** the supply as a cell in the lead color with a fill bar below. **Savings calculator:** savings as a cell in the lead color; the amounts stay large in narrow columns.
- **Mandatory information** and **Product safety:** label on the left, information on the right, thin lines in between (content and logic unchanged). **Ingredient glossary:** letter bar as cells, entries as rows with a large name; **profile** as a list like the mandatory information. **Profile scales:** lines in ink.

**Please check**
- **Facts table:** existing tables now appear in the lead color. Restore the previous look (light background with frame) with “Surface” → “Paper with frame”; this is also recommended when a page has several tables.
- **Counter bar:** the new default for “Label” is **“Above the value”** (previously “Below the value”). It applies to bars without a saved value; choose “Below the value” to keep the previous look.

### November 30, 2026 – label style: homepage section blocks

**New**
- **“Benefit list (USPs)” → “Style”:** “Bar with squares” and “Bar with icons” – all benefits in one row between rules, two by two on mobile. The default stays “List”.
- **“Timeline” → “Style” “Steps”** (large point in time, steps side by side) and **“Show fill bar above the entries”** with fill, maximum, text and two marks. The default stays “Line with dots” without a bar.
- **“Ingredients: spotlight” → “Columns”** (Automatic, 2, 3, 4) and **“Countdown” → “Style” “Number boxes”.** Defaults unchanged.
- **Section template “Facts label”** (heading and text on the left, label on the right). The templates “Introduction”, “Benefits with icons”, “FAQ”, “Comparison table”, “Timeline”, “Countdown”, “Ingredient spotlight”, “Product grid”, “Scrolling text”, “Logo list” and “Window view: image” have a new layout, see [Section templates](03-sections-and-blocks.md#section-templates). Existing sections do not change.

**Changed**
- **“Ingredients: spotlight”:** form and source sit above the name, the name large in the heading font.
- **“Comparison table”:** cells aligned left, values in the body font. **“Badges and certificates”:** badges as adjoining cells.
- **“Collection list”:** collection name in the heading font. **“Reorder”:** title as a small label line with order number and date.
- **“Video”:** play button as an ink box with the triangle in the lead color. **“Shoppable image”:** number in the dot in the lead color, card without shadow. **“Logo list”:** rule above and below the logos. **“Newsletter”:** field and button in one row without a gap.
- **“Group: stacked” inside “Columns”:** “Vertical alignment” now works (centered or bottom within the row).
- **Fill bar on scheme 5 (lead color):** the text in the bar uses the lead color instead of ink (it was unreadable on the ink fill).

**Please check**
- **“Scrolling text”** now uses the heading font in capitals, large, with “●” between messages (previously small in the data font). There is no setting for the previous look; shorter messages work best.
- **“Quote”:** body font instead of heading font, no rule on the left; sizes S to XL are one step larger each (M equals the former L).
- **“Popup”:** if the first block is a “Heading”, it becomes a full-width header in the lead color. If you do not want that, put a “Text” block first. **“Age verification”:** header in the lead color, “Yes” and “No” equally wide.

### November 30, 2026 – label style: cart

**Changed**
- **Cart drawer and cart page:** large header “CART · 2”, items with a subscription label, “Change subscription” next to it and a line “Lasts 30 days · Next: 12/28” with a narrow fill bar (instead of the short delivery timeline), large price next to the quantity, “Remove” as a text link. Large subtotal below a heavy rule, subscription savings as a separate line, “Checkout →” across the full width. On computers the drawer is 480 px wide. See [Cart and checkout](07-cart-and-checkout.md#cart-drawer).
- **Preferred delivery date, gift options and order note** are collapsed in one line below “Checkout” and open on click (a required date stays open while it is missing). Settings are unchanged.
- **“Subscribe and save”** on items without a subscription now names the saving in money (“Subscribe and save €1.99”) instead of a percentage.

**Please check**
- **Empty cart:** the collection under “Suggestions when empty” (“Cart: items” block) now appears as a shelf with three products instead of four product cards. Cut-out product images look best there. Search without results still shows cards.

### November 30, 2026 – label style: product page building blocks

**Changed**
- **“Often bought together”:** square checkboxes; the total stands large in a cell in the lead color next to or below the list, together with the button. See [Product page](06-product-page.md#often-bought-together).
- **“Build a set”:** below the list a cell in the lead color with “2 / 3 selected”, a fill bar, the total of the selected products and the button. **“Set contents (bundle)”:** rows like the set, saving in the lead color. See [Build a set](07-cart-and-checkout.md#build-a-set).
- **“Routine with products”:** large step numbers in the heading font, products as rows instead of small cards.
- **Quick view:** a full-width sheet from the bottom on phones, wider with the gallery on the left on desktop.
- **“Product recommendations” and “Recently viewed”:** heading as a large section title.

**Please check**
- **New defaults** (only for newly added blocks and sections; saved settings stay): “Routine with products” → “Button style” is now **Primary** (was Secondary); “Product recommendations” section → “Color scheme” is now **Scheme 2** (was Scheme 1). To restore the previous look, choose the old value.

### November 30, 2026 – “Etikett” style: product card and collection

**Changed**
- **Product cards** with a border, the name on two fixed lines, a rating | price-per-day line and a foot with a large price and “Add to cart +”; the whole foot is the button ([Product cards](05-collections.md#product-cards)). Price per day now also for products with several pack sizes.
- **Collection page:** header with a large title and the count as a label, subcollections as a scrollable row of chips, filter bar between lines, filter values as checkbox rows, fill bar above “Load more”, comparison bar on ink.

**Please check**
- **New defaults** (apply to blocks without a saved value): “Image aspect ratio” 20 : 21 instead of 1 : 1 in “Collection: product list” and “Products from collection”; “Columns on large screens” 4 instead of 3 in “Collection: product list”; color scheme of the **promo tile** Scheme 5 instead of Scheme 2.
- **Promo tiles:** at most one per twelve products. If two sit closer together, the second is hidden in the store (with a hint in the editor).

### November 29, 2026 – filled accents

**New**
- **“Style” for circles and triangles:** under “Accent”, circles and triangles can now appear **“Filled”** instead of as outlines – as solid areas in the chosen color (with subtle variations or “Single color”). The default stays “Outline”. See [Accents](08-animation.md#accents).

**Changed**
- **New installs:** all three presets now have **“Compare” on product cards** switched on (as in the demo stores). Existing stores stay unchanged.

**Fixed**
- **Product rows** (bundle, “Pairs well with”, “Shop the look”, quick order, “Order again”): the product name is at least 24 px tall so it is easy to tap on touch devices and doesn’t touch the variant picker (WCAG 2.5.8). The rows are 2 px taller as a result.

### November 28, 2026 – new accents: five shapes on the section

**New**
- **Accent on the section:** every section’s **“Accent”** group shows a geometric pattern behind the content – **waves**, **circles**, **lines**, **topography** or **triangles**, as the background or at the right or left edge. You can set the color (any color, with subtle variations or “Single color”), intensity (amount), size, opacity and an animation on scroll (fade in, parallax, moving elements). See [Accents](08-animation.md#accents).

**Please check**
- **Removed:** the “Accent” group on heading, text, button, image and “Image with text”, the **“Line art”**, **“Line animation”** and **“Free decoration”** blocks, and the section’s “Decoration” group. Goal: fewer settings, one place for accents. If you used them, those spots no longer show a motif; marked words (`[[…]]`) show the text highlight again. Choose a shape under “Accent” in the section in question.

**Demo stores**
- **Nordform:** circles at the edge of the subscription section, lines by the facts. **Kessel & Blatt:** topography behind the harvest, waves by the values. **OSTRA:** circles by the refill cycle, waves by the newsletter.

### November 27, 2026 – accents

**New**
- **Accents for headings, text and buttons:** a new **“Accent”** group in all three blocks – a ready-made line motif without a separate block. On headings and text, e.g. a circle around a word marked with `[[…]]` or a swash underneath, or below, above, beside, in a corner or behind the text; on buttons an arrow pointing at the button or a sparkle on hover. Animation (draw, float, pulse, wiggle gently) once when it comes into view, on hover or continuously; with “Reduce motion” the motif stays still. Default “No accent” – existing blocks stay unchanged. See [Accents](08-animation.md#accents).

**Changed**
- **The “Decoration” block is now called “Free decoration”** (for advanced use: freely placed motifs and your own graphics). Settings and saved blocks are unchanged.

**Demo stores**
- **Nordform:** circle around “buying new” in “Refill instead of buying new”, arrow at the “View offer” button of the subscription week.
- **Kessel & Blatt:** swash under “origin” in the hero, floating letter on “The harvest letter”.
- **OSTRA:** circle around “the bottles”, letter above “News from the bathroom”, sparkle on hover on “Discover the range”.

### November 27, 2026 – compact product cards

**New**
- **“Variant selection on the card”** in every block with product cards (“Products from collection”, also inside tabs, “Collection: product list”, “Search: results”, “Ingredient: products”, “Recently viewed”, “Product finder”, “Product recommendations” section; default on = as before). Off: cards show no option rows and are more compact; for products with several variants “Add to cart” opens quick view with the variant selection, with a single variant it adds straight to the cart. See [Compact cards](05-collections.md#compact-cards-without-variant-selection).

**Changed**
- **Theme setting “Choose variants on the card” off:** the button on cards with several variants now reads “Add to cart” instead of “Choose options” and opens quick view as before. Subscription-only products with option rows keep “Choose options”.

### November 27, 2026 – text animation

**New**
- **“Text animation speed”** (Theme settings → “Animation”): “Slow”, “Normal” (default, previous pace) or “Fast” for all text animations – headings, accents, body text and highlights, the same everywhere. See [Theme settings → Animation](08-animation.md#theme-settings-animation).
- **Timeline: “Entry animation speed”** – “Fast”, “Same as theme setting” (default), “Slow” or “Very slow” for the line, dot and text of the entries.

**Fixed**
- **Blog post:** With “All text”, the post body appeared more slowly than elsewhere – paragraphs waited for each other, counted from the start of the post, and paragraphs further down had already finished before you saw them. Now each paragraph appears as soon as it scrolls into view itself, at the same pace as any other text.

**Please check**
- **More headings build up** (text animation from “Headings only”): one rule now applies on every page – what is visible when the page loads stays still, what scrolls into view later builds up ([What builds up](08-animation.md#what-builds-up)). Newly included are headings on product and collection pages outside “Section” sections (e.g. calculators, timeline, “You might also like”), headings at level “H3”, and the small heading (label) above a heading, which used to fade in only with “All text”. Text and accents now start at the same point as the heading (slightly earlier than before). For less motion, choose “Text animation” → “Off”, or a slower or faster “Text animation speed”.

### November 27, 2026 – details and settings (merchant feedback)

**New**
- **Collection: header** with more layout options: image right, left, above the text or **as background** (with an overlay in the color scheme’s background color, 65–95%, so the text stays readable), text alignment, height (Fit content, Small, Medium, Large), own color scheme, product count and a custom image as fallback for or instead of the collection image. See [Designing the header](05-collections.md#designing-the-header).
- **Countdown:** **“Alignment”** setting (left, center, right) with “Use group alignment”, like Heading and Text.
- **Comparison table** and **Product comparison:** **“Column spacing”** and **“Row spacing”**.
- **Sold-out products** in grids show a grey, disabled **“Sold out”** button instead of no button when quick add is on; cards in a row keep the same height.

**Fixed**
- **Preferred delivery date on phones (iPhone):** the date field stuck out of the cart on the right. It now stays inside the box, and the value sits on the left like in other fields.

**Changed**
- **Variant picker “Images (variant images)”** (Featured product, product page): the image tiles sit in a grid with slightly less spacing; on phones four images per row, all the same size. On desktop the tiles keep their size.

### November 27, 2026 – “Window view” section

**New**
- **“Window view” section** (category “Media”, presets “Window view: image” and “Window view: pattern”): a window onto a background – image, video, color or a pattern in a scheme’s colors. As visitors scroll, the background stays put or moves more slowly (parallax) while the page glides over it; on iPhone too, without JavaScript. Height, width (edge to edge, with margin, page width), shape (rectangle, rounded, arch), overlay and the text color scheme are adjustable. Place content as “Placed content” at one of nine spots or freely by x/y; on mobile it can stack. With Reduce motion the background stays still. See [“Window view” section](08-animation.md#window-view-section).

**Demo stores**
- **OSTRA:** home page with a “Window view” onto the refill station after the “Three steps to a full bottle” section.

### November 27, 2026 – product rows of equal height

**Changed**
- **Product rows in Build a set, “Often bought together”, “Add all products to cart” (Shoppable image), the quick order list (mobile) and “Reorder”** now share one layout and are all the same height: name, below it the variants, below that price and unit price on one line. Variants appear as buttons in one row and are chosen with one click (before: one row per option with a pencil to expand); several options side by side, swipeable sideways with a fade at the edge when space is short. Products without a choice show the variant name there (e.g. “500 g”). With more than two options or very many or long values, a dropdown with all combinations appears instead. Product cards and quick view keep their option rows. See [Build a set](07-cart-and-checkout.md#build-a-set).
- **“Often bought together”** and “Add all products to cart” show the unit price next to the price.

**New**
- **“Display”** in the “Build a set” block and in “Shoppable image” (for “Add all products to cart”): **Rows** (default, as before) or **Tiles** – image, name (two lines), price, variants and quantity stacked, all tiles the same height, columns adapt to the available width (two side by side on mobile and in three columns).

**Fixed**
- **Shoppable image, “Add all products to cart” in one column:** the pencil icon for changing the variant sat in the middle of the row instead of right after the variant name. With the new buttons the icon is no longer used there.

**Demo stores**
- **OSTRA:** “Everything on the shelf” on the home page shows the products as tiles. Nordform (set on the subscription page) stays with rows.

### November 28, 2026 – scrollbars, announcement bar, header

**New**
- **Announcement bar → “Transition”:** “Sideways (swipe)” (default, as before) or **“Vertical (fade upwards)”** – one message at every screen width, the next one comes in from below. Optionally **“Change automatically”** with **“Time per message”** (3–10 s) and a pause button; it holds while the pointer or focus is on the bar and is off with “Reduce motion”. Arrows and horizontal swiping on phones change it too. See [Announcement bar](04-header.md#announcement-bar).
- **Carousel → “Progress indicator”:** “None” (default), “Bar” or “Dots” – subtle, below the slides.
- **Search, account, cart → “Spacing between actions”** (0–48 px, default 20 px as before).

**Changed**
- **Carousel:** the browser scrollbar is hidden (arrows, swiping, trackpad and keyboard still work). Without JavaScript it stays.
- **Cart drawer:** only one scrollbar – the list of items scrolls with a slim, subtle bar; the drawer itself no longer scrolls. The same bar is used in the mobile menu and the filters.
- **Submenus “List like dropdowns” and “Fit content, below the menu item”:** now sit right below the menu item instead of below the header; on hover nothing closes on the way into the submenu.

**Fixed**
- **Mega menu “Fit content, below the menu item”** stuck out of the window on the right on small desktops (about 1024–1280 px) and cut off the featured column. It now stays inside the window (aligned right when there is no room from the menu item on), and the columns get narrower if needed. The country/language list now also keeps the page margin.

### November 27, 2026 – line motifs

**New**
- **14 new line motifs** for “Line art”, “Decoration” and the section’s decoration layer: Circle around a word, Double underline, Zigzag line, Sparkle (three stars), Check mark in a circle, Magnifying glass, Heart, Gift, Speech bubble, **Letter** (for newsletter and contact), Calendar page with check mark, Parcel with motion lines, Fill level (the line in the jar rises while drawing) and Clock. The “Motif” list is now ordered by purpose: highlight, point out, mood, communication, structure, subscription and refills. See [Motifs by purpose](08-animation.md#accents).

**Fixed**
- **“Path with dots” with “Dot travels along”:** at the end the dot moved slightly past the last circle; it now stops exactly in its center.

**Changed**
- **Smoother curves:** “Curved arrow” has an evenly rounded loop without dents, and the arrowhead follows the direction at the end of the line. “Steam curls” curl up without a kink (the curl used to start backwards), “Contour lines” run without small corners. Shape and size stay the same otherwise.

### November 27, 2026 – endless swiping, demo content

**Fixed**
- **Announcement bar on mobile (iPhone):** after the last announcement, the first swipe sometimes left the bar where it was, and only the second swipe moved on to the first announcement. The invisible jump from the copy to the announcement now waits until the bar is really at rest (finger lifted, announcement snapped into place). No visible movement, also with “Reduce motion”.

**Demo stores**
- **Nordform:** the subscription week countdown (home page and campaign page) now runs once until December 31, 2026, 11:59 pm instead of restarting every week; the campaign terms name this date. Shorter English announcement: “Subscription week: extra 5% off”.
- **OSTRA:** removed the “Featured in” logo bar with invented magazines from the home page and the About page. The “How refilling works” highlight in the mega menu now shows the pump bottle with the refill pouch.

### November 27, 2026 – merchant feedback

**Changed**
- **Announcement bar on mobile:** text, arrow, discount code and copy button are centered, also when the announcement wraps; the code no longer starts indented on a new line, and the arrow never wraps on its own. Code and button are slightly narrower, so an announcement with a code usually fits on two lines. Several announcements can be swiped endlessly – after the last one comes the first again and vice versa – and two small arrows on the left and right do the same (usable without a swipe gesture). No automatic movement. On desktop the bar is unchanged.
- **Theme editor, “Show “Only visible in the editor” notes” turned off:** blocks without content (e.g. “Purchase options” for a product without subscription plans, “Info pop-up” without content, “Key figures” without values) no longer leave an empty gap in the preview – it looks like the store. The purchase options note “Appears when the product has subscription plans” now follows this setting too.
- **Nordform demo:** shorter announcement “Subscription week: 5% extra on first delivery”.

### November 27, 2026 – Change subscriptions in the cart, translated plan names

**New**
- **Cart: “Change subscription”.** Subscription items offer the same choice as “Switch to subscription” below the plan name: another delivery frequency or back to a one-time purchase, with “Apply”. See [Subscriptions in the cart](10-subscriptions.md#6-subscriptions-in-the-cart).
- **Theme settings → Product data → “Name subscription plans with theme text”** (off by default): shows plan names in the page language, e.g. “Every 3 weeks · 15% off”, instead of the subscription app's name. Checkout and order confirmation keep showing the app's name; how to translate it is described under [Plan names in your store's language](10-subscriptions.md#plan-names-in-your-store-s-language).

### November 27, 2026

Editor experience and backward compatibility (independent review of November 27).

**Please check**
- **Alignment of text, heading, line art, line animation, counter bar and decoration (in content):** the setting is now called **“Use group alignment”** and only has an effect when the block sits in a group. Blocks directly in a section, in columns, tabs or a carousel show their own alignment again – as before November 25. A heading you had centered earlier is centered there again. **Inside a group** these blocks keep following the group, even if they were created before November 25. If such a block was deliberately aligned differently from its group (e.g. a centered heading or centered line art in a left-aligned group), uncheck “Use group alignment”; your own alignment is saved and applies again. The block’s own alignment is now always visible. See [Group and columns](03-sections-and-blocks.md#group-and-columns).
- **Left group inside a centered or right group:** multi-line text in it now sits on the left (it used to inherit the outer group’s centering).

**New**
- **Counter bar:** own alignment can also be “End”.
- **Scrolling text:** speed “Fast”, as in the logo list.
- **Decoration:** with “Desktop only” or “Mobile only”, the theme editor shows a note in the other preview instead of nothing. New manual section [“Decoration” block](08-animation.md#accents).
- **Tile background with a custom color:** the text in the tile automatically turns black or white, whichever is easier to read.

**Changed**
- **Account in the header:** Shopify’s account component now appears in the header right away for signed-out visitors too (previously only on first hover, focus or tap). Look and behavior stay the same; Shopify now loads its sign-in scripts with the page. To keep the previous behavior, check **“Load account on demand”** in the “Search, account, cart” block. See [Account, cart](04-header.md#account-cart).
- **Editor:** “Icon with text” has the headings Icon, Content, Arrangement and Tile; “Shoppable image” consistently says “legend” (“Legend columns” only appears where it has an effect); decoration hides motif, stroke width, mirroring and repeats for your own graphic; a “Side by side” group with “Use full width” treats the hidden alignment as “left”. Info texts again say that a required delivery date hides express checkout buttons and “Buy it now”, what “Hover and buttons” does, how the carousel advances automatically and that the language selector in the announcement bar needs the “Announcement bar” section.

**Added to the record (since November 25/26, not listed before)**
- **Scroll story:** without a setting of their own, slides now switch “at once” instead of smoothly, and the page snaps to whole slides. For the previous behavior, choose “With scrolling” under “Slide change” in the section and uncheck “Snap to slides”.
- **Tabs:** the space below the text and between blocks in a tab is larger (default “medium” instead of “small”); adjustable per tab under “Bottom spacing”.
- **Spacer in a “Side by side” group:** automatically becomes horizontal space (previously height). For the old effect, set “Direction” to “Vertical (height)”.

### November 26, 2026

Review of the demo stores (phone and desktop, Chrome and Safari).

**Changed**
- **Cart:** the short delivery timeline of subscription items names its points (“Ordered”, “Delivery 2”, “Delivery 3”) and counts from the order date, like the product page. With several subscription plans, the plans are listed one below the other; interval and discount stay fully readable on phones. See [Subscriptions](10-subscriptions.md#6-subscriptions-in-the-cart).
- **Product page delivery timeline:** deliveries 2 and 3 are the order date plus the interval (before: from the first arrival) – the same dates as in the cart.
- **“Back to top” button:** on the product page on phones it only appears together with the sticky buy bar, so it never covers prices in the buy area.
- **Tabs:** if the tabs don't fit the width, they fade out at the edge – it's clear the bar scrolls.
- **Pagination** (previous, page numbers, next) is now styled everywhere: quick order, blog, comments.
- **Numbers with units** (“300 ml”, “about 15 g”) no longer break in the sticky buy bar, comparison table, key figures and cart.
- **Filters on phones:** “Show results” and “Clear all” on one line each; if they don't fit side by side, the link moves below.
- **Video reels:** fewer reels than slots per view are centered instead of leaving an empty column.
- **Search:** no second clear icon next to the close cross in Safari; the quick order paste field uses 16 px (no zoom on iPhone).

Feedback from phones (round Z, cart and product lists with checkboxes).

**New**
- **Shoppable image:** **“Show legend”** (on by default). Off: no numbered list, markers open their card on the image, on phones too. See [Sections and blocks](03-sections-and-blocks.md).
- **Cart:** if a product has several subscription plans, customers pick the plan before switching (compact choice with saving, “Apply”). See [Subscriptions](10-subscriptions.md#6-subscriptions-in-the-cart).

**Changed**
- **“Often bought together” and “Add all products to cart”:** larger images, image and title lead to the product, price at the bottom right, more compact variant choice.
- **Shoppable image:** legend without “View” – the whole entry is a link.

Feedback from phones (round Y2, collection and product page).

**New**
- **Profile scales:** **“Scale width”** (Automatic, Narrow, Full width). Dots spread across the scale, so the first and last dot sit above the end labels (“Mild” – “Brisk”). See [Product data](09-product-data.md#profile-scales).

**Changed**
- **Collection on phones:** “Filter” and “Sort by” sit side by side, the product count centered below. Unchanged on large screens.
- **Promo tile:** long button labels wrap balanced and centered.
- **Pickup in store:** “Ready for pickup at” gets a rule and more space to the line above; text and pickup time run as one paragraph.
- **Sticky buy bar:** more padding at the bottom (including the iPhone safe area).
Feedback from mobile (round Y, spacing and display).

**Changed**
- **Background video:** If the browser does not start the video on its own (e.g. an iPhone in Low Power Mode), the button appears as a play button and starts it with a tap. The iOS start button over the video is hidden. See [Sections and blocks](03-sections-and-blocks.md#the-principle).
- **Tabs:** On touch devices, the scrollbar no longer covers the bar under the selected tab; the tab row can still be swiped.
- **Page content and blog post:** Subheadings in the text stay smaller than the page title on phones.
- **Lists in centered text** are left-aligned; the list as a whole stays centered.
Feedback from mobile (round Y, cart, announcement, scrolling text).

**New**
- **Scrolling text and logo list:** the pause button is now an icon; Theme settings → “Animation” → “Scrolling text” → “Pause button” (icon or text).

**Fixed**
- **Scrolling text and logo list** did not resume after “Pause” and “Play”.
- **Announcement bar** could be scrolled vertically on phones. With a discount code it is back to two lines instead of three: “Copy” is an icon.

**Changed**
- **Cart:** with “Dot without number” the title “Cart” (drawer, cart page) now shows a bubble with the count. The subscription hint is short with an icon (“Switch to subscription”), gift options are collapsible.
Feedback from mobile (round Y, lists and small blocks).

**New**
- **Logo list:** **“Alignment”** left, center (default) or right.
- **Icon with text:** direction **“Icon beside heading, text below”**.

**Changed**
- **Build a set** and **Quick order list:** on mobile a compact row image – name and price – quantity with a larger image; the quick order list shows the price only once (also for gift card denominations).
- **Events:** the time sits on one line with the date; in the calendar the whole day with an event is tappable and jumps to the entry.

**Fixed**
- **Quick order list** with source collection: error “not paginateable” instead of the page navigation.
- **Logo list:** logos not centered on iPhone.

Feedback from the theme editor (round X, editor comfort).

**New**
- **“Reorder”** and **“Recently viewed”:** **“Show with sample data in the editor”** (off by default) – the theme editor shows sample products from your store so you can see the styling. Never in the store.

**Changed**
- Picker presets are now called **“Group: stacked”** / **“Group: side by side”** (previously “Stacked items” / “Items side by side”) and **“Info pop-up: table”**, **“Info pop-up: dosage table”**, **“Info pop-up: size chart”**. Searching for “Group” or “Info pop-up” finds them.
- Guide: [why a block can't be dragged into a group](03-sections-and-blocks.md#moving-an-existing-block-into-a-group-or-column).

Feedback from the theme editor (round X, display and layout).

**New**
- **Spacer:** **“Direction”** setting – in a “Side by side” group it automatically becomes horizontal space. See [Sections and blocks](03-sections-and-blocks.md#group-and-columns).
- **Origin map:** **“Map height”** (Automatic, Low, Medium, Tall).
- **Blog posts** (“First post large”) and **Featured product:** **“Image / content split”**, so image and text align with columns below. The default stays as before.

**Changed**
- **Parallax** now also works in Firefox and older Safari. In the “Image with text” block, “Parallax: On” also works with animations turned off (never with “Reduce motion”).
- **Shoppable image:** **“Product list columns”** (previously “Products on desktop”) with 1, 2 or 3 columns, for every layout and also for “Add all products to cart”.

### November 25, 2026

Feedback from the theme editor (round W).

**New**
- **Icons in the “Text” block:** optionally an icon above or to the left of the text – from the icon library, as a custom image or as free text (e.g. “01”, with font size, font, weight and color). **“Icon with text”** offers the same choice and aligns the icon to the top, middle or bottom of the text. See [Sections and blocks](03-sections-and-blocks.md#text).
- **Group:** horizontal alignment as buttons (left, center, right) like in Text and Heading. **“Use full width”** replaces “Spread / full width” (your setting is kept).
- **“Match group alignment”** (on by default) in “Text”, “Heading”, “Line art”, “Line animation”, “Counter bar” and “Decoration” (in content): the block takes the alignment of its group; turn it off to choose one of its own. See [Group and columns](03-sections-and-blocks.md#group-and-columns).
- **Product finder → Answer:** vertical alignment of the choices. **Shoppable image:** products in 2 columns on desktop. **Benefit list:** side by side in 2 or 3 columns, icon and text centered. **Tab:** spacing below (medium by default). **Logo list:** smooth automatic scrolling for long lists (pauses on hover, still with “reduce motion”).
- **Product cards:** profile scales (e.g. scent, texture), unit price and “Compare” can be turned off per block – in “Products from collection” (also inside tabs), “Collection: product list”, search, “Ingredient: products”, “Recently viewed”, product finder and “Product recommendations”. See [Collections](05-collections.md#product-cards).
- **“Tile background”** for reels, ingredients in the spotlight, timeline entries, routine steps, counters, benefits in the benefit list and “Icon with text”: “None” (default, as before), “Same as section background” or a custom color – so decoration does not make the text unreadable. See [Sections and blocks](03-sections-and-blocks.md#the-principle).
- **Buy buttons:** style of the “Buy it now” button – “Outline” (default), “Filled” or “Shopify default”; corners and height like the theme buttons. See [Cart and checkout](07-cart-and-checkout.md#dynamic-checkout-buttons).
- **Text highlight everywhere:** `[[…]]` now marks words in all headings and text of blocks and sections, not only in heading, text and quote. In alt text and screen reader names the brackets are removed. See [Sections and blocks](03-sections-and-blocks.md#the-principle).
- Theme setting **“Show “Only visible in the editor” notes”** (Layout → Theme editor, on by default).

**Changed**
- Without a saved setting, “Buy it now” appears as an outline instead of the Shopify default, so “Add to cart” stays the most prominent button.
- “Hover and buttons” (Theme settings → “Animation”) now also affects primary buttons such as “Add to cart”: the fill slides in on hover.
- “Line art”, “Line animation”, “Counter bar” and “Decoration” (in content) blocks created before this update now follow the alignment of their group. If such a block was deliberately aligned differently from its group (e.g. centered line art in a left-aligned group), turn off “Match group alignment”. The templates of the styles have been updated. (Since November 27 this only applies inside groups, see there.)
- The demo shops show sample reviews so the stars are visible on cards and the product page.

**Removed**
- The **“Line to cart”** effect (Theme settings → “Animation”).

**Fixed**
- Primary buttons (e.g. the cart button in the Pumice style) turned light or white on hover and became unreadable. The fill now always gets slightly darker and the text stays readable.
- A heading such as `[[Morning routine]]` showed `Morning routine<!--hl-end-->` in the preview.
- The pause button of a background video only appears when it does something (not when the browser paused the video itself or does not allow it to play).

### November 24, 2026

**New**
- Theme setting **“Cart after adding”**: drawer (as before), notification below the header or cart page. See [Cart](07-cart-and-checkout.md#cart-after-adding).
- **“Hide samples in product lists”** (on by default): free samples no longer appear in collections, search and recommendations.
- Quantity rules and volume pricing from Shopify B2B on the product page and in the cart.
- **“Line art”** block and **“Decoration”** group in the section: 13 line motifs that draw, drift, move sideways, rotate or lead a dot along as you scroll – without layout shift, still with reduced motion. See [Animation](08-animation.md#accents).

**Improved**
- Cart: changes always hit the right line, even if the cart was changed in a second tab. After “Back” in the browser the cart shows the current state. Switching to a subscription in the cart uses a plan of the selected variant; errors appear at the line. Errors without a message from Shopify show a clear notice. The “Free shipping” tier is skipped when nothing ships (e.g. gift cards only).
- **“Counter bar”** block: key figures without a product, value and label, optionally counting up when visible (never with “reduce motion”). See [Sections and blocks](03-sections-and-blocks.md).
- **Countdown** with a recurring end: every week, end of every month or every N days from a date – promotions no longer expire.
- **Blog posts**: layout “Grid”, “List” or “First post large” and a fixed number of columns.
- **Build a set**: up to 50 products with “Show more”; fixed variant per product (first available or by option value).
- Sections: width **“Narrow (reading width)”** and **“Anchor”** (also in “FAQ” and “Collapsible content”), so buttons can link to sections.
- Heading level selectable in “FAQ”, “Collapsible content”, “Timeline”, “Product finder”, tab, scroll story slide and ingredient spotlight item.
- Products from collection: **“First row images”** (Automatic / Immediately / Lazy).

**Improved**
- Ingredient glossary and “Ingredient: products” consider up to 250 entries or products (before: 50); letters with accents (É, Å) sort under their base letter.
- An ingredient description as rich text or multi-line text looks the same everywhere.
- Muted looping videos only start when motion is allowed and pause outside the viewport; Vimeo without tracking (`dnt`).
- Product gallery full screen: move the zoomed view with the arrow keys. Videos and 3D models pause when you page on.
- Empty blocks (FAQ, timeline, product finder, mandatory information) no longer show in the store; in the editor a note explains what is missing.
- Reorder: list and button use the same items; subscription-only products are marked and not added.

### November 23, 2026

**New**
- **“Supply calculator”** block: customers enter their usage per day or week and see how long a pack lasts, plus the matching subscription interval with a “Choose this interval” button. Also in the “Featured product” block (“Show supply calculator”). See [Subscriptions](10-subscriptions.md).
- **“Savings calculator”** block: subscription vs. one-time purchase projected over a year, optionally with “Less packaging” from a metafield. Shares the usage with the supply calculator.
- Both blocks in the product templates of the Refill, Mortar and Pumice styles.
- **“Profile scales”** block: properties such as taste, texture or solubility as boxes, dots or a bar (“3/5”), from the metafield `custom.profile` (JSON or text) or from entries in the editor; optionally as a short version on product cards. See [Product data](09-product-data.md#profile-scales).
- **“Routine with products”** block: steps with time, text and a linked product, total price and “Add all to cart” (sold-out products are skipped). See [Product page](06-product-page.md#routine-with-products).
- **Free sample in the cart**: choose a sample from a collection from a minimum order value; new “Free sample” tier in the progress bar, automatic removal below the threshold. See [Cart](07-cart-and-checkout.md#free-sample-in-the-cart).
- Styles: Mortar shows a taste profile and a tea ritual, Pumice texture/scent and a skincare routine, Refill solubility/taste and a morning/evening routine.

### November 22, 2026

**New**
- Header: logo sized by **height** instead of width (“Logo” block → “Size logo by”): “Logo height on desktop” (32 px), “Logo height on mobile” (28 px) and “Logo height when sticky” (28 px); the width follows the aspect ratio, so square sticky logos no longer end up too large. “Width (previous)” remains available.
- Header: search, account and cart each as “Text”, “Icon” or “Icon and text” (“Search, account, cart” block → “Display”, from 990 px; icons on mobile).
- Cart: **“Cart count”** under Theme settings → “Cart” – “Automatic” (as before), “In brackets (2)”, “Bubble with number”, “Dot without number”, “Number only”; bubble color from the color scheme or the brand colors. Same in the header, drawer title and cart page.
- Brand colors also for “Background/Text when sticky” (header) and “Highlighted menu items” (menu).
- **Buttons:** new “Tertiary” style and “Button size” (“Normal”, “Small”) in the “Button” block, scroll story slides and the “All posts” link; the tertiary button’s look (text with arrow or tinted fill, color from the scheme or brand colors) under Theme settings → “Buttons”.
- Blog posts: “All posts” link on/off, custom text, as a button with style and size.
- Footer: column heading style (color, font, size, bold, uppercase) in the “Footer” section.
- “Back to top” button: color, font, bold and size (S/M/L) under Theme settings → “Layout”.
- Product cards: “Title color on hover” also in the brand colors.
- Product cards: “Underline title on hover” and “Title color on hover” (accent, text or secondary text from the color scheme) under Theme settings → “Product data” → “Product cards”. Defaults look as before.
- Header: country and language in the new “button with list” style. New “Style” setting in the “Search, account, cart” block: “One button, two columns” (default, button “DE · EUR / DE”), “Two buttons” (like the footer), “In the announcement bar” or the previous panel. In the mobile menu, the “Country and language” field opens the same list as a sheet from the bottom.
- Menu: new “Submenu style” setting – “Automatic” (default: simple submenus as a slim list below the menu item, otherwise the mega menu), “Classic: mega menu” or “List like dropdowns”. In the mega menu, link rows without large images now get the same fill on hover.
- Theme settings **“Brand colors”**: five fixed colors (accent 1, accent 2, promotion / sale, highlight, success / seal). Blocks with a color choice – “Badge”, badge colors under “Product data”, compare-at price in the “Price” block – offer “Scheme color”, the brand colors and “Custom color”.
- **Price colors** under “Brand colors” → “Prices”: color for the sale price and the compare-at price on the product page, product cards and in the cart. The sale color only appears when a compare-at price is shown next to it; the theme corrects weak contrast per color scheme.
- “Product recommendations” section: “Spacing above and below” and “Width” like the other sections.
- Quote and carousel: “Font size” (S–XL) and “Font weight” (regular/bold) for quotes; in the carousel for all quotes, in a quote individually.
- “Ingredient spotlight”: “Line above each ingredient” toggle.
- Footer: “Countries in the selector” and “Country codes” in the “Bottom bar” block (include/exclude list like the header).

**Improved**
- Option rows (card, set, “Often bought together”, quick view): stay open after choosing until closed with × or Escape; screen readers announce the new value. New edit icon, the area behind it follows “Corners”.

**Changed**
- Refill style: color scheme 2 is now “Surface” (cool light grey for changes between sections), scheme 3 “Light blue” (quiet accent). Your own changes to the schemes are kept.

**Fixed**
- “Image with text” (e.g. the home page hero): the text panel now uses the section’s color scheme. Turn on “Own color scheme for the text panel” for a scheme of its own.
- Key figures and usage parameters: long values such as “1 level scoop” get smaller step by step and wrap if needed instead of overflowing.
- Notes that only appear in the theme editor look the same everywhere and carry the label “Only visible in the editor”.
- Promo tile: the button sits below the tile area, as tall and styled as “Add to cart” on product cards and in line with them.

### November 21, 2026

**New**
- Footer: country and language as compact buttons (“Germany · EUR €”, “English”) that open a list above them (like the header, with search from nine countries and flags; on phones as a sheet from the bottom). No “Apply” needed any more – an entry switches on click. New setting “Show flags” in the “Bottom bar” block.
- Dropdowns (sorting, variant list without JavaScript, country/language without JavaScript) in the style of the collapsibles: a filled field with a small label inside and the arrow in a light dot; phones keep the familiar system picker.
- Collapsibles in a new style (accordion, FAQ, collapsible product blocks): each entry as a panel with a plus/minus dot, tinted when open; rounding follows “Corners”, colors follow the color scheme; subtle opening animation.
- Theme setting **“Customer address form”** (Theme settings → “Language and text”): storefront texts informal (du/tu) or formal (Sie/vous/Lei/usted) in all languages with a polite form (including German, French, Italian, Spanish, Dutch, Polish, Czech, Portuguese).
- **Seven new languages** for storefront and editor texts: Dutch, Danish, Swedish, Finnish, Polish, Czech, Portuguese (Portugal) – 12 languages in total.
- Cart page on phones: a checkout bar with subtotal and “Checkout” while the items scroll past.
- Cart: subscription items with a short delivery timeline (“Today · Dec 21 · Jan 20”) and the price without subscription struck through; a “… each” unit price from quantity 2; stock limit right at the quantity field (“Only 4 items available.”).
- Status colors (success, notice, error) adapt to each color scheme and stay readable on dark schemes.
- “Featured product”: gallery as a slider with thumbnails (new default) or grid.
- “Blog posts”: “Use blog title as heading” setting.
- 404 page with a button that leads to search.
- New video blocks start with a Shopify sample video; the logo list shows a logo icon as a placeholder in the editor.

**Improved**
- Editor: about 20 settings only appear once they take effect (cart tiers, mega menu feature, promo tile, scroll story, key figures in product grids). Product card settings regrouped (“Buying from product cards”); “Image on hover” is now “Image motion on hover”.
- Live search: stays in the header only from 1200 px; below that, and when space is tight, it expands.
- Product page with two columns from tablet width, without empty space below the gallery; “Build a set” clearer on phones.
- Theme editor: selecting a popup, info popup, menu or menu tile opens it in the preview; slides and announcements scroll into view; animations never hide anything in the editor.
- Headings and card titles only hyphenate when a word doesn't fit on the line.
- Pages: consistent top spacing, blog cover image no longer cropped, blog titles at most three lines, glossary without the gap, announcements wrap onto two lines on desktop when needed, long titles shortened in cart and recommendations, two-digit countdown.
- Quote without a preset name; “Matches your pack” in text color instead of the accent color.

**Removed and changed**
- Wishlist removed (heart on product cards, product page button, header link, `wishlist` template): Shopify's Theme Store treats wishlists as app functionality. Please use a wishlist app.
- Store checks in the theme editor removed; the items are now a list under [Mandatory information](11-compliance.md#5-check-before-launch).
- The Follow on Shop button in the footer is off by default.

**Fixed**
- Country and language couldn't be opened on phones.
- An announcement bar with discount codes made the page too wide on phones.
- Duplicate heading in the “Blog posts” block.
- Gallery slider with one image, promo tile in the last column and on phones, placeholder graphics in the store for menu tiles and scroll story slides without an image.
- Cart page: “+” shows the new quantity right away.
- Theme editor: after moving a section, gallery, carousel and header reacted twice or not at all; “Only one entry open at a time” now also works on the landing page.

**Accessibility**
- Focus is never hidden under the sticky header or buy bar, and it is kept after cart changes, when removing filters and in the gallery slider.
- Filters on phones as a dialog; search as a panel closes when tabbing out and also opens with the space bar.
- Announcements for country filter results and product counts in menu links; only the current image of the gallery slider is in the tab order.
- Forms: invalid fields get a colored border, error messages are connected to their field.
- “Reduce motion” from the accessibility panel applies in all scripts (carousel, gallery, full screen view, numbers, header, page transitions).

**Loading speed**
- Secondary features (popup, countdown, set, video, scroll story and more) load when the browser is idle or on first interaction.
- The large image at the top of the home page loads first, card images below the collection image later; render-blocking CSS about two thirds smaller, the country list only loads when opened.
- Lighthouse mobile (median): home page 90, product page 89, collection 87; desktop 98–99.

### Additions from November 20–21, 2026

**Header and navigation**
- One shared panel below the header for submenus, search and country/language – no flicker when moving between menu items, with a choice of animation (“None”, “Fade in”, “Slide down”).
- Mega menu: adjustable width and columns, images on links (small or large), a feature column with a product, collection or image with link, highlighted menu items with color and badge, and click-to-open instead of hover.
- Mobile menu with levels to click through (“Back”) and image tiles before, between or after the menu items.
- Country and language in the header: flag or globe, flags in the list, a search field from nine countries, include or exclude countries by ISO code.
- Search as a panel, an expanding field or an always-visible live search; quick links and product suggestions while the field is empty.
- Announcement bar with a discount code and a “Copy” button.
- Sticky header: its own colors, a more compact height, a smaller or separate logo; more styles for menu links.

**Collections and product cards**
- Image motion on hover: subtle zoom or zoom that follows the mouse, combinable with the second image.
- Choose variants on the card (flavor, color, pack size) and add them to the cart directly.
- Promo tile in the product grid (image, text, link, color scheme, 1 or 2 columns wide).
- Infinite scroll (“Automatically on scroll”), default sorting per list, image fit and a 9 : 16 aspect ratio.
- Subcollections from a collection metafield; rating stars on cards; custom badge colors; equal-height cards with 44 px buttons.

**Product page**
- Gallery layouts “Even grid”, “Mosaic” and “Slider” with thumbnails above, below, left, right, or dots/counter.
- Full-screen gallery instead of image zoom: the image grows to fill the screen, product info slides aside, browse, zoom, close by scrolling.
- The variant image moves to the first position on change; the page no longer jumps.
- New blocks: “Rating stars” (from your reviews app's metafields), “Often bought together”, “Info pop-up” with dosage table and size chart versions, “Benefit list (USPs)”, “Metafield content”.
- “Delivery date” as a single line, “Estimated delivery by …”, with a delivery time per product; the subscription delivery timeline shows the same date as “With you”.
- Facts table: numbers roll in when first visible.
- “Featured product” as a standalone block with a switch for every part; breadcrumbs with a parent collection from a metafield or the last visited collection.
- Variant picker with variant images, three sizes, borderless tiles and “swatch only”; compare-at price color, brand position and brand link.

**Cart**
- Progress bar with up to three tiers (e.g. free shipping, sample, discount), also in other currencies.
- Recommended products automatically (Shopify recommendations), from “Recently viewed” or fixed; 1–4 products, also on the cart page.

**Animation and accessibility**
- Theme settings “Animation”: master switch, intensity, reveal sections, product rows, headings, parallax, line to cart, hover effects, four page transitions.
- “Scroll story” section with slides that blend into each other as you scroll.
- Optional accessibility panel (text size, contrast, spacing, readable font, links, focus, reading mask, reduced motion), off by default.

**Editor**
- Settings appear once they're relevant; clear subheadings in every block.
- Block picker with 13 categories, recommended blocks in product and collection, consistent names (“Cart: items” …).
- Text and label size, separate corners for buttons and input fields, “Custom text” as serving label.
- Structured data for blog posts (BlogPosting) and more organization details.

**Removed before the first release**
- Social media fields for Pinterest, Threads and LinkedIn.
- The “Product” setting in individual product blocks (use “Featured product” instead).
- The “Link: manage subscriptions” setting in the “Search, account, cart” block (the link belongs in the customer account menu).
- The image zoom window (replaced by full screen) and the three-step delivery date display (replaced by a single line).

### First version

**Design and foundations**
- Three styles: Refill (supplements), Mortar (spices, tea, coffee), Pumice (natural cosmetics, drugstore).
- Three font roles (headings, body text, data and prices), five color schemes with nine roles each, lines instead of fills.
- Fully block-based: one section for all content, 27 section templates, group and columns for your own layouts.
- Header with mega menu (product counts per collection, product teaser), mobile menu, quick search, account menu and cart drawer; footer with menus, newsletter, country/language selectors and payment icons.
- Interface texts in English, German, French, Italian and Spanish.
- Right-to-left languages (Arabic, Hebrew, Persian, Urdu): layout, cart drawer and arrows mirror automatically.
- “Shoppable image” block: show products right on a photo (lookbook).

**Buying and reordering**
- Featured product (block and section template), 3D models with “View in your space”, Shop Pay Installments below the price, gift cards sent to a recipient, dynamic checkout buttons on by default, videos and 3D in quick view too.
- Social media profiles (theme settings, “Social media” footer block, structured data), Follow on Shop button, “Custom Liquid” section, cart tax note based on your tax settings, options per cart line, password page with logo or store name, page numbers on All collections, swatches can be turned off, collection image shown by default.
- Purchase options for one-time purchase or subscription via selling plans, with savings as percentage and amount, delivery timeline and “Preselect subscription”.
- Subscription switch per cart item, “Reorder” for signed-in customers, “Manage subscriptions” link in the account menu.
- Quantity tiers (pack sizes or quantity discount), “Build a set”, set contents for fixed bundles.
- Quick add and quick view from the product card, pre-order, back-in-stock request, swatches, combined listings.
- Cart with free shipping progress, “Goes well with”, order note and gift wrap.
- Subscription interval recommended to match how long the pack lasts, with a note when the interval is too long.

**Product facts**
- Key figures with serving, price per day or serving, supply duration (“Lasts 30 days – until …”) and scale values (“3/5”).
- Industry settings: serving label, price per, facts table type, mandatory information product type.
- Facts table for supplements, food, pet food, feeding guide and custom columns.
- Mandatory information per product type with an editor checklist; product safety (GPSR) with manufacturer details from the theme settings.
- Usage and preparation with key values, trust badges with lab report, ingredient spotlight.
- Ingredient glossary with a page per ingredient, “Contained in” and an A–Z overview.
- Delivery date with cut-off time, business days and holidays; custom badges from tags and metafield.

**Pages**
- Collection and search with filters, sorting, subcollection bar and “Load more”.
- Templates for contact, FAQ, about us, landing page without navigation, ingredient glossary, accessibility statement, product (subscription), product (bundle), collection with image, blog, article, 404, password page, gift card.
- Popup for newsletter or promotions, age verification, “Back to top” button, announcement bar, countdown, marquee, carousel, video, logo list.

**Quality**
- Accessibility to WCAG 2.2 AA, tested automatically.
- Loading pages ahead (speculation rules), page transitions, prioritized loading of the first product image.
- Structured data for product groups with GTIN, unit price, subscription offers, shipping and return policies, facts table and ratings; breadcrumbs, organization, FAQ.
