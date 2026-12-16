# Mirevia Pet – Lymph Support Drops product page

A long-form product page for a dog lymph-support supplement. It follows the selling flow of top-performing single-product pet supplement stores, with original copy and design. It lives in the theme **Mirevia Pet – Lymph Drops PDP (draft)**, a copy of the live theme, and is used by the draft product **Mirevia Pet™ Lymph Support Drops** (template `lymph-drops`).

## Page order

| # | Section file | What it does |
|---|---|---|
| 1 | `lp-product` | Gallery, social-proof line, benefit bullets, bundle cards (1/2/3 bottles with "each" price and badges), price + saving, add to cart, guarantee line, payment icons, featured review, accordions (What's inside, How to use, Dosage table, Safety, Shipping), sticky add-to-cart bar |
| 2 | `lp-photo-strip` | Customer photo strip (anchor `#reviews`) |
| 3 | `lp-problem` | "Sound familiar?": image + numbered symptom cards |
| 4 | `lp-mechanism` | How the lymph system works: 4 steps + "flows well vs slows down" columns + button |
| 5 | `lp-ingredients` | Ingredient cards (anchor `#ingredients`) |
| 6 | `lp-stories` | Customer stories, alternating photo/text. **Hidden until you add real stories.** |
| 7 | `lp-steps` | "What to expect" timeline (Week 1 → Month 3) |
| 8 | `lp-steps` | "As easy as dinner time" 3-step how-to |
| 9 | `lp-compare` | Comparison table: you vs wait-and-see vs chews |
| 10 | `lp-guarantee` | 60-day guarantee seal + button |
| 11 | `lp-faq` | FAQ accordion (also marked up for Google) + legal small print |

Every "Shop now" style button scrolls back to the buy box (`#buy`) unless you give it a link.

## Before you publish, fill these in

- **Product photos**: upload them to the product in Shopify admin. The gallery, sticky bar and thumbnails use them.
- **Section images**: photo strip, problem image, ingredient photos, guarantee badge (optional). Add them in the theme editor.
- **Prices**: the draft product uses placeholder prices of A$49.95 / A$84.95 / A$109.95, with compare-at prices of A$59.95 / A$119.90 / A$179.85. Change them in admin.
- **Supply notes** on the bundle cards ("1-month supply" etc.) must match your bottle size and dose.
- **Ingredients and dosage table**: these are placeholders and **must match your bottle's label**.
- **Guarantee**: the page says 60-day money-back guarantee in four places (buy box, comparison table, guarantee section, FAQ). Change them all if your policy differs.
- **Comparison table**: make sure every tick is true.
- **Reviews**: the featured review card in the buy box and the "Stories" section only show real reviews. Add them, then turn the Stories section on. The star rating appears automatically once your review app has reviews.
- **Claims**: copy is written as general wellness support ("supports", "traditionally used"), with a vet-first safety note and a disclaimer. Pet products sold in Australia with therapeutic claims can fall under APVMA rules, so keep claims at this level unless you've checked.

## Install on another theme

Copy `sections/*`, `assets/*` and `templates/product.lymph-drops.json` into the theme (Shopify CLI `shopify theme push --only ...` or paste them in **Edit code**), then set the product's theme template to `lymph-drops`.
