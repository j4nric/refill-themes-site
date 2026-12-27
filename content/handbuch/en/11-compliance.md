# Mandatory information

Refill shows manufacturer details, food and cosmetics labelling, unit prices and policies where they belong: in the product listing itself, before checkout. The theme helps you fill them in and shows in the editor what is missing.

> **Not legal advice.** This chapter describes how the theme displays information. Which information applies to your products and how it must be worded is for your legal advisor, trade association or the competent authority to clarify. Have your product pages reviewed before launch.

## 1. Manufacturer (GPSR)

Under the EU General Product Safety Regulation (GPSR), the manufacturer's name, address and contact details belong on the product page. A link to another page is usually not enough.

**Enter once for all products:**

1. Theme editor → **Theme settings → “Mandatory information”**.
2. **“Manufacturer name”** – for your own brand, your company.
3. **“Manufacturer address”**.
4. **“Manufacturer email or website”**.
5. **“Responsible person in the EU”** – required if the manufacturer is based outside the EU: name, address, contact.

These details appear in the **“Product safety”** block and in **“Mandatory information”** as food or feed business operator or responsible person.

**Different manufacturer for individual products:** create the product metafield `custom.manufacturer` (multi-line text) and enter name, address and contact there. It replaces the theme settings for that product.

**Safety information:** product metafield `custom.safety_information` (multi-line text). The **“Product safety”** block shows it under “Safety information”.

## 2. “Mandatory information” block

The block collects the information usually required before purchase in a collapsible area on the product page. When opened, a list sits below a heavy line: the label on the left in the data font, the information on the right, thin lines in between (on mobile the label sits above the information; the “Product safety” block looks the same). Place both blocks on paper or card (color scheme 1 or 2), never on a dark or colored field. **“Product type”** sets the labels and the checklist:

| Product type | Information and labels |
|---|---|
| “Food supplement” | Name of the food, ingredients, net quantity, recommended daily dose, warnings, food business operator. Default designation and default warnings for all products without their own metafield. |
| “Food (e.g. coffee, tea, spices)” | As above, “Preparation” instead of “Recommended daily dose”, no default texts. |
| “Cosmetics” | “Ingredients (INCI)”, “How to use”, “Responsible person”, “Period after opening”. |
| “Pet food” | “Animal species”, “Type of feed”, “Composition”, “Additives”, “Feeding instructions”, “Feed business operator”. |
| “General (other products)” | Neutral labels, “How to use”. |

### Metafields

| Information | Block setting | Suggested | Type |
|---|---|---|---|
| Name of the food | “Metafield: name of the food” | `custom.legal_name` | Single line text |
| Ingredients / INCI / composition | “Metafield: ingredients or composition …” | `custom.other_ingredients` | Multi-line text or rich text |
| Net quantity | “Metafield: net quantity” | `custom.net_quantity` | Single line text |
| Recommended use | “Metafield: recommended use” | `custom.usage` | Multi-line text |
| Warnings | “Metafield: warnings” | `custom.warnings` | Multi-line text |
| Manufacturer | “Metafield: manufacturer (overrides theme settings)” | `custom.manufacturer` | Multi-line text |
| Period after opening (cosmetics) | “Metafield: period after opening (e.g. 12 M)” | `custom.pao` | Single line text |
| Animal species (pet food) | “Metafield: animal species” | `custom.animal_species` | Single line text |
| Type of feed | “Metafield: type of feed (e.g. complete feed)” | `custom.feed_type` | Single line text |
| Additives | “Metafield: additives” | `custom.additives` | Multi-line text |

The Mortar and Pumice styles read the ingredients from `custom.ingredients` and `custom.inci` respectively. What counts is the key entered in the block.

### Highlighting allergens

Mark allergens in the ingredients list with `*asterisks*` (e.g. `*soy* lecithin`) or in bold if the metafield is rich text. The theme shows them in bold and adds “Allergens are shown in bold.” For the product type “Cosmetics”, asterisks stay as characters because in INCI lists they usually mark organic ingredients.

### Automatic net quantity

If `custom.net_quantity` is empty, the theme takes the quantity from the variant's unit price (see section 3), e.g. “120 g”.

### Default information for food supplements

For the product type “Food supplement”:

- **“Default designation”** – applies to products without `custom.legal_name`.
- **“Default warnings”** – apply to products without `custom.warnings`.
- **“Exclusion tag for default information”** (default `kein-nem`) – products with this tag, such as a protein bar, get no default name and no warnings.
- A metafield value of `-` hides a single item for one product.

### Checklist in the editor

In the theme editor, the block lists the usual items missing for the product shown under “Missing for this product (only visible in the theme editor):”. The list is a filling aid. It does not check whether your information is complete or correct.

## 3. Unit price

For goods sold by weight or volume, a unit price is generally required in the EU (in Germany under the Price Indication Ordinance, PAngV).

1. Open the product → select a variant → turn on **Show unit price**.
2. Enter the **total measurement** (e.g. 120 g) and the **base unit** (e.g. 100 g or 1 kg).

Refill shows the unit price below the price: on product cards and the product page, in quantity tiers, product comparison and cart, on image markers and video reels, in the submenu feature, on the shelf and in structured data. Three places go without it: the “Button” block with a price after its label, and quick search and shelf when they show the price per day or serving instead of the pack price. In the empty cart, where a plus adds the pack right away, the shelf shows the pack price and the unit price as well.

## 4. Policies

Add these under **Settings → Policies**:

- Refund / return policy
- Privacy policy
- Terms of service
- Shipping policy
- Subscription policy (for subscription products)
- Legal notice / contact information

The footer's **“Bottom bar”** links the policies automatically when **“Show policy links”** is on. Add other pages (e.g. legal notice, accessibility) to a footer menu.

The “Tax included” or “Tax excluded” note with a shipping note below the price comes from **“Show tax and shipping note”** (on by default). The setting exists twice: in the “Price” block for the product page, and under Theme settings → “Product data” for the quick view, the cart and “Featured product”. In Germany and many other countries the note is mandatory; keep both on there. If a shipping policy exists, the shipping note links to it.

## 5. Check before launch

These items are often overlooked. Go through them for the home page, a product page and the cart before you publish:

| Item | Where to fix it |
|---|---|
| Manufacturer details (GPSR) missing | Theme settings → “Mandatory information” |
| Privacy policy, terms of service, refund policy, shipping policy missing | Settings → Policies |
| Subscription product without a subscription policy | Settings → Policies |
| No unit price | Product → variant → unit price |
| No accessibility statement | Page with the `accessibility` template, see [Accessibility](13-accessibility.md) |
| Selling to consumers in the EU: no “Withdraw from contract here” button or link | Page with the `withdrawal` template and a highlighted link, see [section 9](#9-withdrawal-withdraw-from-contract-here) |
| Subscriptions for consumers in Germany: no “Cancel contracts here” button or link | Page with the `cancellation` template and a highlighted link, see [section 10](#10-cancellation-cancel-contracts-here) |
| Nobody confirms withdrawals and cancellations by email right away | Decide who does it or use an app, see [section 9](#9-withdrawal-withdraw-from-contract-here) |
| Selling goods to consumers in the EU: notice on the legal guarantee missing | “Legal guarantee (EU)” block, see [section 11](#11-legal-guarantee-the-eu-notice) |
| Cookie banner without a way back to the preferences | Theme editor → “Footer” → “Bottom bar”, see [section 12](#12-cookie-settings) |
| Product image(s) without alt text, product without an image | Product → media |
| Image(s) in the page content without alt text | “Image” block → “Alternative text” |
| Color scheme contrast below 4.5 : 1 | Theme settings → “Colors” |
| No meta description | Edit the page's search engine listing |

## 6. Age verification

For age-restricted products, there is an **“Age verification”** section in the footer group. It is hidden in the template. It shows the minimum age huge on the lead color (on top on phones), next to the question and two buttons of equal size.

1. Theme editor → show the **“Age verification”** section with the eye icon.
2. Set **“Minimum age”**, **“Heading”** (`[age]` is replaced by the minimum age), **“Text”**, **“Button: confirm”** and **“Button: decline”**.
3. **“Link when declined”**: the address “decline” leads to (empty: the dialog stays open and shows a short notice).
4. **“Remember answer (days)”**: after confirming, the prompt does not appear again in that browser for this many days.

The prompt opens on the first visit and cannot be closed with Escape. It is a prompt, not a technical lock: without JavaScript it does not appear. Check whether your products require real age verification.

## 7. Copy without health claims

Write product texts factually: amounts, ingredients, origin, testing. Health claims for food and food supplements are strictly limited in the EU (Nutrition and Health Claims Regulation). The theme's sample texts deliberately contain no efficacy claims. Blocks such as “Timeline”, “Product finder” and “Comparison table” contain placeholders only – their content is your responsibility.

## 8. What the theme stores in the browser

The theme itself sets no cookies; your store's cookies come from Shopify and your apps. Some features do save an entry in the browser's storage, though. These entries are not passed on to third parties. This list helps you with your privacy policy:

| Feature | Entry | Content | Duration |
|---|---|---|---|
| “Recently viewed” (block and source in the cart) | `refill:recently-viewed` | up to 12 recently viewed products with the time | up to 30 days, only with consent |
| Popup | `refill-popup-…` | when it was closed, or that someone signed up for the newsletter | until the browser storage is cleared |
| Age verification | `refill-age-…` | time of the confirmation | valid for as long as set under “Remember answer (days)” |
| Breadcrumbs | `refill:last-collection` | the collection visited last | until the tab is closed |
| Product comparison | `refill:compare` | up to four products | until the tab is closed |
| “Near me” | `refill:geo-origin` | the shared position, rounded to about 100 meters | until the tab is closed |
| Quick order list | `refill:quick-order:…` | the quantities entered | until the tab is closed |
| Cart | `refill:cart-last-added`, `refill:cart-drawer` | the product added last, the last state of the cart drawer | until the tab is closed |
| Product page | `refill:buy-missed` | the address of a product page where “Add to cart” did not work | until the tab is closed |
| Contact form | `refill:contact:…` | the answers and the time of sending, so nothing is lost after an error and the confirmation can show both; deleted after sending | until the tab is closed |
| “Tiles or list on phones” (collection) | `refill-view` | the chosen view | with consent, until the browser storage is cleared; otherwise until the tab is closed |
| Animation | `refill:hero-greeted` | that the greeting in the hero has already run | until the tab is closed |

**Consent for “Recently viewed”:** the theme first asks Shopify whether the store may remember preferences. If your store requires consent in a country (Shopify admin → **Settings → Customer privacy**), the history there only starts once the visitor agrees in the cookie banner. If someone declines, the theme deletes an existing history. If you use an app instead of Shopify's banner, it has to pass the answer on to Shopify (Customer Privacy API); otherwise “Recently viewed” stays empty in those countries.

Clarify with your legal counsel which entries are allowed without consent.

## 9. Withdrawal: “Withdraw from contract here”

**What applies:** since June 19, 2026, online stores have had to offer consumers in the EU an electronic withdrawal function if a right of withdrawal exists (Directive (EU) 2023/2673, in Germany section 356a of the German Civil Code, BGB). The [Frankfurt chamber of commerce](https://www.frankfurt-main.ihk.de/recht/uebersicht-alle-rechtsthemen/vertragsrecht-und-e-commerce-recht/rechtliche-anforderungen-fuer-online-shops/uebersicht/widerrufsbutton-6933526) (in German) lists these points; see also [Shopify's overview](https://help.shopify.com/en/manual/compliance/legal/eu-right-of-withdrawal):

- A highlighted button or link such as “Withdraw from contract here”: available throughout the withdrawal period, also without signing in, and separate from terms of service, legal notice and privacy policy.
- Behind it, a page that asks for three things only: the name, details of the order and the email address for the confirmation. It must not ask for a reason.
- A second button “Confirm withdrawal”.
- Afterwards, a confirmation of receipt, for example by email, with the content of the withdrawal, date and time. It only confirms receipt, not that the withdrawal is effective.

Without the function, the withdrawal period may be extended to twelve months and 14 days.

**What the theme contributes:** the **`withdrawal`** page template with a customizable contact form for exactly these details, and a highlighted link in the footer that appears on every page. After sending, a receipt takes the place of the form, with the date, the time and a complete copy of the answers that can be printed or saved as a PDF.

**What the theme cannot do:**

- **Send the confirmation of receipt by email.** Shopify sends the form to your store only; the person who filled it in receives nothing. Confirm every withdrawal yourself and right away, or use an app for it.
- **Check, cancel or refund the order.** You do that in your Shopify admin as before.

**Setting it up:**

1. Admin → **Online Store → Pages → Add page**. Title “Withdraw from contract here”, no content. On the right under **“Theme template”**, choose **`withdrawal`** and save.
2. Theme editor → open the new page at the top and check the texts: in the **“Contact form”** block **“Introduction”**, **“Button label”** (“Confirm withdrawal”), **“Heading after sending”** (“Withdrawal sent”) and **“Text after sending”**, below it the **“Form field”** blocks. Translate them if your store uses another language; for several languages, use for example Shopify's Translate & Adapt app. Do not add further fields such as phone number or reason here.
3. Theme editor → **“Footer” → “Bottom bar” → “Highlighted links”**: **“First link: label”** “Withdraw from contract here”, **“First link: destination”** the new page.
4. Send the form once yourself and check that the email reaches you (look in the spam folder, too). Decide who sends the confirmation of receipt, also on weekends.
5. Update your withdrawal policy and privacy policy. According to the chamber of commerce, the policy now also has to say where the withdrawal function can be found.

**Shopify's own way:** with self-serve returns and cancellations, customers can cancel and return orders in their customer account ([Shopify's guide](https://help.shopify.com/en/manual/fulfillment/managing-orders/returns/return-rules#eu-right-of-withdrawal)). They have to sign in for it. You can offer both side by side.

## 10. Cancellation: “Cancel contracts here”

**What applies (Germany):** if consumers can conclude ongoing paid contracts on your website, such as a subscription, section 312k of the German Civil Code (BGB) has required two buttons since July 1, 2022. The merchant association [Händlerbund](https://www.haendlerbund.de/de/ratgeber/recht/kuendigungsbutton-nach-312k-bgb) (in German) lists these points:

- “Cancel contracts here” (in German “Verträge hier kündigen”), directly available from every page of the store.
- Behind it, a confirmation page that asks for the type of cancellation (ordinary or extraordinary, then with the reason), the person, the contract and the date, with the button “Cancel now” (“jetzt kündigen”). Following a ruling of the German Federal Court of Justice of July 16, 2026, nothing else may appear there: no offer to pause, no discount, no survey, no pointer to customer service.
- Customers can save their declaration with date and time. You confirm the content, the receipt with date and time and the end of the contract electronically and right away.

According to the Händlerbund, a general contact form is not enough. The template follows the structure described. Clarify with your legal counsel whether it is sufficient for your contracts.

**What the theme contributes:** the **`cancellation`** page template with these details (“At the earliest possible date” is prefilled), the second highlighted link in the footer and the same confirmation with date, time and copy as for withdrawals. The theme's popup never appears on either page.

**What the theme cannot do:**

- **End the subscription.** You do that in your subscription app, in good time before the next charge.
- **Confirm the cancellation by email.** You send this email with the end of the contract yourself, too, or an app does it.

**Setting it up:** as in section 9, with the **`cancellation`** template, the title “Cancel contracts here”, the button “Cancel now” and **“Second link: label”** and **“Second link: destination”**. Do not add other blocks to the page. Keep in mind that discounts in the announcement bar also appear above this page.

## 11. Legal guarantee: the EU notice

**What applies:** since September 27, 2026, sellers of goods to consumers in the EU have had to display a harmonized notice on the legal guarantee prominently, also in online stores (Directive (EU) 2024/825, design according to Implementing Regulation (EU) 2025/1960). Online, the [European Commission's guidelines](https://commission.europa.eu/publications/practical-guidelines-and-high-resolution-vector-files-eu-notice-and-label-product-guarantees_en) require the full, unchanged color version, legible and with a link to the destination of the QR code. One of their examples is a sentence on the product page that shows the notice on the first click.

**What the theme contributes:** the **“Legal guarantee (EU)”** block with the official files in all 24 EU languages. In the product templates, it sits below “Product safety” as the link “Your legal guarantee rights”, which opens the notice in a window. It uses the language of the page, or English for languages without an official version. On phones the text stays large enough to read, and the notice can be swiped sideways. “Read as text” shows the same content as text, also for screen readers. The file only loads when the window opens.

| Setting | Effect |
|---|---|
| “Notice” | “Link with a window” (default) or “Show directly”, for example on a page of its own |
| “Label”, “Style” | Text of the link; “Text link”, “Button” or “Row” (last row below the collapsibles of the product page, as in the templates) |
| “Language of the notice” | “Language of the page” (default) or a fixed language |
| “Only show in EU countries” | On by default. Based on the country the visitor is shopping in. |

**What the theme cannot do:** change emails. According to the guidelines, the notice should also be included in the order confirmation: admin → **Settings → Notifications**. The “GARAN” label for a manufacturer's durability guarantee is a separate label and not included.

**Setting it up:** new stores already have the block. Existing stores keep their templates; add it there yourself: theme editor → product page → **“Add block”** → **“Legal guarantee (EU)”**. To make the notice available on every page, put the block into the footer.

## 12. Cookie settings

**What applies:** withdrawing consent must be as easy as giving it ([Art. 7(3) GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679)). Anyone who agreed in the cookie banner therefore needs a way back to the preferences.

**What the theme contributes:** a “Cookie settings” button as the last entry of the policies in the footer that reopens the preferences of Shopify's cookie banner. It only appears where your store shows this banner.

**What the theme cannot do:** provide a banner or open the banner of an app. If you use an app, use its own link.

**Setting it up:**

1. Admin → **Settings → Customer privacy**: turn on the cookie banner for the countries you need it in.
2. Theme editor → **“Footer” → “Bottom bar”** → turn on **Show “Cookie settings”**. The button is always visible in the theme editor, in the store only with a banner.
