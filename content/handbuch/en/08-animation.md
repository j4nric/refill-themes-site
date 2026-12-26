# Animation

Motion in Refill is sparing and switchable. All effects live in one place: **Theme settings → “Animation”**. On top of that there's the **“Scroll story”** section and a few effects that belong to a specific area (header, product cards, facts table).

Three rules apply to everything:

- **No cost to loading speed.** The effects code only loads when at least one effect is on, and only after the page has rendered. Content in the first visible area is never hidden or delayed.
- **Without JavaScript, everything is visible right away.**
- **Reduced motion wins.** Visitors who ask for it in their operating system see no animations – even if they switch it on mid-visit. This also covers the carousel, gallery, full screen view, rolling numbers and the header panels.

In the theme editor, effects never hide anything, so you can see and edit all content.

## Theme settings → Animation

| Setting | Effect | Default |
|---|---|---|
| “Enable animations” | Master switch for all effects, the scroll story and page transitions. When off, the other settings disappear. Short feedback when opening and closing (cart, filters, size picker, compare bar and the dimming behind them) remains. | on |
| “Motion character” | Character of all scroll motion: “Standard (as before)”, “Cut – sharp and fast”, “Calm” or “Soft”. See [Motion character](#motion-character). | Standard |
| “Intensity” | Distance, duration and staggering of all effects: “Subtle”, “Normal”, “Expressive”. With a motion character: distance and tempo of that character (× 0.85 / 1 / 1.15). | Subtle |
| “Animation tempo” | Duration of everything that appears while scrolling and of the page transition: “Slow”, “Medium” or “Fast”. “Fast” takes about half as long as “Medium”, “Slow” about one and a half times as long. Feedback on an input always stays fast, and no animation takes longer than 4 seconds. See [Animation tempo](#animation-tempo). | Medium |
| **While scrolling** | | |
| “Reveal sections” | Content of “Section” sections appears as it scrolls into view. **“Style”**: “Rise” or “Fade only” (only with the motion character “Standard”; otherwise the character decides how each part appears, and the footer builds up too). | on, Rise |
| “Fly in product rows” | Product cards in grids arrive one after another from the side – from the right when scrolling down, from the left when scrolling up. With a motion character they rise row by row with a short stagger, without sideways travel. | off |
| “Text animation” | Text builds up the first time it scrolls into view. “Headings only”: headings word by word or line by line, the small heading (label) above fades in with them. “Headings + accents”: also profile scales, timelines, key figures, steps, benefits and text highlights (the marker follows the scroll). “All text”: also body text and quotes – each paragraph appears as soon as it scrolls into view itself. Which headings take part is described under [What builds up](#what-builds-up). | Off |
| “Text animation speed” | “Slow”, “Normal” or “Fast” – duration and spacing of all text animations, the same everywhere (headings, accents, body text, highlights; blog posts included). Works on top of “Intensity”; “Normal” is the previous pace. Appears once a text animation is selected. | Normal |
| “Build up headings” (older setting) | Replaced by “Text animation”; only applies while “Off” is selected there, and only shows in the editor while it is on. Large headings appear **“By word”** or **“By line”** (setting “Build-up”). The full text stays available to search engines and screen readers. | off |
| “Parallax images” | Images in the “Image with text” block and in the “Image” block (fit “Fill area”) move slightly slower than the page. In the “Image with text” block, parallax can be switched on or off per block; “On” works there without this setting and without the main switch. | off |
| **Feedback and transitions** | | |
| “Hover and buttons” | On hover, the hover color of primary and secondary buttons slides in from the side instead of switching, and the label changes color along the same edge; buttons give slightly when pressed, footer links get a growing underline. Mouse only. Without this setting, buttons only change color on hover. With a motion character, product, collection and blog cards respond as a whole too (“Cut” jumps into an offset, “Calm” and “Soft” lift slightly), the hover color slides in per motion character (“Soft” opens from the centre), and carousel arrows give when pressed. With “Photo badges” set to “Paper tag”, the tag swings once around its hole. | off |
| “Page transition” | “Crossfade”, “Rise”, “Slide” or “No transition” when moving between pages. With a motion character, the character sets the transition (“Cut”: hard cut, only the product image travels; “Calm” and “Soft”: the old page leaves first, then the new one lifts in while the header stays put), and only “No transition” applies here. | Crossfade |

Settings such as “Style” or “Build-up” only appear once their effect is switched on, and only with the motion character “Standard”.

**Intensity in detail:** “Subtle” moves content by 12 px over half a second – barely noticeable and right for any store. “Normal” is the upper limit for product rows and headings. “Expressive” is meant for campaign and landing pages.

### Motion character

The motion character gives movement the feel of the style. It does not change **what** moves (the switches above decide that) but **how**: curve, tempo, whether motion flows or jumps in steps, and how an element appears. Each style comes with its own character.

| Motion character | Style | How it feels | Until a section is complete |
|---|---|---|---|
| “Standard (as before)” | – | Sections fade in or rise as a whole, product cards fly in from the side. “Style” and “Build-up” apply. | as before |
| “Cut – sharp and fast” | Label | Nothing turns translucent. Surfaces and images appear with a hard cut; the content of a surface is set in from below, an image is uncovered from below in one go; headings slide out of an edge line by line, text and buttons appear with a cut and settle briefly. Cards: the frame appears with a hard cut, the image is uncovered from below in one go (no bounce), name and price follow, then the reach bar grows. Highlights draw in steps. | about 1.8 s |
| “Calm” | Counter | The same build-up with more time and a softer curve; surfaces and cards lift briefly. | about 2.4 s |
| “Soft” | Flacon | Images come first and fade in slightly enlarged, headings follow from a short mask, text fades in gently line by line, surfaces with photos and text fade in as a whole and lift briefly. | about 2.2 s |

With any character other than “Standard”, every section follows the same order: the small heading (label) and the heading first, then the main element (facts panel, cards, table), body text and button last. Headings build up line by line (uppercase too), text is never shown half-transparent (except with “Soft”, where whole lines fade in gently). In the comparison table the content is there immediately; the highlight of your own column runs down in one go, like a card being laid on top (a dark column together with its text). A marker (`[[…]]`) in a heading only sweeps across the words once they are in place. The footer builds up as well. Motion starts just before a section scrolls into view.

**Signature elements:** With a motion character, the shelf, the facts panel, fill bars, stars and scales build up too. On the **shelf** the board draws first, then the packs arrive one after another (“Cut”: drop and settle briefly, “Calm”: lift, “Soft”: fade in), then the price tags (flip down, roll down, open as a pill), the gap last. The **facts panel** is drawn open, its rows follow one by one, the main value counts up. The **fill bar** grows the first time it comes into view; its text stays still. When the plan, size or quantity changes, it moves to the new level and the marks travel with it. **Stars** appear together with the number next to them and fill right afterwards in one even sweep, **profile scales** like the fill bar. Key figures, timelines, routine steps and benefits appear entry by entry. This applies in “Section” sections with “Reveal sections” and on product, cart and blog pages as soon as “Reveal sections” or “Headings + accents” is on. A shelf in the hero is in the first visible area and appears immediately, like everything there (it greets once afterwards, see “Controls and hero”). Screen readers read numbers and values unchanged, also while they count.

**Buying:** With a motion character, the store answers when customers buy. After “Add to cart” on the product card, on the product page and in the sticky buy bar, the label changes to a check mark and “Added”, the button fills with the lead color (“Cut”: in three hard steps, “Calm”: fades in, “Soft”: opens from the middle), and after almost two seconds the button is back as before. The check mark appears only once the store has actually accepted the item; if it fails (for example sold out), the message appears as before and no check mark. The button keeps its size. In the **cart counter** the changed digits roll, with a short pulse. While the store accepts the item, the button fills from below with the lead color; it does not turn grey. **“Checkout”** answers the same way until the checkout loads. In the **cart drawer** the new line carries the tag “Just added” (only the item added last; it stays while the drawer is open, also when you change the quantity), and the subtotal rolls to the new amount right away. **Contact form and newsletter** show errors more clearly (thicker border, a short jolt with “Cut”, a ring in the lead color with “Soft”) and success like the buy button: check mark and text on the lead color. With “Reduce motion” and in the theme editor, confirmation, tag and error state change without motion; screen readers still hear exactly one announcement. With “Standard (as before)” there is no check mark, no filling and no rolling digits; “Checkout” turns paler while waiting.

**Numbers:** With a motion character, numbers roll when their value changes. When a customer picks another size or purchase option, the price, unit price, price in the buy button, supply and price per day roll to the new value: only the changed digits move, up when the value rises, down when it falls. Delivery date, pickup and stock change as a whole line (“Soft”: cross-fade). When switching between one-time purchase and a plan, the fill bar and supply note fold open or closed right after the click instead of jumping; if the add-to-cart button sits at the bottom edge, the page scrolls along so it stays in view. In **quantity tiers** the chosen tier snaps into place, and the tier totals and unit prices roll when the purchase option changes. In the **cart**, the subtotal, line prices, discounts and the amount left for free shipping also roll when you change the quantity there. **Every other price that changes during the visit rolls too:** total and line prices in “Frequently bought together”, the routine and the bundle, prices in quick view, quick order, on product cards with a size picker and in the calculators. Prices that appear new (a new cart line, other search suggestions, a list loaded later) simply show up. The **countdown** counts down with rolling digits. In the **quantity field** the number rolls after “+” and “−”; typing never rolls. All numbers of one change roll at the same time in an even motion, start as soon as the new value has been drawn and settle within just under half a second (whatever the animation tempo); when the purchase option changes, the prices on the buy button and in the sticky buy bar roll right after the click; numbers outside the visible area (for example in the hidden sticky buy bar) show the new value right away. Width, height and font size stay the same, nothing jumps – not even the cart line when the price “each” appears from two items on (it sits to the right of “Remove”). Screen readers read the real number, without an extra announcement.

**Quantity field limits** (in every motion character, including “Standard” and with “Reduce motion”): at the smallest allowed quantity “−” is locked, at the largest (stock or quantity rule) “+” is locked. Locked cells show their sign lighter and stay reachable by keyboard; “+” at the limit still announces the maximum. In the cart, “−” is never locked, because at the smallest quantity it removes the item.

**With every motion character, “Standard” included:**

- **Cart drawer:** The item is there with the click, with photo, name and size and the note “Adding to cart …”. Prices and the total follow as soon as the store has answered; nothing is guessed. For bundles, routines, quick order and gift cards, only the message appears instead.
- **Cart lines** fold closed when removed and open when added, and everything below moves up or down with them. The **progress bar** runs to its new level; a tier changes color once the bar reaches it.
- **Product cards:** After a click on a product, its photo gives slightly and fills with the lead color until the product page is there.
- **Gallery:** A thumbnail leads straight to its image; the images in between no longer roll past.
- **Phone menu:** It rolls down, and the announcement bar and header glide along. When someone taps a section in the “Shelf” menu, its tiles drop in one shortly after the other. If “Animation” in the “Header” section is set to “None”, the menu opens without motion.

With “Reduce motion”, each of these states is there right away.

**States:** With a motion character, changes and loading states show the motion character too. **Loading:** filtering, sorting, paging, “Load more”, quick view, the product finder, recommendations and the cart show a bar at the top edge of the area while loading (“Cut”: yellow bar in steps, “Calm”: a calm stroke, “Soft”: a line breathing from the centre); the area stays fully readable instead of fading. After **filtering and sorting**, the cards that remain glide to their new place and new ones fade in. **Images** further down the page appear per motion character when they load (“Cut”: uncovered from below in one go, “Calm”: fade in calmly, “Soft”: slow cross-fade) – only if the image is in the visible area when it loads; if it loads earlier, it is simply there. Never images in the first visible area. **Windows** (newsletter popup, age verification, info popup, quick view) open with one shared gesture: “Cut” drops in from above and settles, “Calm” lifts, “Soft” opens from the center. Windows that customers open themselves (info popup, quick view) are ready after about 0.3 seconds; those that appear on their own (newsletter popup, age verification) take more time. When closed, a window folds into its close button; the age verification has none and leaves the way it came. The list of **countries and languages** unfolds at its button on computers and slides in from below on phones. The dimming behind it comes and goes along with it, and so it does for the cart, filters, sorting and the size picker on phones. Keyboard and focus behave as before. **Videos** move from the still image into the video instead of switching hard. The **sticky buy bar** and the **“Back to top”** button appear and disappear per motion character (on phones “Back to top” still only appears when scrolling up). In the **announcement bar** with the “Vertical” transition, messages change as a whole line. With “Standard (as before)”, with “Reduce motion” and in the theme editor everything stays as before.

**Controls and hero:** When customers choose a **purchase option**, the selected area travels from “Subscription” to “One-time purchase” and from interval to interval. With **tabs**, the line travels from the old tab to the new one, and the new content arrives like text in a section (“Soft”: fades in as a whole). If two tabs hold different amounts of content, the edge below glides to its new place instead of the page jumping. In the **calculators** (supply, savings) changed results roll and the plan name changes as a line. In a **carousel** the page number rolls; with “Cut”, paging with the arrows or automatically jumps hard to the new page and the slides are set in, “Calm” and “Soft” glide as before. The **shelf in the hero** greets once per visit: shortly after loading, the packs are lifted and set down one after another (“Soft”: they breathe briefly). This only happens at the top of the page, while nobody has scrolled or tapped yet, and only within the first three seconds; nothing is hidden and the heading shows immediately. With “Standard (as before)”, with “Reduce motion” and in the theme editor everything stays as before.

“Intensity” scales distance and tempo of the character, “Animation tempo” the duration of everything that appears, “Text animation speed” the tempo of the lines. The times in the table above apply to “Medium”. The rules above still apply: nothing in the first visible area is hidden, without JavaScript and with “Reduce motion” everything is complete immediately, and in the theme editor sections show their final state. Existing stores stay on “Standard” after the update until you choose a character.

### Animation tempo

“Animation tempo” sets how long everything takes that appears while scrolling: sections, headings and text, images, the shelf, the facts panel, fill bars, stars and scales, cards in grids and the page transition. With “Fast” a section is complete in about half the time of “Medium” (with “Cut” after just under 0.9 s instead of 1.7 s), with “Slow” after about one and a half times as long. This applies with every motion character and with “Standard (as before)”.

**Always fast, whatever the animation tempo,** is everything that answers an input directly: hover and click, the buy button and its confirmation, the cart drawer after “Add to cart” (the item is there with the click, the subtotal follows with the store’s answer), the quantity field and quantity tiers, prices and delivery details when the plan or size changes, the fill bar when it changes, the purchase area, tabs, carousel and calculators, errors and success in forms, closing dialogs, loading bars, the sticky buy bar and “Back to top”. While the buy button waits for the store, it fills with the lead color instead of turning grey.

**At most 4 seconds:** From the moment a section comes into view until everything has settled, never more than 4 seconds pass – not even with “Slow”, “Expressive” and many entries. If it would take longer, the whole section runs a little faster and keeps its order.

### What builds up

Text animation follows one rule: **whatever is already on screen when the page loads stays still; whatever scrolls into view later builds up** – once, the first time it appears.

- **Headings:** every heading in the main content, in every section – product and collection pages, “You might also like” recommendations and blog posts included, also as “H3”. The small heading (label) of the “Heading” block belongs to it.
- **Not:** titles of product, blog post and collection cards, list entries (steps, ingredients, answers), accordion rows, headings in carousels and tab bars (they scroll sideways), and the header and footer.
- **At the very top:** hero banners, collection headers and product titles are usually in the first visible area and therefore appear immediately – this keeps loading time (largest element) short and avoids flicker. If the same heading sits further down, it builds up. In the “Image with text” block, “Show immediately” switches the animation off for the text area on purpose.
- **At the very bottom:** content the page can no longer scroll far enough up appears finished right away.

**Recommendation:** switch effects on one at a time and check them on a phone. More than two or three effects at once pull attention away from the product. Each style ships with a subtle selection (see [Theme styles](02-presets.md)).

**Browsers:** the smooth scroll story runs in Chrome, Edge and Safari 26 or later; elsewhere it uses soft crossfades instead. Parallax works in all browsers: Chrome, Edge and Safari 26 or later compute it themselves, in Firefox and older Safari a small script takes over that only loads when parallax is on. Page transitions show in Chrome, Edge and Safari 18.2 or later; other browsers change pages without a transition.

## “Scroll story” section

Slides that blend into each other as you scroll: the current slide stays in place, the next fades in on top and the text changes. Good for origin, production or “How the subscription works”.

1. **“Add section”** → category **“Media”** → **“Scroll story”**.
2. For each **“Slide”**: **“Image”**, **“Eyebrow text”**, **“Heading”**, **“Text”**, an optional **“Button”** (first the **“Button label”**, then **“Link”** appears and – with a link – **“Button style”**) and, under **“Design”**, a **“Color scheme”**. A slide without an image becomes a full-width text slide.
3. Section settings:

| Group | Setting | Effect |
|---|---|---|
| “Animation” | “Transition” | “Crossfade”, “Crossfade with image zoom” (default) or “Image slides in”. |
| | “Scroll distance per slide” | “Short”, “Medium” (default), “Long” – how far visitors scroll until the next slide is fully shown. |
| “Design” | “Media position” | Image “First” (default), “Last” or “Alternating” next to the text. |
| | “Number slides (01, 02 …)” | A large number in the corner of the photo, without a photo a small one above the text (on by default). When the slide changes, it rolls on like a counter. |

The “Animation” group only appears when **“Enable animations”** is on under Theme settings → “Animation”; otherwise a note says that the slides are stacked.

Tips:

- Up to six slides and short texts – one statement per slide. Each slide fills the screen; on phones the text sits below the image.
- If the scroll story is at the very top of the page, turn on **“Load immediately (image at the top of the page)”** for the first slide (shown once an image is chosen).
- With “Enable animations” off or reduced motion set, the slides are stacked like normal sections.
- In the theme editor, selecting a slide scrolls the preview to where it's fully visible.

## Accents

Every **“Section”** has an **“Accent”** group: a calm geometric pattern behind the content. There are five shapes, and a few settings are enough to make it fit any section. The default is **“None”** – then nothing changes in the section.

| Setting | Effect |
|---|---|
| **“Shape”** | **“Waves”**, **“Circles”**, **“Lines”**, **“Topography”** (contour lines) or **“Triangles”**. |
| **“Style”** | Circles and triangles only: **“Outline”** (default) or **“Filled”** – the shapes then become solid areas in the color. Filled shapes look stronger; choose a lower “Strength”. |
| **“Position”** | **“Background”** (the whole area), **“Right”** or **“Left”** (a strip at the edge that fades out toward the center). On phones, “Right” and “Left” become a quieter background at half opacity. In right-to-left languages the sides swap. |
| **“Color”** | Any color. Empty: the color scheme’s muted text color. The elements appear in three variations of this color – the base color, slightly lighter and slightly darker. |
| **“Single color”** | All elements in exactly the chosen color. |
| **“Strength”** | Number of elements, size and opacity in one step: **“Subtle”**, **“Medium”** (default) or **“Strong”** (more and larger elements, more opaque). Behind text, prefer “Subtle” or “Medium”. The pattern is fixed – it looks the same on every visit and in the editor. |
| **“Animation”** | **“None”** (default): the pattern stays still. **“Fade in”** (appears as it scrolls into view), **“Parallax”** (the layers glide at different speeds) or **“Moving elements”** (they drift slightly across and turn). |
| **“Show on phones”** | Off: the accent is hidden below a window width of 750 px. |

- **All motion follows scrolling**; nothing moves on its own. With “Reduce motion” (operating system) the pattern stays still. Browsers without scroll animations (Firefox, Safari before version 26) show it still as well.
- The accent moves nothing, doesn’t catch clicks and is skipped by screen readers. With “High contrast” and in forced colors it is hidden.
- With a background video, the accent lies above the video, both behind the content.
- Blocks with tiles (e.g. counter bar, timeline) have the setting **“Tile background”** for all their tiles, so text over the pattern stays easy to read (see [Sections and blocks](03-sections-and-blocks.md#the-principle)).
- The settings under “Theme settings → Animation” don’t apply here: choosing a motion under “Animation” is a deliberate choice.

Tip: one accent per screen height is enough. Calm shapes (topography, waves) work behind text; circles and triangles work better at the edge.

## “Window view” section

A section like a window in the page: behind it sits an image, a video, a color or a pattern. As visitors scroll, the background stays put (or moves more slowly) while the page glides over it. Works well as a calm break between product sections, e.g. a mood image with one sentence and a button.

1. **“Add section”** → category **“Media”** → **“Window view: image”** or **“Window view: pattern”**.
2. Add content as **“Placed content”**; inside it, as in a group, add **“Heading”**, **“Text”**, **“Button”**, **“Image”** and so on. Several “Placed content” blocks sit at different spots in the window.
3. Section settings:

| Group | Setting | Effect |
|---|---|---|
| – | “Color scheme (text and overlay)” | Text and overlay color. Light image → light scheme, dark image → dark scheme (default “Ink”). |
| | “Overlay” | The scheme’s background color over the background, 0–90% (default 40%). |
| “Background” | “Type” | “Image” (default), “Video”, “Color” or “Pattern”. |
| | “Image”, “Image position” | Landscape, at least 1600 px. A focal point set in Shopify (Content › Files) takes priority over the image position. With video, the image is the still. |
| | “Image on mobile” | Separate image for screens narrower than 750 px, e.g. portrait (1080 × 1920 px). Empty: the image above. With video it is the still on mobile. Phones load only this image, desktops only the one above. |
| | “Load immediately (section at the top)” | Only for a window view on the first screen: the image loads with high priority and the content appears without animation. |
| | “Pattern”, “Pattern size”, “Pattern color”, “Background color scheme” | Dots, grid, lines or diagonal lines in a scheme’s colors; “Color” uses that scheme’s background (gradients too). |
| “Motion” | “On scroll” | “Fixed (page glides over it)” (default), “Parallax: moves slowly”, “Parallax: moves faster”, “None (scrolls along)”. |
| “Window” | “Height” | “Small”, “Medium” (default), “Large”, “Full screen” or “Fit content”. Longer content always makes the window taller; nothing is cut off. |
| | “Width” | “Full width (edge to edge)”, “With margin” (default: space to the page edge all around, the window sits within the page) or “Page width”. |
| | “Shape” | “Rectangle”, “Rounded” or “Arch” (curved top). |
| | “Inner spacing”, “Layout on phones” | “Stacked” (default: all content in sidebar order, full width) or “Placed freely” (same position as on desktop, with “Width on mobile”). |

**“Placed content”:** **“Position”** “On the grid (9 points)” with **“Spot in the window”** (top left … bottom right) or “Free (x/y)” with **“Horizontal”** and **“Vertical”** in percent (0% = left or top, 100% = right or bottom; the content always stays inside the window). **“Width”** in percent of the window area, **“Width on mobile”** (only with “Layout on phones: Placed freely”), **“Horizontal alignment”**, **“Spacing between blocks”** and **“Panel behind the text”**: “Solid” (default since 30 Nov 2026: text never sits freely on the image), “Translucent” or “None”, each with **“Panel color scheme”**. In right-to-left languages, left and right swap sides.

Tips:

- **Legibility:** text sits directly on the image only with enough overlay (contrast at least 4.5:1). For busy images choose “Panel behind the text: Solid”.
- **Order:** screen readers and keyboard follow the order in the sidebar, not the position in the window. Arrange the content in reading order.
- **Reduce motion** (operating system): the background stays still in the window. Browsers without parallax support (Firefox, Safari before version 26) show parallax like “Fixed”. With “Increase contrast” (operating system) and forced colors the background is hidden.
- The effect needs no JavaScript and works on iPhone too. It does not depend on “Enable animations”; only the reveal of the content follows the theme settings.
- In the theme editor, with “Free (x/y)” the selection outlines the whole window area – the content itself sits at its position.

## Other motion in the theme

These effects are set where they take effect. Reduced motion applies to them as well.

| Effect | Where |
|---|---|
| Opening submenus, search, country/language | Header → “Drop-down panels” → “Animation”, see [Header](04-header.md) |
| Zoom and second image on product cards | Theme settings → “Product data” → “Product cards”, see [Collections](05-collections.md#image-motion-on-hover) |
| Full-screen gallery | “Product media” block → “Full screen on image click”, see [Product page](06-product-page.md#full-screen) |
| Rolling numbers in the facts table | “Facts table” block → “Roll in numbers when first visible” |
| Timeline entries one after another | “Timeline” block → “Entry animation speed”: “Fast”, “Same as theme setting” (default, follows “Text animation speed”), “Slow”, “Very slow” – how long the line, dot and text of each entry take to appear, and the pause between entries. Appears with text animation “Headings + accents” or “All text” |
| Scrolling text | “Scrolling text” block (with a pause button). Scrolling text and the scrolling logo list show the button as an icon (default) or text: Theme settings → “Animation” → “Scrolling text” → “Pause button” |
| Patterns on scroll | Section → “Accent” → “Animation”, see [Accents](#accents) |
| Background video (with pause button) | Section → “Background” and “Image with text” block → “Video instead of image”, see [Sections and blocks](03-sections-and-blocks.md#the-principle) |

Page transitions have one special touch: when someone clicks a product card, the product image travels into the product page gallery while the header stays put. On the way back, including with the browser’s back button, it travels back into its card, provided the card is in view. That's part of “Page transition” and goes away with “No transition”.
