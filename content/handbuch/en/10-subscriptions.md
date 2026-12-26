# Subscriptions

Refill works with any subscription app that uses Shopify **selling plans**, for example the “Shopify Subscriptions” app. The theme displays the subscription plans and calculates savings, price per day and delivery dates. Sign-up, billing and management of subscriptions are handled by the app.

## 1. Create a subscription plan

1. Install a subscription app, e.g. “Shopify Subscriptions”.
2. Create a plan in the app, e.g. “Subscribe & save” with deliveries every 30, 60 and 90 days and a discount.
3. Assign the plan to the products you want.
4. Add a subscription policy under **Settings → Policies**. The theme then links to it as “Subscription policy” below the purchase options on the product page and in quick view.

**Naming delivery intervals:** the delivery timeline reads the interval from the plan's first option or its name. It recognizes a number plus day, week or month, e.g. “30 days”, “Every 2 weeks”, “1 month”, “Alle 2 Wochen”. A month counts as 30 days. Without a recognizable interval, the timeline is hidden; the subscription still works.

### Plan names in your store's language

Plan names come from the subscription app. “Shopify Subscriptions” creates them in your admin language, e.g. “Deliver every 3 weeks, 15% off”, and translates them into your store's languages itself – but only if the language was already active when the plan was saved. If your German pages show English plan names, there are two ways:

**A. Name them in the theme (storefront):** **Theme settings → “Product data” → “Name subscription plans with theme text”** (off by default). The theme then builds the name from the plan's interval and discount in the page language, e.g. “Every 3 weeks · 15% off”, in German “Alle 3 Wochen · 15 % Rabatt”. This applies to purchase options, quick view, product cards, the sticky buy bar, “Frequently bought together”, the calculators and the cart.
- If the theme cannot recognize the interval reliably (e.g. “Monthly box” without a number, “every thirteen days”) or the plan has no recurring deliveries (pre-order, try before you buy), the app's name stays.
- Discount: percentage or fixed amount. With a fixed price or two price stages (“first delivery −20%, then −10%”) the name shows only the interval; the line shows the price anyway.
- In lists without a price, prepaid subscriptions get the addition “6 deliveries paid in advance”, also after the app's name.
- Extras in the plan name such as “cancel anytime” are dropped. That is why the setting is off by default.
- **Checkout, order confirmation, customer accounts and emails always show the app's name.** Shopify renders these pages, not the theme.

**B. Translate in the app (everywhere, including checkout and order confirmation):**
1. Under **Settings → Languages**, check that all your store languages are active or published.
2. Open **Apps → Subscriptions → Plans** and the plan (the subscription group, e.g. “Spar-Abo”).
3. Click **Save** without changing anything. Shopify Subscriptions then generates translations of the plan names for all supported languages (including German, English, French, Italian, Spanish, Dutch, Danish, Swedish, Finnish, Polish, Czech, Portuguese). This can take a few minutes; check it in your store with the language selector. You need this for plans created before March 20, 2024, imported from another store, or saved before a language was added.
4. Your own wording (if the export offers “Selling plans”; not stated explicitly in Shopify Help): **Settings → Languages → Export**, choose “Selling plans”, fill in the “Translated content” column of the CSV file and read it back in under **Settings → Languages → Import**. Note: saving the plan in the app again overwrites imported plan name translations.
5. According to merchant reports, the “Translate & Adapt” app does not list subscription plans as translatable content; technically, plan and group names are translatable resources (types `SELLING_PLAN` with `name`, `option1`–`option3`, `description` and `SELLING_PLAN_GROUP` with `name`, `option1`–`option3`), so other translation apps can edit them through the Shopify API.

Sources: Shopify Help “Translations for subscription plans” (help.shopify.com/en/manual/products/purchase-options/shopify-subscriptions/translate-subscription-plans), Shopify Help “Translating and localizing your store” (help.shopify.com/en/manual/markets/languages/translate), Admin API `TranslatableResourceType` (shopify.dev/docs/api/admin-graphql/latest/enums/TranslatableResourceType). As of November 27, 2026.

With way B the names are already right; you don't need the theme setting.

## 2. Purchase options on the product page

The **“Purchase options”** block is included in all product templates. It only appears for products with subscription plans.

- The subscription comes first, one-time purchase second. The **“Style”** setting switches between tabs and rows (see below).
- Switching updates price, key figures (price per day at the subscription price) and timeline without reloading the page.
- With a subscription selected, the buy button reads “Add subscription to cart”, with a one-time purchase “Add to cart” – likewise in the sticky buy bar and in quick view.
- Below the options there is a “Subscription policy” link as soon as you have entered a subscription policy under **Settings → Policies**. There is no theme setting for it.

Block settings: **“Style”**, **“Show fill bar with delivery dates”** and **“Recommend interval matching the supply”**.

### Tabs or rows

| Style | What it looks like |
|---|---|
| “Tabs” | “Subscription” and “One-time purchase” sit side by side, each with its price and unit price. With the subscription selected, the delivery intervals appear below as fields with their discount (“30 days · fits your pack · −10%”), followed by the fill bar and the sentence “You save €3.49 per delivery. Then every 30 days.” With a one-time purchase selected, the “Subscription” tab shows the lowest price with “from” and all intervals. |
| “Rows” | One row per purchase option, with savings as a percentage and an amount. |

- New blocks and the included templates show tabs; existing blocks keep the rows after the update.
- A click on “Subscription” selects the interval that matches the pack, or the one chosen last.
- Tabs need **one plan group with up to four intervals** that the theme can read from the plan name (“Every 30 days”, “Deliver every 3 weeks”). With several groups, prepaid plans, introductory discounts, pre-orders and plans without a readable interval (“Monthly club”), the block shows rows on its own, even if “Tabs” is selected.
- The **“Featured product”** block has the same setting below “Show purchase options”. Quick view keeps the rows.

### Interval matching the supply

With **“Recommend interval matching the supply”** (on by default), the block compares how long the selected pack lasts with the plans' delivery intervals:

- It recommends the plan with the longest interval the pack still covers (with about 10 % leeway). If the pack lasts until the next delivery, but not much longer (at most one and a half times the interval), that plan is marked “Matches your pack · lasts 30 days”.
- If no plan is selected yet and “Preselect subscription” is on, this plan is preselected instead of the first one.
- If the selected interval is longer than the pack lasts, a note appears (“This pack lasts about 30 days, but deliveries come every 60 days. A shorter interval avoids running out.”).

This needs servings data on the product (servings per pack, optionally servings per day), see [Product data](09-product-data.md). Without it, the block behaves as if the setting were off.

### Many intervals, several subscription groups

- **Up to four plans** in a group appear as fields below the “Subscription” tab or as separate rows.
- **From five plans**, the theme shows one row with the name of the group (e.g. “Subscribe & save”) and the “Delivery interval” drop-down below it. Price, saving and unit price of the row belong to the interval in the drop-down; the suggestion that matches the supply is already set. Plans are counted per variant, as not every size has to offer every plan. Without JavaScript, every plan has its own row.
- **Several groups** on one product, e.g. “Subscribe & save” and “Pay in advance”: the name of the group appears above its rows. So choose group names in the subscription app that your customers understand. With a single group of up to four plans, the name does not appear.

### Prepaid subscriptions

With some subscription apps, customers pay for several deliveries at once, e.g. six deliveries for €48. The theme recognizes such plans by itself:

- **Comparisons always use one delivery.** Purchase options, product cards, the comparison, unit price, price per day and savings use €8.00 “per delivery”, together with “€48.00 upfront for 6 deliveries”.
- **What is paid today** appears on the buy button, in the sticky buy bar and in the cart: €48.00, together with “6 deliveries paid in advance”.
- A prepaid subscription is only preselected, or recommended by the calculators, if the product has no other subscription.

### The price changes after the first deliveries

If a plan has two price stages, e.g. 20% off the first delivery and 10% after that, the purchase options show “From €8.00” with “First delivery €8.00, then €9.00” below. The label names the highest discount as “up to −20%”. The price block, quick view and the cart item show the same sentence (in the cart for the chosen quantity). It also works the other way round, when the discount grows over time.

### Pre-order and “try before you buy” from an app

Apps for pre-orders or “try before you buy” also create selling plans, but without recurring deliveries. The theme does not treat them as subscriptions:

- They appear as a row in the purchase options but are not preselected. Exception: you only offer the product with such a plan.
- If the plan only charges part of the price at checkout, the purchase options, the quick view and the cart show “Due today: …”.
- The “Subscribe −x%” badge, the subscription savings, the fill bar with delivery dates and the calculators leave them out.

### “Product (subscription)” template

The `product.subscription` template places the purchase options directly below the price, before the key figures. Assign it to products you mainly sell by subscription: open the product → **“Theme template”** → `subscription`.

## 3. Preselect subscription

**Theme settings → “Product data” → “Preselect subscription”**. In new stores the setting is off in all three styles: Shopify recommends showing the one-time purchase when a page first loads. Turn it on if your store mainly lives from subscriptions (as in the Nordform demo store). In stores that already use the theme, an update does not change the saved value; switching to another style applies the value of that style.

When it is on:

- Products with subscription plans open with a subscription plan instead of one-time purchase.
- Links in the theme (product cards, search, recommendations) lead directly to the first plan, so price and selection match from the start.
- If the product page is opened without a plan (e.g. from a search engine), the theme selects the plan matching the supply, otherwise the first plan. The page already comes from the server this way: price, button and buy bar show the subscription right away, without reloading – also without JavaScript, in which case the subscription goes into the cart. The same applies to the “Featured product” block.
- Customers can choose “One-time purchase” at any time; that choice is kept.

If a product is set up in the app as “subscription only”, the first plan is always selected. Assign at least one plan to every variant in this case: Shopify doesn't accept a variant without a plan in the cart; the theme shows it as “Unavailable”, and routine and “Often bought together” don't offer it.

**Per product:** The product metafield from **“Metafield: preselect subscription”** (default `custom.subscription_default`, type **True or false**) decides for individual products whether the subscription is preselected – regardless of the theme setting. Without a value, the theme setting applies. Example tea shop: “Preselect subscription” on, the metafield set to “false” on the spices – tea opens with the subscription, spices with one-time purchase. The metafield applies wherever the setting does: links, quick add on cards, quick view and the product page.

## 4. Delivery timeline

With a subscription selected, a fill bar below the purchase option rows shows what the pack covers until the next delivery (the facts label, the “Fill bar” block, “Subscription in steps” and the cart use the same scale): the whole bar is the pack, dark until the next delivery (“30 days until delivery 2”), light with tick marks for the reserve that is left then (“+15 days”). If the pack lasts less than the interval, the rest up to the delivery stays empty (“22 days’ supply”). Without serving data the bar is full. With “Count reach in: Servings” the bar counts servings (“50 cups per pack”) and needs the servings per day for that, see [Product data](09-product-data.md#supply-in-servings-instead-of-days). The marks sit below it:

| Point | Example | Source |
|---|---|---|
| Today | “Today” | – |
| First delivery | “by Nov 25 · With you” | The same date as the “Delivery date” block (cut-off, processing time, transit time, product delivery time), see [Product page](06-product-page.md#delivery-date) |
| Next delivery | “Dec 26 · Delivery 2” | Order date plus the selected plan's interval – the way the subscription app triggers follow-up orders, and the same as in the cart |

Below it reads “Then every 30 days. Change or cancel in your account.” If there's no “Delivery date” block on the page, “With you” is left out. The dates are a preview based on the plan's interval; the dates in your subscription app are binding. Without JavaScript the bar shows “Today” and the next delivery counted from today; the purchase option rows stay selectable.

## 5. Subscriptions on product cards

Product cards of subscription products show the row “Subscription · −10%” above the price, with the highest percentage saving of the plans (position and content: [Badges](05-collections.md#badges)). If it does not apply to every delivery (“10%, 15% from the 4th delivery”), it says “up to” – likewise in the purchase options, the cart and the product comparison. For prepaid subscriptions the card shows the price per delivery with “€48.00 upfront for 6 deliveries” below.

If **“Quick add on product cards”** is on:

- Products **without** variants go straight to the cart – with the first subscription plan if “Preselect subscription” is on, otherwise as a one-time purchase. With a subscription, the card shows the subscription price with the one-time price struck through, and the button reads “Subscribe”; if the customer picks a size without a subscription on the card, it is a one-time purchase again.
- Products **with** variants: with **“Choose variants on the card”**, customers pick a flavor or pack size right on the card, and the button adds that variant with the first subscription plan (when “Preselect subscription” is on). Products with further options or subscription-only products open quick view, where customers choose the variant and purchase option. See [Collections and product cards](05-collections.md#variants-on-the-card).

## 6. Subscriptions in the cart

- Subscription items show the plan name as a small label and, below it, the supply with the next delivery, e.g. “Lasts 30 days · Next: 12/28”, with a narrow fill bar: full if the delivered quantity lasts until the next delivery. The next delivery is counted from the order date plus the interval, as on the product page (without a recognizable interval it is left out; without servings per pack the supply and the bar are left out).
- The price without the subscription is struck through next to the subscription price, so the saving stays visible.
- **Prepaid subscription:** the price covers all deliveries, with “6 deliveries paid in advance” above it; the struck-through price is the one-time price for the same number of deliveries. **Two price stages:** “First delivery €16.00, then €18.00” for the quantity of the item; with a discount on the item, the sentence is left out.
- **Change subscription:** a click on the plan of a subscription item (“Every 30 days · −10%”) opens the same list below it as the switch to a subscription (rows with checkboxes), with all plans of the variant and “One-time purchase” (not for products sold only as a subscription); the current plan is selected, and “Apply” switches. Keyboard focus then returns to the plan. Without JavaScript, the click leads to the product page.
- Items **without** a subscription whose product has a plan offer a switch: a text link “Subscribe and save €1.99” (the saving for the item’s quantity; where Shopify does not give the subscription price, “Subscribe and save 10%”) or “Switch to subscription”. With one plan for the variant, one click moves the item to it (only screen readers hear the plan name); if that plan is prepaid, the list opens first. With several plans the hint opens a list of the plans with plan name and saving (the first is selected; long names wrap and stay fully readable on phones), and “Apply” switches; if the savings differ, the hint reads “Subscribe and save up to €2.98”. Without JavaScript it leads to the product page.
- Dynamic checkout buttons (PayPal, Apple Pay, Shop Pay) are hidden on product pages with subscriptions because they cannot handle subscriptions.

## 7. Link the customer portal

The account in the header is Shopify’s **account component**: a click opens a sheet with sign-in (including “Sign in with Shop”) and the links of the **“Customer account main menu”**. Add the subscription portal link there:

1. Copy the customer portal address from your subscription app (with Shopify Subscriptions, “Subscriptions” appears in the customer account automatically).
2. Go to **Online Store → Navigation** and open **“Customer account main menu”**.
3. Add a menu item, e.g. “Manage subscriptions”, with that address.

Requirements: customer accounts are turned on under **Settings → Customer accounts**, and **“Show account”** is on in the **“Search, account, cart”** block.

## 8. Reordering without a subscription

For customers without a subscription there is the **“Reorder”** block (included on the home page): signed-in customers see their last order and add all available items back to the cart with one click. Subscription items are added as one-time purchases. For guests, the section is hidden.

If you like, the block estimates how long the items still last (“Lasts about 8 more days”) or only shows a short hint with a button once something is about to run out, see [Remaining supply](07-cart-and-checkout.md#remaining-supply).

## 9. Supply and savings calculators

Two product page blocks help customers decide on a subscription. Both only use your product data and prices – no claims about effects. They need **servings per pack** (optionally **servings per day**), see [Product data](09-product-data.md). If a product or variant lacks these values, the blocks hide themselves; the editor shows a note.

### Supply calculator “How long does it last?”

The calculator is a sentence: “At 2 cups per day, one pack lasts 25 days, until Jan 20.” Customers change the number in it (with minus and plus or by typing) and “per day” or “per week” and immediately see:

- **The result in the sentence:** how long one pack of the selected variant lasts (servings per pack ÷ usage).
- **The matching plan** in the line below (“Every 30 days fits.”): the subscription plan with the longest delivery interval the supply still covers (like the recommendation in the purchase options, with about 10 % leeway; calculated in whole days like the supply shown, so the calculator and the purchase options recommend the same plan). If every interval is longer than the supply, the shortest one is shown with a note. If the pack lasts more than twice as long as the longest interval, the calculator says that a one-time purchase fits better instead of recommending an interval.
- **“Choose this interval”** selects the plan in the “Purchase options” block; price, key figures and delivery timeline update as if chosen by hand.

The starting value is “servings per day” from the product data. The unit in the sentence follows the theme setting **“Serving label”**, e.g. “cups”, “doses” or “applications”.

With **“Collapsible”** the calculator becomes a row in the [data sheet](06-product-page.md#data-sheet-below-the-buy-button): the supply (“45 days”) shows even while it is closed and follows size and usage. The savings calculator can do the same (“saves €27.92”).

Settings: **Heading** (empty: “How long does it last?”), **Text**, **Enter usage per** day or week (default; customers can switch), **Pack in the sentence** (e.g. “one tub” or “one pouch”, also from a metafield; empty: “one pack”), **Input label** (only read by screen readers; empty: automatic), **Recommend matching subscription interval**. Without subscription plans the block only shows how long the pack lasts.

The result stands in the sentence on the lead color; sentence and plan follow every input.

Also available in the **“Featured product”** block: **“Show supply calculator”** (off by default).

### Savings calculator

Shows one large number, the saving per year, and two bars below it: one-time purchase and subscription in proportion to their cost. With “Let customers enter their usage” the usage stands above it as a sentence (“At 2 cups per day”). This is how it is calculated:

- **Packs** per year: 365 days ÷ supply, rounded.
- **One-time purchase:** packs × price of the selected variant.
- **Subscription:** the same packs; as many of them at the price of the matching plan as the plan delivers in a year (365 days ÷ delivery interval, rounded), the rest at the one-time price. Example: a pack lasts 22 days, the plan delivers every 30 days – 17 packs a year, 12 of them by subscription and 5 bought once. If the subscription app staggers the discount (e.g. “first 3 deliveries −20 %, then −10 %”), each step is included; prepaid subscriptions count with their price per delivery.
- **Savings:** the difference, large above the bars. Without a price benefit, number and bars are hidden.
- **Less packaging** (optional): grams of packaging one pack saves compared with buying new, × packs. Source: a number metafield (setting **“Metafield: packaging saved per pack (g)”**, e.g. `custom.packaging_saved`; variant metafield before product metafield, so the value can apply to the refill pouch only) or a fixed value.

Settings: **Heading** (empty: “Subscribe or buy once?”), **Text**, **Let customers enter their usage**, **Enter usage per** (only appears with it), **Input label**, **Show estimate note** (“Estimate … excluding shipping. Packs beyond your subscription deliveries are counted at the one-time price.”), plus the packaging fields (the **Label** appears once a packaging value is entered).

**Working together:** With both blocks on one page, they share the usage – an entry in the supply calculator also updates the savings. Turn off **“Let customers enter their usage”** in the savings calculator so there is only one input (as in the included product templates).

**Without JavaScript**, both blocks show the result for the starting value, without the input.

| Industry | Supply calculator | Savings calculator |
|---|---|---|
| Supplements (Refill) | “How long does a tub last?” – daily doses per day | Subscription vs. one-time purchase |
| Tea and spices (Mortar) | “How long does the tea last?” – cups per day | Favourite tea on subscription |
| Natural cosmetics (Pumice) | “How long does a refill last?” – applications per week | Refills on subscription, plus less packaging |

## 10. Set on subscription

The **“Build a set”** block can also sell subscriptions: customers choose their products and one plan for the whole set. This works when all products and variants in the set share the same plan, see [Set on subscription](07-cart-and-checkout.md#set-on-subscription).

## Common problems

| Problem | Solution |
|---|---|
| Supply or savings calculator missing | Fill in “servings per pack” for the product or variant. The savings calculator also needs a subscription plan with a discount or a packaging figure; if only another variant has a plan (e.g. the refill pouch), it appears once that variant is selected. |
| The calculator recommends no interval | Name the interval in the plan name or first option as a number plus day/week/month (section 1). |
| “Choose this interval” missing | The “Purchase options” block must be on the same page (or in the same “Featured product”). |
| Purchase options do not appear | Assign the plan to the product in the subscription app; check that the product template contains the “Purchase options” block. |
| No subscription choice in the set | Turn on “Offer set on subscription” and assign the same plan to all products and variants in the set; the note in the editor names the product that lacks it (section 10). |
| A drop-down appears instead of rows | From five plans in a group, the theme shows the “Delivery interval” drop-down (section 2). With up to four plans per group, they stay rows. |
| “Subscription policy” link missing | Enter a subscription policy under **Settings → Policies**. |
| No fill bar | Turn on “Show fill bar with delivery dates”; name the interval in the plan name or first option as a number plus day/week/month. |
| No price per day for subscriptions | Fill in the servings metafields, see [Product data](09-product-data.md). |
| English plan names on German pages | Save the plan in the subscription app without changes (generates the translations) or turn on “Name subscription plans with theme text”, see [Plan names in your store's language](#plan-names-in-your-store-s-language). Only the first way changes checkout and order confirmation. |
| “Manage subscriptions” link missing | Turn on customer accounts, add the link to the “Customer account main menu” (section 7), sign in as a customer. |
