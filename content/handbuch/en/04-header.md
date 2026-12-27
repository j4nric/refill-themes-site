# Header and navigation

The header is the **“Header”** section with three blocks: **“Logo”**, **“Menu”** and **“Search, account, cart”**. Above it sits the **“Announcement bar”** section. You find both at the top of the left sidebar in the theme editor (the “Header” group).

| Part | Where to set it |
|---|---|
| Color scheme, line, layout of logo and menu, scroll behavior, panel animation | “Header” section |
| Logo, logo when sticky | “Logo” block |
| Main menu, mega menu, mobile menu, highlighted menu items | “Menu” block |
| Search, account, country and language | “Search, account, cart” block |
| Notices with a link or discount code | “Announcement bar” section → “Announcement” blocks |

## One panel for everything that opens

Submenus, search and the country/language selector all open in the same area directly below the header. When a shopper moves the mouse from one menu item to the next, the panel stays put and only its content changes – nothing flickers. Escape or a click outside closes the panel and returns focus to the button that opened it.

**Header → “Drop-down panels” → “Animation”:**

| Value | Effect |
|---|---|
| “None” | The panel appears instantly. |
| “Fade in” (default) | The panel fades in softly. |
| “Slide down” | The panel grows downward from the header. |

Visitors who choose reduced motion in their operating system see no animation. Without JavaScript, submenus and the country/language selector open on click.

Panel colors are set separately: **“Menu” block → “Menu panel color scheme”** for submenus and the mobile menu, **“Search, account, cart” block → “Panels” → “Search and country/language color scheme”** for the other two panels (shown while search or country/language is turned on).

## Logo and scroll behavior

1. **“Logo” block**: **“Logo”**, **“Logo height on desktop”** (default 32 px, from a window width of 990 px) and **“Logo height on mobile”** (default 28 px). The logo always has the same height and its width follows the image’s aspect ratio. Wide wordmarks and square logo marks fit equally well. Without an image, the store name appears as text; its font size follows the logo height.
2. **“Header” section → “On scroll” → “Sticky header”**: “Scrolls with the page”, “Always visible” or “Show when scrolling up” (default).
3. As soon as the header is sticky, more settings appear below: **“Background when sticky”**, **“Text when sticky”** and **“Text and height when sticky”** (“Unchanged”, “Slightly smaller (90%)”, “Compact (80%)”).
4. In the “Logo” block under **“On scroll”**: **“Logo height when sticky”** (default 28 px, desktop and mobile) and **“Separate logo when sticky”**, for example just your logo mark. Because height counts, a square mark does not end up larger than the wordmark.

The sticky colors **“Background when sticky”** and **“Text when sticky”** each offer “Scheme color”, the brand colors or “Custom color” (default). With “Custom color”, the color picker **“Custom background color”** or **“Custom text color”** appears (empty = the color scheme’s colors; a semi-transparent background blurs the content behind it). For the text there is also **“Matching the background brand color (black/white)”**; it only applies when the background is a brand color, otherwise the color scheme is used.

**“Line below header”** turns the divider between header and page content on or off.

## Main menu and mega menu

1. Admin → **Online Store → Navigation**: create or edit your main menu. Up to three levels are supported.
2. Theme editor → **“Menu”** block → **“Menu”**: select your main menu.
3. On large screens, items with a submenu open a mega menu (the second level becomes column headings, the third level a list below each) or a slim list below the menu item – see “Submenu style”.

### Submenus

“Menu” block → **“Submenus”**:

| Setting | Effect |
|---|---|
| “Open submenus on hover” | Off: submenus open on click only. |
| “Submenu style” | **“Automatic”** (default): submenus with a single level appear as a list like the dropdowns; the mega menu stays for submenus with a third level, with “Images on links” or with a featured column. **“Classic: mega menu”**: always the mega menu. **“List like dropdowns”**: always the list (a third level is indented below). The list is a card right below the menu item: rows with a fill on hover, the current page in bold with a check mark, “Show all” at the end. Arrow keys move through the rows. “Width”, “Columns”, “Third level in the mega menu”, “Images on links”, “Image tiles for these menu items” and the feature apply to the mega menu only and are hidden with “List like dropdowns”; the animation (“Header” section) applies to both. The mobile menu stays the same. |
| “Width” | “Full page” or “Fit content, below the menu item” (a narrower panel with a border right below the menu item; if it doesn't fit there, it ends at the right page margin and the columns get narrower if needed). |
| “Columns” | “Automatic” or 2–5 columns. |
| “Third level in the mega menu” | “Always visible” (default) or “Expand on hover”: third-level links appear below their second-level link when the mouse points at it or it is reached with the Tab key; a small arrow next to the title marks them. On touch devices they stay visible. |
| “Submenu text size” | “Small”, “Medium” (default) or “Large” for second-level links in the mega menu and in the list. “Small” helps with long names. Words that are too long break with hyphenation. |
| “Show product counts” | Number of products next to collections. |
| “Images on links” | “None”, “Small, next to the title” or “Large, above the title”. Shows the image of the linked collection or product; collections without an image use their first product's image. |
| “Show packs” | Only with “Small, next to the title”: in menus with up to four items and no third level, up to five products of the collection stand on the line at the end of each row, as many as fit. Works best with cutout images (theme setting “Image fit”: “Show whole image”); with “Fill frame” they are small tiles. The images load when the menu opens. |
| “Image tiles for these menu items” | Titles or handles of top-level menu items, separated by commas (for example `Tea`). These submenus show large images above the title regardless of “Images on links”, at most four per row when “Columns” is “Automatic”. If the menu only spans the content width, seven or more items run four across the page width; if the last row has room, a feature without a product fills it as a tile. |
| “Image ratio” | With “Large, above the title” and with image tiles: square, portrait (4:5) or landscape (3:2). |
| “Menu panel color scheme” | Colors of the mega menu and the mobile menu. |

**Open menu item:** on desktop it turns into an index tab and runs into the submenu without a line, in round styles as a rounded surface. Its color comes from the submenu's color scheme. If the menu wraps into two rows, the tab of the upper row is a closed box; with pill-style links the pill stays.

### Feature in submenu

A dedicated column in the mega menu for a promotion. A **“Submenu feature”** block sets the content: in the “Menu” block, **“Add block”** → “Submenu feature”.

1. **“Menu item”**: title or handle of the top-level item whose submenu shows the column, for example `Tea`. Empty: the block applies to all submenus without their own feature.
2. Choose the **“Content”**: “Product”, “Collection” or “Image with link”.
3. Depending on that choice, pick a **“Product”** or **“Collection”** (image, title and product count come from the collection), or enter **“Image”**, **“Heading”** and **“Link”** for “Image with link”.
4. Optional **“Eyebrow text”**, for example “New in”.

The product and collection pickers always stay visible (Shopify can't hide resource pickers); only the one that matches the selected “Content” is used.

**A different feature per menu item:** add one block per menu item; up to eight menu items can have a feature. The first matching block is used for each menu item. A block without a “Menu item” fills all remaining submenus; if there are several such blocks, the first one is used and the editor shows a note.

**Position:** in the “Menu” block, **“Feature in submenu”** now only holds **“Position”**: “Right (end)” or “Left (start)”. It applies to all features and only appears when “Submenu style” is not “List like dropdowns” – the list shows no feature. On phones the feature only appears in the “Shelf” mobile menu, above the tiles of its menu item.

### Highlighted menu items

Make individual items such as “Sale” or “New” stand out. “Menu” block → **“Highlighted menu items”**:

- **“Menu items”**: titles or handles separated by commas, for example `Sale, New`. Applies on every level, on desktop and in the mobile menu.
- **“Highlight color”**: “Color scheme accent”, a brand color or “Custom color” (default; then **“Color”**, empty = the color scheme’s accent color).
- **“Highlight style”**: “Color” (default: the text uses the color), “Underlined”, “Dashed underline” or “Bold”. With the last three the text keeps the text color and the line uses the chosen color, so customers can tell highlighted items from the current page, which also uses the accent color with the “Text” link style.
- On highlighted surfaces (mega menu on hover and the active link, “Surface” menu style) text, line and badge without a color of your own use the surface's text color, so they stay readable in every color scheme. A brand color or custom color you picked stays there too.
- **“Badge text”**: optional, for example “New”; shown as a small outlined badge next to the item.

### Desktop appearance

**Layout of logo and menu:** “Header” section → **“Layout”**: “Logo left, menu next to it” (default), “Logo left, menu centered” or “Menu left, logo centered”. The layout applies from a window width of 990 px; on phones the header stays the same. “Menu left, logo centered” centers the logo as soon as the menu fits beside it on one line: always with four short items, with six from a window width of about 1,200 to 1,450 px, depending on their length (Kessel & Blatt demo: about 1,190 px; Nordform demo with longer items: about 1,450 px). On narrower windows the logo sits on the left as in the default layout; the theme works this out from your menu items, per language. If a menu needs more room than your page is wide, the header gets a little wider than the content on large screens. For long menus, “Logo left, menu centered” is the better choice. The theme deliberately offers no split menu (left and right of the logo) and no “More” menu: search, account and cart already sit right of the logo, and a “More” menu would have to measure widths after the page loads – the header would jump. With “Logo left, menu centered”, the menu moves toward the logo when search, account and cart on the right need more room.

“Menu” block → **“Appearance (desktop)”** (right below “Menu”): **“Link style”** (“Text (accent color on hover)”, “Underline on hover”, “Filled (like buttons)”), **“Spacing between items”**, **“Font size”**, **“Uppercase”** and **“Show arrows for submenus”**. **“Font size”** “Medium” (default) is 16 px, “Large” 18 px; at 1,440 px window width “Large” fits about four items next to search, account, cart and country/language. When space gets tight (smaller windows, a wide logo, many actions), the items first move closer together and the text shrinks down to 14 px. If that is not enough, the header shows the menu button as on phones up to a window width of 1,200 px at most, for example on small iPads in landscape; the theme works out from the menu, logo and actions when the menu fits, per language (Kessel & Blatt demo: about 1,110 px; Nordform demo: about 1,160 px; Milde demo: always). On wider windows, a very long menu wraps to a second line. An item is never hyphenated.

## Mobile menu

On phones, the menu icon opens a list. The **text** of a menu item goes to its page; the **arrow** next to it opens the submenu as its own level. Each level starts with **“Back”** and the parent's title as a link; Escape also goes back one level. The third level works the same way. Without JavaScript, submenus expand inside the list.

**“Mobile menu”** in the “Menu” block switches between this **“List”** (default) and the **“Shelf”**: there, menu items with subitems become tabs and their subitems become tiles with an image. One tap opens a tab, a second tap closes it. With **“Open the first tab right away”** (off by default), the categories of the first tab are already there when the menu opens. If only one menu item has subitems, its tab is always open.

Below 990 px (with a long menu above it too, see [Desktop appearance](#desktop-appearance)), the header shows the menu icon, the logo, **Search** and **Account** as icons and the cart with word and count (below 360 px with icon and count). With the [bar at the bottom on phones](#bar-at-the-bottom-on-phones), they sit there below 750 px. With the “Shelf” mobile menu, the search field sits in the menu and the icon is dropped. The **account** also appears as a row in the mobile menu; both show only when customer accounts are on and **“Show account”** is turned on. Without a logo image, the store name shrinks on phones until it fits next to the icons; very long names wrap. “Search” opens the quick search with suggestions (without JavaScript, the search page).

### Bar at the bottom on phones

**Theme settings → “Layout” → “Bar at the bottom on phones”** (off by default, on in the Pumice style) puts menu, search, account, and cart at the bottom edge of the screen, as four equally wide fields within reach of the thumb. The bar stays in place while scrolling, even if the header scrolls away. The header then only shows your logo or store name, centered. This applies below a width of 750 px; nothing changes on tablets and computers.

- **What it holds:** everything that is turned on in the header. If you turn off search or account in the “Search, account, cart” block, they are missing here as well. Menu, search, account window, and cart are the same as elsewhere, and the number on the cart keeps counting.
- **Account:** on phones it then sits at the bottom, in the bar, instead of in the header. It stays visible at all times, as Shopify requires for themes.
- **Appearance:** colors come from the header's color scheme, corners match your cards and surfaces. On the cart, search, and account pages, the matching field is filled with color.
- **Other bars:** the sticky buy bar, the compare bar, the bar with “Checkout” in the cart, and the “Back to top” button move above it on their own. The open menu, windows, and the cookie banner cover the bar.
- **Buttons from apps:** floating buttons, for example for a chat, don't know about the bar and can cover “Cart”. In the app, set a distance of about 90 px from the bottom edge, or hide the button on phones.

### Images in the mobile menu

Image tiles with a heading, text and link – for categories or a promotion:

1. Expand the “Menu” block → **“Add block”** → **“Image”**.
2. Fill in **“Image”**, **“Heading”**, **“Text”** and **“Link”**. Add as many as you like.
3. In the “Menu” block under **“Mobile menu”**: **“Image position”** (“Before the menu”, “Between menu items”, “After the menu”), plus **“After menu item”** when you choose “Between”, then **“Image columns”** (1–3) and **“Image ratio”**. In the “Shelf” mobile menu, “Between menu items” places the images after the menu.

These images only appear in the mobile menu, not in the desktop mega menu. An “Image” without an image file appears as a text tile with heading and text.

**“Country and language in menu”** controls what appears at the end of the mobile menu: “Country and language”, “Country/region only”, “Language only” or “Off”. If country and language sit in the announcement bar, the mobile menu is the only place to choose them below 990 px – don’t choose “Off” then.

## Search

“Search, account, cart” block → **“Show search”**, then under **“Search”**:

| Setting | Effect |
|---|---|
| “Style” | “Panel below the header” (default): clicking “Search” opens the field and suggestions below the header. “Field expands in the header”: the field slides over the header bar and suggestions open in the panel. “Live search in the header”: the field stays in the header from a window width of 1200 px; below that, and whenever the field would push the menu onto a second line, it behaves like “Field expands in the header”. |
| “Quick links” | A menu whose links show while the search field is empty, e.g. popular categories. Default: your main menu. Empty: no links. |
| “Product suggestions” | A collection; up to four of its products show while the field is empty. |

As shoppers type, search suggests search terms, collections, pages and products with price; “All results for …” opens the search page. Arrow keys move through suggestions, Enter opens one, and Escape first clears the selection, then closes. The search page itself is covered in [Collections and product cards](05-collections.md).

## Country and language

The selector appears once your store offers more than one country (**Settings → Markets**) or more than one language (**Settings → Languages**). The header then shows a button with a flag and codes on the right, e.g. “DE · EUR / DE”; it opens a list below with country/region (flag, currency on the right) and language side by side. The current value is highlighted with a check mark. Every option is its own button – nothing changes until someone clicks. From nine countries on, a search field appears above the list. Escape or a click outside closes the list; arrow keys move through the entries.

**“Style”** sets how the selector looks:

| Style | Effect |
|---|---|
| “One button, two columns” (default) | One button with codes; country and language side by side in one list. If the store only offers several countries or several languages, the button shows just that part. |
| “Two buttons” | Like the footer: one button for country (“DE · EUR €”) and one for language (“English”), each opens its own list below. Needs more room next to search, account and cart. |
| “In the announcement bar” | The two buttons sit on the right of the dark bar above the header, keeping the header free. Requires the “Announcement bar” section to be present and visible in the header; if it is missing, the default style appears in the header automatically. On phones the selector is in the mobile menu. |
| “Panel below the header (previous style)” | The earlier style: a wide panel below the header like the mega menu, with a multi-column country list. |

Without JavaScript the button still opens the list, and entries still switch on click.

More settings in the same group:

“Search, account, cart” block → **“Country and language”**:

| Setting | Effect |
|---|---|
| “Show country/region selector”, “Show language selector” | Turn either part on or off. |
| “Icon” | “Flag of the current country” (default), “Globe” or “No icon” (not with “Two buttons” or “In the announcement bar”, where “Flags in the country list” also controls the flag on the button). |
| “Flags in the country list” | A flag before each country. |
| “Also show in the header on phones” | Adds the icon to the mobile header as well (by default it's only in the mobile menu). Not with “In the announcement bar”, where the selector is always in the mobile menu on phones. |
| “Countries in the selector” | “All countries in your markets”, “Only these countries” or “All except these countries”. |
| “Country codes” | Appears with “Only these” or “All except”: two-letter ISO codes separated by commas or spaces, e.g. `DE, AT, CH`. With “Only these countries”, your order is kept. |

The country a shopper is currently in always stays in the list, even if your filter excludes it. The filter applies to the header (including the announcement bar) and the mobile menu; the footer has its own settings (see below).

At the end of the **mobile menu**, a “Country and language” field shows the current value. Tapping it opens the same list as a sheet from the bottom across the full width.

### Country and language in the footer

The footer's “Bottom bar” shows country and language as two subtle buttons, e.g. “Germany · EUR €” and “English”. A click opens a list above the button – the same list as in the header panel: the current value is highlighted, a search field appears from nine countries, and nothing changes until an entry is clicked. On phones the list slides in from the bottom across the full width. Escape or a click outside closes it. Which countries the footer offers is set by **“Countries in the selector”** and **“Country codes”** in the “Bottom bar” block – the same logic as in the header, but separate settings (default: all countries of your markets). **“Show flags”** in the “Bottom bar” block controls the flag on the button and in the list, independently of the header. Without JavaScript, dropdowns with an “Apply” button appear instead.

## Account, cart

- **“Show account”**: Shopify's account component with sign-in (including “Sign in with Shop”) and the links of the **“Customer account main menu”**. Add a link to your subscription portal there, see [Subscriptions](10-subscriptions.md). Requires **Settings → Customer accounts** to be turned on. Turned off, the account disappears from the header and from the mobile menu.
  **“Load account on demand”** (off by default): signed-out visitors first see an identical link; Shopify’s component loads on the first hover, focus or tap. This saves Shopify’s sign-in scripts (Sign in with Shop) on page load. Signed-in customers always get the component right away. Shopify expects the component to be visible in the header – if in doubt, leave it off.
- **Cart**: opens the cart drawer, see [Cart and checkout](07-cart-and-checkout.md).

**“Display”** (“Search, account, cart” block): for **“Search”**, **“Account”** and **“Cart”** choose **“Text”** (default, uppercase word), **“Icon”** or **“Icon and text”**. Applies from a window width of 990 px; on mobile the icons are always used. **“Spacing between actions”** (0–48 px, default 20 px) sets the space between search, account and cart from 990 px; on phones it only grows beyond the default, because the icons have large tap areas there. Screen readers announce the name in every style, for the cart including the count (“Cart, 2 items”).

How the **cart count** looks – in brackets, as a bubble, as a dot or as a plain number – is set under Theme settings → **“Cart”** → **“Cart count”**, see [Cart and checkout](07-cart-and-checkout.md#cart-count).

## Announcement bar

The **“Announcement bar”** section sits above the header. Each **“Announcement”** block is one line:

| Setting | Effect |
|---|---|
| “Text” | The notice, e.g. “Free shipping over €49”. |
| “Link” | Turns the line into a link, with an arrow. |
| “Discount code” | Shows the code as a tag with a copy icon (screen readers: “Copy discount code …”). After a click a check mark appears; shoppers paste the code at checkout. |
| “Visible from”, “Visible until” | Only shows the announcement during this time. When your offer ends, notice and code disappear on their own, see [Offers with an end](03-sections-and-blocks.md#offers-with-an-end). |

**Set up a discount code:**

1. Admin → **Discounts → Create discount** → create a discount code, e.g. `WELCOME10`.
2. Theme editor → Announcement bar → “Announcement” block → **“Discount code”**: enter exactly the same code.
3. State the terms in **“Text”**, e.g. “10% off your first order”.

The theme only displays and copies the code; whether it applies is up to the discount in Shopify. There is intentionally no discount field in the cart: themes in the Shopify Theme Store aren't allowed to add one, and shoppers enter codes at checkout. Without JavaScript the code can still be selected; only the button is missing.

Several announcements form a swipeable bar on phones. From a window width of 750 px they spread across one line between the edges of the page content, with fine dividers in between; if country and language are placed in the bar, they come last in the same line. When the announcements don't fit side by side, they change one after another, just like with the “Vertical” transition. The bar has the same height either way.

**“Transition”** (“Announcement bar” section): **“Sideways (swipe)”** is the behavior described above. **“Vertical (fade upwards)”** shows one message at every width; the next one comes in from below while the old one leaves upwards. Small arrows to the left and right of the message go forward and back, and on phones a horizontal swipe does the same (vertical swiping still scrolls the page). With **“Change automatically”** (on by default) the message changes after **“Time per message”** (3–10 s, default 5 s); both settings also apply to “Sideways” when the announcements don't fit on one line. A button pauses it (required for accessibility), as do the pointer or keyboard focus on the bar. With “Reduce motion” nothing changes by itself, and arrows and swiping change without movement. Screen readers only announce changes someone triggers. The bar is as tall as the longest message, so nothing jumps.

Adjust texts such as “Free shipping over €49” to your actual terms, or delete the block.

Without an announcement that has a text or a discount code, the bar doesn't show in the store; if country and language sit in it, it shows only those from a window width of 990 px. In the theme editor it stays in place with a note, so you can find it again.
