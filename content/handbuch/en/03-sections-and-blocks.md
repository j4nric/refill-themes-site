# Sections and blocks

Every page in Refill is made of **sections**, and every section is made of **blocks**. The section sets color scheme, spacing and width; the blocks set the content. Almost every block can be placed in every section, and blocks can be nested.

## The principle

| Level | Example | Settings |
|---|---|---|
| Section | “Section” | “Color scheme”, “Spacing above and below”, “Width” (“Page width” / “Full width” / “Narrow (reading width)”), “Line above section”, “Anchor”, “Accent” and “Background” groups |
| Layout block | “Group”, “Columns”, “Carousel” | How the blocks inside are arranged |
| Content block | “Heading”, “Image”, “Key figures” | Content and display |

**Narrow (reading width):** the content sits centered at a comfortable reading width (about 75–80 characters), e.g. for an FAQ or a longer text. **Anchor:** a name such as `shipping` (no # or spaces). A button or link to `#shipping` then jumps to this section – also from another page (`/pages/faq#shipping`). The “FAQ” and “Collapsible content” blocks have the same setting, so several question groups in one section get their own anchors. Example: an FAQ with a table of contents – a group of buttons (style “Tertiary” or text link) at the top pointing to `#subscription`, `#shipping`, `#account`, and below one FAQ block per group with that anchor.

In the theme editor, add blocks with **“Add block”** below a section or inside a group. The picker shows a preview and sorts blocks into categories (see below).

The same four layout settings are available in **“Custom Liquid”** and **“Product recommendations”**. Intentional exceptions: “Scroll story” (every slide fills the window and has its own color scheme), “Popup” and “Age verification” (overlays above the page), and the header and footer with their own settings.

**Visibility per device:** every “Section” has the setting **“Visibility”**: “Everywhere” (default), “Desktop and tablet only (750 px and up)” or “Mobile only (below 750 px)”. This lets you show a separate version of a section on phones, for example. The content is only hidden and still loads, see [Performance and SEO](14-performance-and-seo.md). It stays visible in the theme editor; a note appears in the view where it is missing in the store. The **“Group”** has the same setting: to show a single block on one device only, put it into a group.

**Accent:** Every “Section” can show a geometric pattern behind its content – **Waves**, **Circles**, **Lines**, **Topography** or **Triangles**. Under **“Accent”** you choose the “Shape” (default “None”), the “Position” (“Background”, “Right” or “Left”), “Color”, “Strength” (“Subtle”, “Medium” or “Strong”: number of elements, size and opacity in one step) and the “Animation” on scroll (default “None”). It moves nothing, doesn’t catch clicks and is invisible to screen readers. More under [Accents](08-animation.md#accents).

**Tile background:** An accent behind tiles can make text hard to read. The blocks “Video reels”, “Ingredients: spotlight”, “Timeline”, “Routine with products”, “Counter bar” and “Benefit list (USPs)” therefore have the setting **“Tile background”**. It sits on the block itself and applies to all its tiles, including entries from metafields; “Icon with text” has it per block. Values: “None” (default), “Same as section background” (background color of the color scheme the tile is in) or “Custom color” with **“Tile color”**. The tile then gets a surface with inner spacing and rounded corners. With a custom color, the text in the tile automatically turns black or white, whichever is easier to read on that color. “Scroll story” slides already have their own color scheme with a surface.

**Background video:** Under **“Background”** choose a “Background video” from your Shopify files (default empty = no video). It plays muted on a loop behind the content, only starts once the section is visible and pauses when it leaves the viewport. A small pause button appears in the bottom right corner (for visitors who find moving content distracting). It only appears when it does something: while the video is playing or after it has been paused. If the browser does not start the video on its own or pauses it (e.g. an iPhone in Low Power Mode), it becomes a play button – a tap starts the video. If the video still cannot play, the button disappears. “Still image” is shown before the video starts; if empty, the theme uses the video’s preview image. With “Reduce motion” (a setting of the operating system) only the still image is shown and the video is not loaded at all. “Overlay” places the color scheme’s background color over the video – it lightens light schemes and darkens dark ones. Set it high enough for the text to reach a contrast of at least 4.5 : 1 (default 50 %; calm, light videos need less). “Focal point” sets which part of the video stays visible when it is cropped (center, top, bottom, left, right). If the section is at the very top of the page, turn on **“Load still image immediately (section at the top)”** – and only there; the video itself is never preloaded. Short, calm videos without sound and without text in the picture work best (e.g. 10 s, 1920 × 1080).

Empty sections – for example “Recently viewed” without a history – collapse in the store. In the editor they stay visible so you can find them.

**Selecting in the editor:** When you click a popup, an info popup, the “Menu” block or an “Image” in the menu in the sidebar, the preview opens it (mega menu on desktop, menu on phones). Selected carousel slides and announcements in the bar scroll into view. Effects from [Animation](08-animation.md) never hide content in the editor.

### Notes in the editor

When a block is missing something (no product on this page, empty metafield, no reviews yet, history of “Recently viewed”), the editor shows a note in its place with an orange bar and the label **“Only visible in the editor”**. Customers never see it; in the store the block is hidden or stays empty. If the notes get in the way while designing, turn them off under **Theme settings → “Layout” → “Theme editor” → “Show “Only visible in the editor” notes”** (on by default); empty blocks then simply stay empty in the preview.

### Highlighting text

Put words in double square brackets to highlight them like with a marker pen: `Refill instead of [[throwing away]]`. This works in all headings and text of blocks and sections – heading, text, quote (including author and role), labels above headings, titles and text in accordion, FAQ, tabs, product finder, routine, timeline, calculators, tables, banners, promo tiles, footer, announcement bar, marquee, countdown, age verification and product blocks. Fields that support it mention the notation in the hint below. In image alt text and in names for screen readers (e.g. “Carousel name”) the brackets are simply removed. Buttons, the header menu (which has its own “Highlight in submenu”) and pure data fields (values, table rows) are not highlighted. Only complete pairs are marked; in rich text fields use one pair per paragraph.

**Marker color:** Theme settings → **“Typography”** → **“Text highlight”** → **“Marker color”**. You can choose “Scheme: accent” (default) or the brand colors “Highlight”, “Accent 1” and “Accent 2”. If the chosen brand color is empty, the color scheme’s accent is used. The theme blends the color with the background of each color scheme. Text on it keeps the text color and always reaches a contrast of at least 4.5 : 1. To get there, the theme uses less color in the blend where needed, so the marker gets lighter or more muted; as a last resort it uses the color scheme’s selection color. If the marker is almost the same as the background (e.g. accent 1 on a scheme with an accent background), the theme blends it a little darker or lighter so the highlight stays visible.

**Italic instead of marker:** Theme settings → **“Typography”** → **“Highlight style”** → **“Italic”** sets the word in italics in the heading font, without a stroke and in the color of the surrounding text (Mortar style: “Never out of *tea* again.”). It applies everywhere listed above. If the heading font is bolder than regular (e.g. Fraunces 600), the word uses the regular-weight italic; if the font has no italic (e.g. Anton), the browser slants it. The marker color then has no effect. “Marker” remains the default.

**Marker motion:** see [Animation](08-animation.md).

## Settings appear when relevant

The editor shows many settings only once they have an effect. That keeps the sidebar tidy without taking any options away. Examples:

| When you choose … | … this appears |
|---|---|
| “Product media” block → “Layout” “Slider” | “Thumbnails”, and with “None” also “Show position as” |
| Header → “Sticky header” other than “Scrolls with the page” | Colors and size when sticky |
| Theme settings → “Animation” → “Enable animations” | All effects; “Style” or “Build-up” only with their effect |
| Cart → “Free shipping threshold” above 0 | “Higher tier threshold”; with a threshold above 0, “Higher tier reward” and “Highest tier threshold” |
| “Menu” block → “Submenu style” ≠ “List like dropdowns” | Mega menu fields (“Width”, “Columns”, “Third level in the mega menu”, “Images on links”, “Image tiles for these menu items”) and “Feature in submenu” → “Position” |
| Promo tile or scroll story slide with a link or label | “Button label”, or “Link” and “Button style” |
| Theme settings → “Product data” → servings metafield entered and “Show price per day or serving” on | the “Show price per day or serving” switch in “Collection: product list” and “Products from collection” |
| Product list → “Card detail” ≠ “Minimal (image, title and price only)” | “Variant selection on the card” and “Show price per day or serving” |
| “Products from collection” → “Layout on phones” “Grid” | “Columns on small screens” |
| “Columns” block → “Columns on large screens” = 2 | “Split” |
| “Blog posts” block → “Show image” | “Image aspect ratio” |
| “Countries in the selector” other than “All countries in your markets” | “Country codes” |
| “Image” block with an image | “Alternative text” and “Load immediately” |
| “Button” block with a label | “Link” and “Style”; “Size” and “Width” only when the style is not “Text link” |
| Badge colors: “Badge 1: text” filled in | “Background” and “Text color” |

Hidden settings keep their value. Turn the condition back on and everything is as before.

Shopify can't hide pickers for products, collections and pages; they always stay visible and only take effect when the matching option is selected (the info text below them says when).

> Missing a setting that this guide mentions? Check whether the setting above it is switched on or set to the right value.

## Section templates

**“Add section”** lists ready-made sections. You do not need to understand blocks to use them – every part stays editable afterwards. The categories are the same as for blocks.

| Category | Section templates |
|---|---|
| Text | “Introduction”, “Text columns”, “Testimonials”, “Blog posts” |
| Buttons and promotions | “Countdown”, “Scrolling text”, “Popup”, “Announcement bar” |
| Media | “Image with text”, “Shoppable image”, “Window view: image”, “Window view: pattern”, “Logo list”, “Scroll story”, “Video” |
| Layout | “Empty section” |
| Collapsible and tabs | “FAQ”, “Collapsible content”, “Tabs” |
| Benefits and comparison | “Benefits with icons”, “Comparison table”, “Timeline” |
| Forms | “Newsletter”, “Product finder”, “Age verification” |
| Products and collections | “Shelf hero”, “Product grid”, “Featured product”, “Collection list”, “Build a set”, “Reorder”, “Recently viewed”, “Product recommendations” |
| Product: content | “Facts label” (heading and text on the left, the label on the right) |
| Product: facts | “Badges and certificates” |
| Ingredients | “Ingredient spotlight” |
| Page templates | “Custom Liquid” |

**Look of the templates in the “Label” style:** section headings are large (size 5XL). “Facts label”, “Comparison table” and “FAQ” put the heading on the left and the label, table or list on the right (stacked on mobile). “Benefits with icons” is a full-width bar between rules. “Timeline” uses scheme 4 (ink) with a fill bar and steps, “Countdown” scheme 5 (lead color) with three number boxes, “Scrolling text” scheme 4. “Ingredient spotlight” shows four columns without images, “Product grid” the “All products” link to the right of the heading. “Popup” and “Age verification” have a header in the lead color (in the popup, the first heading of its content), the newsletter field and button sit in one row, and “Yes” and “No” of the age verification are equally wide. The templates only apply to newly added sections; existing sections keep their layout.

> **At most two loud fields per page:** a whole section on scheme 4 (ink) or scheme 5 (lead color) is a “loud field”. More than two per page, or two directly in a row, cancel each other out. Use “Scrolling text” at most once per page and not directly below the hero.

There are also sections with a fixed purpose that only appear in their template: **“Product”**, **“Collection”**, **“Search”**, **“Cart”**, **“Header”** and **“Footer”**.

**“Scroll story”** is a section of its own with slides that blend into each other as you scroll, see [Animation](08-animation.md#scroll-story-section).

**“Window view”** is a section of its own like a window onto a background (image, video, color or pattern) that stays put or moves more slowly as you scroll; place content freely in the window as “Placed content”, see [Animation](08-animation.md#window-view-section).

**“Custom Liquid” section** (category “Page templates”): a section of its own with a code field (Liquid and HTML), available on all templates, with color scheme, spacing, width and line like other sections. Meant for code snippets from apps or agencies that expect a section. To add code inside an existing section, use the block of the same name. Faulty code can break the page; check the page in the preview after pasting.

> **Before you add code:** duplicate the theme (Online Store → Themes → **“…” → “Duplicate”**) and test the code in the copy. Refill supports adding code in “Custom Liquid”, but support does not cover the code itself. For code customizations, we recommend a Shopify Partner. See [Custom code and “Custom Liquid”](17-support.md#custom-code-and-custom-liquid).

## Group and columns

**“Group”** combines blocks. In the picker it appears as **“Group: stacked”** and **“Group: side by side”** (search: “Group”).

- **“Direction”**: “Stacked” or “Side by side”. Side by side, all content shares the space and wraps when it gets narrow; buttons and badges keep their width.
- **“Horizontal alignment”** (buttons left, center, right), **“Vertical alignment”** (with “Stacked”, it only applies when the group sits directly inside “Columns”), **“Spacing between blocks”**.
- **“Use full width”**: side by side, the first block sits at the start and the last at the end, with the space spread between them (e.g. heading left, “View all” link right). Stacked, blocks take the full width. Replaces the former “Spread” alignment.
- The group’s **“Horizontal alignment”** aligns all blocks in it. “Text”, “Heading”, “Countdown” and “Counter bar” have an **“Alignment”** of their own with the values **“Same as group”** (default), left, center and right:
  - **Inside a group**, a block set to “Same as group” follows the group – in nested groups the nearest group counts (a left group inside a centered one sets its text back to the left). Any other value applies, even against the group.
  - **Outside a group** (directly in a section, in columns, a carousel or tabs) a block set to “Same as group” sits at the start (it follows its surroundings); the other values apply there too.
  - “Side by side” group with **“Use full width”**: the alignment is hidden and counts as “left”.
  - The “Logo list” has an alignment that always applies, regardless of the group; buttons, images and badges are aligned by the group only.
- **“Inner spacing”**, **“Show border line”**, **“Use own color scheme”** – turn a group into a card or info box.
- **“Background opacity”** (appears with its own color scheme): below 100 %, the section's background image or video shows through in the group's color. Text, eyebrow text and secondary text directly in the group then use the full text color. Check readability over your image; with “High contrast” the surface stays opaque. At 0 %, only the scheme's colors remain for the content.
- **“Alignment on mobile”**: “As on desktop” (default), left or center – e.g. right-aligned on desktop, left-aligned on phones.
- **“Name for screen readers”**: announces the group by a name, e.g. “Morning routine”.
- **“Visibility”**: shows the group and its content on desktop and tablet only or on phones only, see [The principle](#the-principle).

**“Columns”** creates columns that wrap on mobile – equal width or, with two columns, with a split of your choice.

- **“Columns on large screens”** and **“Columns on small screens”** (1 or 2).
- **“Split”** (appears with two columns only): “Equal width” (default), 33 / 67, 40 / 60, 60 / 40 or 67 / 33 – first column / second column, e.g. a narrow intro next to wide content. Applies on large screens; small screens follow “Columns on small screens”.
- **“Vertical alignment”**: “Equal height” (default), “Top”, “Middle” or “Bottom” – centers an image next to text, for example, even without a group.
- **“Spacing between columns”**: with “None” the columns touch. Two groups with their own color scheme then form two halves; over a section background video and with “Background opacity” below 100 %, it shows through in both colors. A headline across both halves: on the left a “Heading” as H1 with the second part as “Additional text for screen readers”, on the right a “Heading” as “Normal text” with “Hide from screen readers”.
- **“Lines between columns”** for the factual data sheet look; the line follows the split.

Rule of thumb: use “Columns” for grids of equal tiles and for an image next to text in a fixed ratio (e.g. 40 / 60), and “Group” for text next to a button.

### Moving an existing block into a group or column

Dragging in the theme editor only changes a block's order within its current parent (section, group, columns). You can't drag an existing block into another group or column – a different nesting level; it snaps back to its place. This is a limit of the Shopify editor, not of the theme: “Group” and “Columns” accept every block. Shopify has announced moving blocks across levels but hasn't released it yet.

Workaround:

1. In the target (e.g. the group), **“Add block”** and add the same block again.
2. Copy the settings and sub-blocks (e.g. the hotspots of “Shoppable image”) from the old block.
3. Delete the old block.

## All blocks by picker category

The **“Add block”** picker sorts blocks into 15 categories; within a category they are listed alphabetically. The search field at the top finds any block directly.

- **Recommended blocks:** In the **“Product”**, **“Collection”**, **“Search”** and **“Cart”** sections the picker first shows the matching blocks (e.g. product media, price, buy buttons); all others are under **“Show all”**. Groups and columns always offer every block.
- **Page templates:** Blocks with a colon in their name, such as **“Cart: items”**, belong to a specific template. Elsewhere they show nothing or only a hint in the editor. They are collected in the “Page templates” category so you can add them back after deleting them by mistake. They cannot be hidden in other templates: Shopify allows this restriction for sections only, not for blocks.
- **Child blocks** such as “Entry”, “Question”, “Tab”, “Benefit”, “Promo tile”, “Slide” or “Image” (in the menu) only appear in the picker of their parent block, at the top without a category.

### Text

| Block | Purpose |
|---|---|
| Heading | Heading with optional eyebrow text; “Heading level (SEO)” is selectable. **“Alignment”**: “Same as group” (default), “Left”, “Center” or “Right”, see [Group and columns](#group-and-columns). |
| Text | Formatted text in three sizes, normal or muted. Under **“Icon”** you can add an icon **“Above the text”** or **“Left of the text”** (then with **“Vertical icon alignment”**: top, middle, bottom). **“Icon source”**: “No icon” (default), “Icon library” (the theme’s line icons), “Custom image” (fitted into the **“Icon size”** S–XL, 24–48 px) or “Free text” – a short character, number or emoji such as “01” with **“Font size”**, **“Font”** (heading, body or data font) and **“Weight”**. **“Icon color”** applies to library icons and free text. Only the fields for the selected source are shown. The icon is decorative and not read out by screen readers. **“Alignment”** as in the “Heading” block. |
| Quote | Quote with name and role; without **“Person’s name”** it appears without a name line, and “Role or place” only shows with a name. Under **“Appearance”**: **“Font size”** (S–XL) and **“Font weight”** (“Regular”, “Bold”); **“Default”** uses the setting of the carousel the quote is in. Quotes use the body font without a rule; several quotes in a carousel are separated by a thin rule. |
| Badge | A label in the shape of your photo badges, “Outline” or “Accent”. |
| Blog posts | Posts of a blog. **“Layout”**: “Grid” (default), “List” (image left, text right, posts separated by lines) “First post large” (the newest across the full width, the grid below) or “First post double width” (the newest across two columns and two rows, the next ones beside it; with two columns across the full row). With “large” and “double width” the first post’s title is set large in the heading font. Every card has a fine frame (style “Cards”: “Tile” without frame), the image in the **“Image aspect ratio”** (3 : 2 by default, 1 : 1, 4 : 5 or 16 : 9; appears with “Show image”), below it date and category (the post’s first tag) in the data font, the title in bold and the excerpt; **“Columns on large screens”**: “Automatic” (as many as fit well) or fixed 2, 3 or 4 – fewer in narrow areas. With “First post large”, **“Image / content split”** sets how wide the first post’s image is: “Default” (60 / 40, as before) or 50 / 50, 40 / 60, 67 / 33, 33 / 67. Aligned with the grid below: 50 / 50 for 2 or 4 columns, 67 / 33 for 3. Leave **“Heading”** empty if a separate “Heading” block sits above; **“Use blog title as heading”** (shown while the field is empty) uses the blog’s name instead. The **“All posts”** link can be hidden, renamed (“Link text”) and shown as a button (“Button style”, “Button size”; default text link). |
| Team and experts | People with portrait, name, role, qualification, short text and optional link, one **“Person”** child block each. Without a portrait, the initial appears on the image area. **“Image aspect ratio”**: 1 : 1, 4 : 5, 3 : 2 or 16 : 9, as in blog posts and collection list. Hidden in the store without people. |

### Buttons and promotions

| Block | Purpose |
|---|---|
| Button | Link as a button (“Primary”, “Secondary”, “Tertiary”) or text link; “Size” “Normal” or “Small”, **“Width”** “Fit to text” (default) or “Full width” (fills the column or the phone width; not for the text link). The tertiary button’s look is set under Theme settings → “Buttons”. **“Product”** and **“Price after the label”**: shows the product’s price or its subscription price with delivery interval (“Subscribe · €22.41 · Every 30 days”); without a link of its own the button leads to the product. |
| Countdown | Time until a date; afterwards hidden or replaced by a text. **“End”**: “Once (date)”, “Every week” (weekday and time, e.g. Sunday 23:59), “End of every month” (time) or “Every N days from date” (first end as a date, “Interval in days”). Recurring ends never expire: at 0 the timer starts over with the next date. All times are in the store’s time zone. A date that cannot be read (format `YYYY-MM-DD HH:MM`) or a time that cannot be read (`HH:MM`) hides the block; the editor shows a note. **“Alignment”**: “Same as group” (default; inside a group the countdown follows its alignment), left, center or right. **“Style”**: “Numbers with unit” (default) or **“Number boxes”** – three equal boxes in ink with large digits in the lead color and the unit below (on a dark scheme, boxes in the lead color). Without an end date the countdown does not appear in the store. |
| Scrolling text | Scrolling line of text; stops for reduced motion and has a pause button. **“Speed”** Slow (default), Normal or Fast. How the pause button looks (icon or text) is set under Theme settings → “Animation” → “Scrolling text”. The messages use the heading font in capitals, separated by “●”. |

### Media

| Block | Purpose |
|---|---|
| Image | Single image with aspect ratio (2:3 to 3:1), fit, **“Image position”** for the crop and optional link. |
| Image with text | Image and text panel side by side or stacked; the panel holds further blocks (heading, text, button …). It uses the section’s color scheme; turn on **“Own color scheme for the text panel”** to give it its own. With **“Video instead of image”** a muted looping video plays in the image area, just like the section’s background video (starts when visible, pause button, still image only with “Reduce motion”); the image then serves as the still image. **“Image on mobile”**: a separate image for screens narrower than 750 px, e.g. portrait; with aspect ratio “Original” the image area on phones takes its shape. Display: aspect ratio (2:3 to 3:1) or **“Image height”** relative to the screen (a third, half, three quarters; from 750 px width), **“Image column width”** (one third to two thirds) and **“Image position”** (a focal point set in Shopify takes priority). Under “Motion”: **“Parallax”** (as in theme settings, on or off; “On” also works when animations are turned off in the theme settings, never with “Reduce motion”, see [Animation](08-animation.md#theme-settings-animation)) and **“Text animation in the text area”** – “Automatic” shows the text of a top banner (with “Load immediately”) without delay. |
| Shoppable image | Image with numbered markers (“Hotspot”), each linked to a product or a custom entry (title, text, link). Clicking a marker opens a card with image, name, price, unit price and optional quick buy; on phones a numbered list (legend) below the image is shown instead. Each entry is one link as a whole. **“Show legend”** (on by default) off: the list is left out and markers open their card on the image, on phones too – useful with “Add all products to cart”, whose list shows the same products (image and title linked). Set each marker’s position with “Horizontal”/“Vertical” in %, plus an optional “Label” and the “Marker color scheme”. **“Layout”** “2 columns” or “3 columns” puts the legend next to the image from 750 px width (a marker jumps to its entry); with “Image, card at marker” the legend only appears below the image on phones, while on desktop the markers open their card – so “Show legend” only has an effect on phones there. **“Legend columns”** shows the entries in 1, 2 or 3 columns – in the legend next to the image and in the “Add all products to cart” list (only shown then); each column stays at least about 240 px wide (160 px next to the image), phones show one column. The “Add all products to cart” list uses the equal-height product rows (variants as buttons, price and unit price); **“Display”** “Tiles” shows it as equal-height tiles instead, with columns following the width (“Legend columns” then does not apply to this list). Aspect ratio and **“Image position”** as for the image block. |
| Video | Video from Shopify or YouTube/Vimeo; external videos load only after a click. Newly added blocks start with a Shopify sample video – replace the link. |
| Logo list | Partner or press logos, optionally single-color in the text color. **“Scroll automatically”** for long lists: the logos move slowly and endlessly (“Speed” Slow, Normal or Fast), pause on hover, keyboard focus and with the pause button, and stay still for reduced motion. **“Alignment”** left, center (default) or right; it also applies inside a group (the logo list does not follow the group) and has no effect while scrolling. The pause button is set like the scrolling text’s under Theme settings → “Animation” → “Scrolling text”. |
| Video reels | Short portrait videos in a row. A click opens the video with sound in full screen. With reduced motion and in data saver mode, the videos don’t play by themselves. |

### Layout

| Block | Purpose |
|---|---|
| Group: stacked / Group: side by side | The “Group” block: combines blocks, optionally with a border and its own color scheme. |
| Columns | Equal-width columns that wrap on small screens. |
| Carousel | Horizontally scrollable row of any blocks, without automatic rotation. The browser scrollbar is hidden (arrows, swiping and the keyboard still work); **“Progress indicator”** optionally shows a subtle “Bar” or “Dots” below the slides (default “None”). Under **“Quotes”**, **“Font size”** and **“Font weight”** set the look of all quotes in it. |
| Divider | Horizontal line between content. |
| Spacer | Additional space in the chosen **“Size”**. **“Direction”**: “Automatic” (horizontal space in a “Side by side” group, vertical otherwise), “Vertical (height)” or “Horizontal (width)”. “Horizontal (width)” only works in a “Side by side” group; elsewhere the spacer then has no height. |
| Breadcrumbs | Path to the current page, e.g. Home › Collection › Product. |

### Collapsibles and tabs

| Block | Purpose |
|---|---|
| Collapsible content | Collapsible entries; **“Only one entry open at a time”** is on by default (turn it off to let several entries stay open). Also on the landing page without a header. |
| FAQ | Collapsible questions and answers, with structured data for search engines. “Heading level (SEO)” and **“Size”** of the heading (six steps, as in the other blocks; “Extra large” suits question groups on the FAQ page) and “Anchor” can be set; hidden in the store without questions. |
| Tabs | Content in tabs; a tab can be connected to a product metafield and hold further blocks. **“Bottom spacing”** per tab: space below the content and between further blocks, e.g. before a product grid (default Medium). |
| Info pop-up / Info pop-up: table / Info pop-up: dosage table / Info pop-up: size chart | A link or button opens a window with content from text, a page or a product metafield – a size chart, for example. Replaces size chart apps. See [Product page](06-product-page.md#info-pop-up-size-chart-and-dosage-table). |

**Look of all collapsibles** (“Collapsible content”, “FAQ” and the collapsible product blocks “Product description”, “Product details”, “Metafield content”, “Mandatory information”, “Product safety”): each entry is a panel of its own with 8 px between panels and a small dot with a plus on the right. An open entry gets a tinted background, its title and minus turn to the signal color. Colors come from the section’s color scheme (panels: role “Background behind product images”, open: “Selection”), the rounding from **Theme settings → “Layout” → “Corners” → “Cards, images and panels”**: square, subtle (dot with 4 px rounding) or soft (round dot). There is no separate setting. Opening is subtly animated, except with “Reduce motion”. Filters on collection and search pages stay plain lists with lines.

### Benefits and comparison

| Block | Purpose |
|---|---|
| Icon with text | One icon with heading and text, e.g. as a tile in “Columns”. **“Icon source”** as in the “Text” block: “Icon library” (default), “Custom image”, “Free text” or “No icon”, plus **“Icon color”**. The settings are grouped under the headings “Icon”, “Content”, “Arrangement” and “Tile”. When the icon sits next to the text (“Direction” side by side, or side by side on mobile), **“Vertical icon alignment”** aligns it to the top (default), middle or bottom of the text. **“Icon beside heading, text below”** puts icon and heading on one line and the text full width below. “Tile background” as described under [Tile background](#the-principle). |
| Benefit list (USPs) | Compact list with icons, e.g. below the buy buttons; entries from a product metafield or as “Benefit” child blocks; “Tile background” applies to all benefits. **“Style”**: “List” (default), **“Bar with squares”** or **“Bar with icons”** – all benefits in one row between rules, in the data font, each with a small square in the lead color or its icon; two by two on mobile. In a section with “Full width” the rules run to the edge and the text starts at the page margin. “Layout”, “Columns on large screens” and “Center icon and text” apply to “List” only. |
| Comparison table | Two columns compared; “yes”/“no” become ✓ and –. “Column spacing” and “Row spacing” adjustable. |
| Timeline | Sequence of steps with a point in time, e.g. how an order or a subscription works. **“Style”**: “Line with dots” (default) or **“Steps”** – the point in time large in the heading font, one row per step on mobile (time on the left, text on the right), all steps side by side on wide screens; on a dark scheme the time is in the lead color. Under **“Fill bar”**, **“Show fill bar above the entries”** adds a large bar, e.g. for a subscription interval: **“Fill up to”** and **“Maximum”** (same unit, e.g. 27 of 30 days), **“Text in the bar”**, **“Mark at the start”** and **“Mark at the end”**. The values are a fixed example, not a statement about a customer’s supply; with a maximum of 0 the bar is hidden. |
| Counter bar | Key figures without a product, e.g. “12,500 · orders per year”, “48 h · shipping time”. One sub-block **“Counter”** per value with “Value” (number with unit, text before and after allowed) and “Label”. Values are set in the heading font, labels in the data font. Settings: **“Style”** – “Lines” (line on top, thin lines between the values) or “Framed cells” (each value in a cell with a 1 px frame, like the key figures on the product page; plus **“Last cell in the lead color”**, use it only once per screen), “Value size” (small like the key figures up to extra large), “Label” above (default) or below the value, “Alignment” (“Same as group” by default, start, center or end), “Tile background” for all counters, “Columns on mobile”, “Line on top” and **“Count up when visible”**: the number counts up from 0 as soon as the bar scrolls into view – only below the first screen and never with “reduce motion”; thousands and decimal separators stay as entered. Without JavaScript the final value is shown. **“Value from”** on the counter: “Custom text” (default) or, from a chosen product, how long it lasts, the price per day or serving, or the same price with a subscription – calculated as on the product page; such values do not count up and are left out if the product lacks servings or a subscription plan. |
| Portion band | A pack as a row of portions: used ones empty, the rest full, the next one in a frame (free text, e.g. “Today”; empty = no frame). **“Number of portions”** (2–60) and **“Portions used”**; the block picks the columns itself (30 portions: 15 × 2 on desktop, 10 × 3 on mobile). **Images:** “empty portion” and “full portion”, cut out and in the same format – the full image lies on top of the empty one. With only one image, used portions appear faded; without images the theme draws a scoop in the scheme colors. **“End image”** (e.g. the next pack) with a tag and a line of text: its own column on the right on desktop, below the grid on mobile. **“Legend”** below with a start text, “… used · … left” and the end line. **“Play once on load”**: the portions empty one after another (about 3.5 seconds at most, no loop); with “reduce motion” and in the editor the final state shows at once. Screen readers read one sentence (“27 of 30 portions used”) instead of every portion. In a section with width “Full width” the band runs edge to edge with lines above and below. You set the numbers yourself; they do not change from day to day. |
| Subscription in steps | How the subscription works as numbered steps, one **“Step”** child block each with icon, title and text. **“Show example schedule”** adds today and the next deliveries (**“Number of deliveries”**), counted from the day the page is shown – an example, not a delivery promise. Match the interval to your most popular subscription plan: **“Interval unit”** “Weeks” (default) with **“Interval in weeks”** (1–12), or “Days” with **“Interval in days”** (10–120). For “every 30 days”, “Days” with 30 shows exactly 30, 60 and 90 days; four weeks are only 28 days. **“Note”** (shown below) is for sentences such as “Pause or cancel at any time”. |
| Customer voices | Several voices from the editor, one **“Customer voice”** child block each with text, name, “Addition, e.g. place”, “Stars” (0 hides them) and an optional product. **“Layout”**: “Wall” (cards in columns) or “Row” (one line to swipe through). Only tick **“Mark as verified purchase”** if you can prove the purchase. The voices are your own text and are therefore not part of the structured data; reviews from an app appear in the “Rating stars” block. |
| Press and awards | Cards with the logo or name of the source, a short quote, “Date or occasion” and a link to the article, one **“Press quote”** child block each. For logos in a row only, use the “Logo list” block. |
| Sustainability balance | “Before and after” comparisons as two bars with the saving in percent, e.g. packaging per jar compared to packaging per refill pouch. One **“Comparison”** child block each with label, unit and two values. The theme only calculates the ratio; enter only figures you can prove. |

### Forms

| Block | Purpose |
|---|---|
| Contact form | Customizable Shopify contact form. Name, phone and message can each be shown and made required; the email address is always required. Your own fields are **“Form field”** child blocks: text, multi-line text, dropdown, checkbox, date, number or phone number, with help text, optionally required and at half width. Each answer arrives with its label in the email to your store. Also **“Introduction”**, **“Button label”**, **“Subject in the email text”** (Shopify does not allow changing the subject line itself) and **“Text after sending”**. **“Confirmation shows”** adds the date and time or a copy of the answers to print; the confirmation then takes the place of the form. After an error, all entries stay in place. Shopify sends no email to the person who filled in the form. Ready-made pages: templates `page.contact`, `page.withdrawal` and `page.cancellation`. |
| Newsletter signup | Email field for Shopify customers with selectable customer tags. |
| Product finder | One question with answers that link to collections or pages, or several questions one after the other (“Question” with “Answers”). In the “Etikett” style: on the left the label line, “Question 1 of 3” with a thin fill bar and the large heading; on the right the answers as rows with a checkbox – name in bold, the answer’s **description** as keywords on the right in the data font; the selected row is in the lead color with a filled box. Stacked on mobile. The “Product finder” template starts on color scheme 2 (card). Per question, **“Answer alignment (vertical)”** (top, middle, bottom) places box and text when a row wraps to several lines. **“Sentence” display:** the questions form one sentence in the heading, each answer is a tag that opens a list (a sheet from the bottom on mobile), with the results right below. In the **“Sentence template”** field, `[1]`, `[2]`, `[3]` stand for the first, second and third question; punctuation right after a placeholder stays attached to the tag. Per question, **“Preselected answer”** sets what is selected on load. If nothing matches all answers, the block shows the closest results and says which question it left out. Keep answers short (up to about 18 characters); longer ones are set smaller and wrap. Translate the sentence and the answers in “Translate & Adapt” with the same placeholders. With more than 50 products in the collection, the first results arrive shortly after loading. |

### Products and collections

| Block | Purpose |
|---|---|
| Products from collection | Product cards of a collection as a grid. **“Layout on phones”**: “Grid” (default) or “Swipe row” – below 750 px, one row you swipe sideways. **“Card detail”** sets how much the cards show, see [Collections](05-collections.md#product-cards). The **“Promo tile”** child block adds a promotional tile to the grid, see [Collections](05-collections.md#promo-tile). |
| Featured product | A chosen product with gallery (“Slider” by default, or “Grid”), price, variants, purchase options and buy buttons on any page; every part can be switched on or off. **“Image / content split”** (default as on the product page, or fixed 50 / 50 to 33 / 67) aligns the gallery with columns below; **“Media position”** “Right” swaps gallery and buy area. Also a section template. See [Product page](06-product-page.md#featured-product). |
| Collection list | Collections as tiles; left empty, all collections with products. **“Columns on small screens”**: 2 (default) or 1 for large stacked tiles. Paginated on the “All collections” page. |
| Subcollections | Subcollections as a bar: from a collection metafield, otherwise from a fixed selection, otherwise from the menu. See [Collections](05-collections.md#subcollections). |
| Build a set | Customers choose several products from a collection and add them to the cart together. Up to 50 products, counting only those that can be ordered; if they cannot fill the set, the block hides itself. **“Visible”** sets how many show at once, the rest sit under “Show … more products”. **“Variant”**: “Customer chooses” (default), “First available variant” or “Variant with option value” (e.g. `100 g`; products without this value use the first available variant, if the value is sold out the product is left out). Each product is a row of equal height image – name, variants as buttons, price and unit price – quantity, on mobile too (a dropdown from three options). **“Display”**: “Rows” (default) or “Tiles” (image, name, price, variants, quantity stacked; columns follow the width). **“Offer set on subscription”** (off by default) adds a choice between one-time purchase and your subscription plans for the whole set. See [Build a set](07-cart-and-checkout.md#build-a-set). |
| Reorder | Last order of signed-in customers, back in the cart with one click. If less of an item is in stock than was ordered then, the list shows the quantity available today. **“Show remaining supply”** (off by default) estimates how long each item still lasts (“Lasts about 8 more days”), and **“Item order”** puts the most urgent items first. **“Display”** “Short hint” shows only the item that runs out next instead of the list. See [Reorder](07-cart-and-checkout.md#reorder). **“Show with sample data in the editor”** (off by default) shows a sample order with up to three products from your store in the theme editor so you can see the styling; the store never shows sample data. |
| Shelf | Packs on a shelf board, each with a price tag below (price per day or per unit from “Price per”, calculated from the servings; without servings the product price). Sub-blocks **“Pack”** (product, optionally a custom image such as a cut-out pack; **“Hide on mobile”**; **“Load immediately”** for the shelf at the very top) and **“Gap”** (a fixed example with the highlighted tag in the lead color). **“Image background”**: “Cut out” for images without a background (PNG or WebP with transparency, pack at the bottom of the image) or “With background” (each image as a tile). If the shelf contains a gap, the note **“Example”** appears above it. The shape of board and tags follows [Theme settings › Style](01-getting-started.md). Also available as the section template **“Shelf hero”** with a large heading, text and two buttons. **“Collection”**: if the shelf has no packs of its own, the first three products of this collection stand on the board (without a gap) – that is how the 404 page shows bestsellers without picking products one by one. |
| Recently viewed | Recently visited products, stored only in the visitor's browser, for up to 30 days and only with consent, see [Mandatory information](11-compliance.md#8-what-the-theme-stores-in-the-browser). “Layout on phones” and “Card detail” as for “Products from collection”. **“Show with sample data in the editor”** (off by default) shows products from your store as sample cards in the theme editor; never in the store. |
| Routine with products | A routine in steps with one product per step, all added to the cart with one click. See [Product page](06-product-page.md#routine-with-products). |
| Product comparison | Two to four products side by side, row by row. See [Collections](05-collections.md#product-comparison). |
| Quick order list | Table for ordering many variants quickly, with image, SKU, price, volume prices and quantity field, e.g. for business customers. **“Source”**: “Variants of the current product” or “Products of a collection” (paginated, **“Products per page”**). If the current product has only one variant, the list stays hidden. **“Paste order list”** (collections only): customers paste lines such as “SKU; quantity”; the first 50 products of the collection are searched. Sold-out variants and products that are only available as a subscription have no quantity field. |

How product cards look in every grid (image motion on hover, variants on the card, rating stars, badges) is set centrally: [Collections and product cards](05-collections.md#product-cards).

### Product: buying

The three product categories show data of the current product and only work on product pages. Elsewhere the editor shows “Shows product data – works on product pages only.” To show a product on other pages, use **“Featured product”**.

| Block | Purpose |
|---|---|
| Price | Price, compare-at price, unit price, optionally a tax and shipping note and Shop Pay Installments (**“Show Shop Pay Installments”**, on by default; appears only when Shop Pay Installments is active in your store). |
| Variant picker | Options as tiles, rows or variant images, with swatches (can be turned off under Theme settings → “Product data” → **“Show color swatches”**, also applies to product cards and filters). |
| Linked products | Varieties you list as separate products (scent, flavor), as a choice above the variant picker; each one leads to its own product page. Needs a metafield, see [Product page](06-product-page.md#linked-products-varieties-as-separate-products). |
| Purchase options | One-time purchase or subscription with savings and delivery timeline. |
| Buy buttons | Quantity, “Add to cart”, dynamic checkout buttons, stock status, pre-order, back-in-stock request; for gift cards “Send to someone else” with email, name, message and send date. |
| Quantity tiers | Pack sizes or quantity discount with a price per tier. For the quantity discount you can set the preselected tier and tiers per product from a metafield, see [Cart and checkout](07-cart-and-checkout.md). |
| Sticky buy bar | Buy bar while scrolling, once the buy buttons are out of view. |
| Delivery date | One line, “Estimated delivery by Wed, Nov 25”, from cut-off, processing time, transit time and holidays, optionally with a delivery time per product. |
| Pickup availability | Pickup availability per location, when local pickup is turned on. |
| Often bought together | The product on the page plus up to three add-ons with checkboxes, a total and “Add all”. See [Product page](06-product-page.md#often-bought-together). |
| Free shipping progress | “€12.50 more for free shipping” with a bar; also works on other pages. The threshold comes from Theme settings → “Cart” → **“Free shipping threshold”**; with `0` the block doesn’t appear. Set up the shipping rate itself in Shopify, see [Cart and checkout](07-cart-and-checkout.md#progress-bar-with-tiers). |
| Compare checkbox | Adds the product to the product comparison. See [Collections](05-collections.md#product-comparison). |
| Supply calculator | Works out how long a pack lasts and suggests the matching subscription interval. See [Subscriptions](10-subscriptions.md#supply-calculator-how-long-does-it-last). |
| Savings calculator | Shows how much the subscription saves compared to one-time purchases. See [Subscriptions](10-subscriptions.md#savings-calculator). |

### Product: content

| Block | Purpose |
|---|---|
| Product media | Gallery with videos and 3D models; grid, stacked, mosaic or slider with thumbnails; variant image and full screen. See [Product page](06-product-page.md#product-media). |
| Product title | Title, optionally brand and subtitle. |
| Rating stars | Stars, average and number of reviews from a reviews app's standard metafields. See [Product page](06-product-page.md#rating-stars). |
| Product description | Description from the admin, optionally collapsible. |
| Key figures | Serving, servings, price per day or serving, supply duration and up to two custom values. Long values such as “1 level scoop” get smaller automatically and wrap if needed instead of overflowing. |
| Metafield content | Enter a heading, connect a metafield, choose the display (text, list, table), optionally collapsible (“Collapsible” only appears with a heading). For any product information without its own block (care, material, dimensions …). See [Product page](06-product-page.md#metafield-content). |
| Set contents (bundle) | Components of a fixed bundle, e.g. from Shopify Bundles. |
| Facts label | Four numbers at a glance in the lead color: serving, supply, price per day and subscription price (large final row). **“Source”** “Product” (empty = the page’s product; follows the selected variant and subscription) or “Custom rows” (sub-block **“Row”** with label, value and “As large final row”). Optional fill bar. With custom rows or a fixed product, the note **“Example”** appears at the bottom. The shape follows [Theme settings › Style](01-getting-started.md) (“Label”: plate, band, clear glass). |
| Fill bar | Shows how long a pack lasts and when the next one arrives, as a filled bar with marks. **“Source”**: “Product: supply and subscription interval” (same scale as the purchase options: the whole bar is the interval of the subscription plan, the fill is the supply of the selected variant; if the pack lasts, the bar is full with “Next delivery” at the end, otherwise the gap up to “Day 30: next delivery” stays empty; without a subscription a full bar with the supply) or “Custom values” (fill level, maximum and three marks). Leave the text and marks empty for automatic values. The shape follows [Theme settings › Style](01-getting-started.md) (“Fill level”: bar or tube). |

“Facts label” and “Fill bar” also work on other pages if you choose a product there or enter custom values.

### Product: facts

| Block | Purpose |
|---|---|
| Facts table: supplements / nutrition / feed / feeding | The “Facts table” block with a preset table type: nutrients per daily dose, nutrition facts per 100 g (for drinks, enter “Per 100 ml” under “Column header 2”), analytical constituents or feeding guide. **“Table type”** also offers “Custom columns”. **“Roll in numbers when first visible”** (on by default) rolls the values in once like a counter. |
| Mandatory information | Name, ingredients, net quantity, recommended use, warnings and manufacturer depending on the product type. |
| Product safety | Manufacturer, responsible person and safety information (GPSR). |
| Legal guarantee (EU) | Official EU notice on the legal guarantee as a link with a window or directly on the page, in the language of the page, only in EU countries. Also in the footer and on other pages. See [Mandatory information](11-compliance.md#11-legal-guarantee-the-eu-notice). |
| Badges and certificates | Certifications as a list, optionally with a lab report to download. |
| Usage | Steps for use or preparation and up to three key values (temperature, time, amount). “Heading level (SEO)” of the heading is selectable; inside a tab, one level below the tab’s title. |
| Profile scales | Properties such as flavor, scent or texture as a scale, e.g. 3 out of 5. See [Product data](09-product-data.md#profile-scales). |

### Ingredients

| Block | Purpose |
|---|---|
| Ingredients: spotlight | Key ingredients with image, form, source and description. **“Line above each ingredient”** turns off the rule above the entries. The label line (form, source) sits above the name, the name large in the heading font. **“Columns on large screens”**: “Automatic” (as many as fit; default) or a fixed 2, 3 or 4 – two on mobile. |
| Ingredient: profile | One ingredient in detail, e.g. on its glossary page. |
| Ingredient: products | Products that contain a specific ingredient. |
| Ingredients: glossary | All ingredients from A to Z with a jump bar. |
| Origin map | Growing regions and sources of raw materials (“origin” metaobjects) as points on a map and as a list; a click opens the detail card. **“Map height”**: “Automatic” (area around the points, as before) or fixed “Low (2 : 1)”, “Medium (3 : 2)”, “Tall (4 : 3)” – the visible area is extended for this, all points stay visible. In the “Etikett” style: outline as a fine ink line on card, square points, the selected point in the lead color; with **“Land color”** “Scheme: media background” or “Scheme: selection” the land also gets a fill. Setup: [Product data](09-product-data.md#origin-map). |

### Locations

| Block | Purpose |
|---|---|
| Store locator | Your shops, refill stations and stockists as a list with search, features, “Near me”, directions links and an optional map. **“Layout”**: “Stacked” or “Map alongside”. Setup: [Product data](09-product-data.md#locations). |

### Events

| Block | Purpose |
|---|---|
| Events | Upcoming events such as tastings or workshops as a list or month calendar, with a filter by type and “Add to calendar”; past events disappear on their own. Setup: [Product data](09-product-data.md#events). |

### Page templates

| Block | Template | Purpose |
|---|---|---|
| Cart: items | Cart | Items with quantity selector, subscription switch and optional recommendations. |
| Cart: summary | Cart | Subtotal, progress bar with up to three tiers (Theme settings → “Cart” → **“Progress bar”**), optionally gift wrap, order note and dynamic checkout buttons. |
| Collection: header | Collection | Title, description and the collection image (**“Image”**, default “Collection image (otherwise custom image)”; with “No image” or without an image the image column is left out). |
| Collection: product list | Collection | Collection products with filters, sorting and page numbers, “Load more” or infinite scroll. |
| Search: header | Search | Title with search terms and a large search field with button. After a search, tabs “All”, “Products”, “Pages”, “Articles” below; without results the title reads “No results for …” in large type. **“Show page title”** off: search field only, e.g. on the 404 page. |
| Search: results | Search | Products as cards, pages and articles below as rows, with filters. Without results: a hint, **suggestions as chips** (menu from **“Suggestions without results (menu)”**, empty: the collections in your main menu, otherwise your store’s collections, up to eight), a button to the range and products from the collection for empty results. |
| Blog post: content | Article | Content of a post: above the large title a line with blog, date, author and – with **“Show reading time”** – the estimated reading time (200 words per minute). Text in reading width; subheadings bold in the body font, quotes with a bar on the left, tables with a heavy line on top. |
| Page: content | Page | Title and text of a Shopify page; styled like the blog post (large title, subheadings, quotes, tables). |
| Password page: form | Password | Logo (own image, otherwise the logo from Settings → Brand, otherwise the store name in large heading type), “Heading” as a label above it (e.g. “Opening soon”), message and password field with button in one row. |
| Custom Liquid | all | Code from apps or agencies; faulty code can break the page. Duplicate the theme first, see [Custom code](17-support.md#custom-code-and-custom-liquid). |

### No longer in the picker

These blocks keep working in existing templates but can no longer be added, because another block does the same:

| Block | Instead |
|---|---|
| Metafield collapsible | “Metafield content” with **“Collapsible”** (on by default). |

### Apps

Sections, groups and columns also accept **app blocks**, e.g. reviews. They bring their own design.

## Header and footer

The header (logo, menu, search, account, cart, country and language) and the announcement bar are covered in [Header and navigation](04-header.md), the footer in [Getting started](01-getting-started.md#footer).

## Templates

Assign a different template to a page, product or collection in your admin under **“Theme template”** on the right.

| Template | Purpose |
|---|---|
| `page` | Standard page |
| `page.contact` | Page with contact form |
| `page.withdrawal` | “Withdraw from contract here”: form with name, email and order details, see [Mandatory information](11-compliance.md#9-withdrawal-withdraw-from-contract-here) |
| `page.cancellation` | “Cancel contracts here”: form for canceling a subscription, see [Mandatory information](11-compliance.md#10-cancellation-cancel-contracts-here) |
| `page.faq` | Page with FAQ block (structured data) |
| `page.about` | “About us” with values in columns |
| `page.landing` | Campaign page without navigation |
| `page.ingredients` | Ingredient glossary A–Z, see [Ingredient glossary](12-ingredient-glossary.md) |
| `page.accessibility` | Accessibility statement, see [Accessibility](13-accessibility.md) |
| `product` | Product page |
| `product.subscription` | Product page with purchase options directly below the price |
| `product.bundle` | Product page for fixed bundles |
| `collection` | Collection with collection image (if set), subcollection bar and filters, see [Collections](05-collections.md) |
| `collection.featured` | Collection with the collection image in the header |

There are also templates for the home page, search, cart, blog, article, collection overview, 404, password page, gift card and the glossary page for each ingredient.
