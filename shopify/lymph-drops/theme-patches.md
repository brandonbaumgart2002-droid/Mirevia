# Theme edits outside the lymph-drops files (draft theme 192239599896)

These apply only when `template.suffix == 'lymph-drops'`; every other page is unchanged.

## sections/header.liquid (both logo spots)
```liquid
{%- if template.suffix == 'lymph-drops' -%}
  <div class="header__heading-logo-wrapper lp-pet-logo"><img src="{{ 'mirevia-pet-logo.svg' | asset_url }}" alt="{{ shop.name | escape }}" width="146" height="45" class="lp-pet-logo__img"></div>
{%- elsif settings.logo != blank -%}
```

## layout/theme.liquid (footer)
```liquid
{%- if template.suffix == 'lymph-drops' -%}
  <div class="lp-pet-footer">{% sections 'footer-pet-group' %}</div>
{%- else -%}
  {% sections 'footer-group' %}
{%- endif -%}
```

## sections/footer-pet-group.json
A copy of the store footer (custom-footer section) with pet copy and the
green/cream/orange palette. Edit it in the theme editor on the product page.

## Lymphur rebrand (23 Dec 2026, draft theme 192239599896, commit 553ce136)
- Header logo on lymph templates: `assets/lymphur-logo.svg` (source/make-lymphur-logo.py); footer logo `lymphur-logo-light.svg` via lp-pdp.css.
- `footer-pet-group.json` brand_name "Lymphur"; custom-footer copyright uses brand_name before shop.name.
- `layout/theme.liquid`: `site_brand` = "Lymphur" when template.suffix contains "lymph"; used in <title> and passed to meta-tags (og:site_name).
- `lp-lymph-map.liquid` credit: "Interactive zones added by Lymphur."
- Product template now references lymphur-tier-1/2/3.png, lymphur-compare-us.jpg, lymphur-bundle-cream.jpg, lymphur-life-lab/boxer/sofa.jpg.
- Product gallery: 8 new lymphur-*.jpg images (images/lymphur-v3); old mirevia-lymphur-* images detached from the product but kept in Files. Vendor "Mirevia Pet" -> "Lymphur".
- Packaging reference: images/packaging-v2/lymphur-packaging-v3.png. Hero, benefits, compare-us and tiers built from it by source/make-lymphur-composites.py; guarantee by make-guarantee-v2.py (GSRC=lymphur-life-lab.jpg).
- Pre-landers v1 + v2 (commit acb7667f): "It's called Lymphur™." (no "by Mirevia"); lymphur-pl-inside-v2.jpg and lymphur-pl-offer-v2.jpg (new packaging; Burdock tag hand-fixed); image pair uses lymphur-dropper.jpg.
- Product handle mirevia-pet-lymph-support-drops -> lymphur (23 Dec 2026). Shopify 301 redirect /products/mirevia-pet-lymph-support-drops -> /products/lymphur (keeps ?variant=). Pre-lander CTAs and lp-adv.liquid default link updated (theme commit 6654066c).

## Lymphur header, menu, contact and policy pages (23 Dec 2026, theme commits 51372cb9, 30144a26, 50969e7e)
- New store menu `lymphur-menu`: Home -> Lymphur product (follows the handle), Contact -> /pages/contact.
- snippets/lymphur-scope.liquid (new): prints "lym" on product.lymph-drops, the lymph pre-landers, page.contact and every policy page.
- sections/header.liquid: prepended a block that captures lym_scope and sets `logo_href` (/products/lymphur on Lymphur pages, else the logo_link setting) and `hdr_menu` (lymphur-menu on Lymphur pages, else the menu setting). Replaced `section.settings.logo_link | default: routes.root_url` with `logo_href`, the logo condition with `lym_scope == 'lym'`, and passes `menu: hdr_menu` to header-drawer / dropdown / mega menu.
- snippets/header-drawer, header-dropdown-menu, header-mega-menu: `section.settings.menu.links` -> `menu.links`.
- layout/theme.liquid: lym_scope captured next to site_brand; body gets `lym-site` and no `pp-site` on Lymphur pages; Lymphur footer (footer-pet-group) on all Lymphur pages; lp-pdp.css + lymphur-site.css loaded on contact and policy pages.
- sections/custom-footer.liquid: pp_footer forced off on Lymphur pages (keeps the green Lymphur footer palette).
- assets/lymphur-site.css (new) and templates/page.contact.json (Lymphur copy; FAQ answers reused from the product page FAQ).
- Policies: the app has no write_legal_policies scope, so policy text is drafted in policies/ for pasting in Settings > Policies.
- Pre-lander v2 (theme commit a6078748, 24 Dec 2026): Diane and Buster's backstory. New "He's Not 'Just a Dog'" section before the belly-rub scene (home at 8 weeks, the kids growing up and moving away, losing Rob three years ago, Buster as the last one at home) with lymphur-pl-door.jpg; Rob and the quiet house threaded through the nightly check, the sleepless nights, the ending, "Tonight, after dinner" and the P.S. v1 unchanged.
- Pre-lander v2 (theme commit 60392017): soft CTAs. cta_18 "Check availability", cta_vet "See if Lymphur is right for your dog", offer "See if the free gifts are still available", cta_41 "Get more good walks together". Guarantee + free shipping notes unchanged.
- Pre-lander v2 (theme commits 775935d9, f8b6a4b2, 1f28ac6b, 430c9b0d): final CTA (cta_41) removed; soft sticky bar "Free gifts with the 90‑Day Course · Check Availability" (links to the 3-bottle variant). lp-adv.liquid: new invisible `sticky_start` block (bar shows once it passes mid-screen; placed after "Searching at 11pm"), `sticky_link` setting, bottom spacer. Bar still hides while the offer box is on screen. lp-adv.css: solid white bar, bold text, rounded button, and display:block on the marker/spacer (the theme hides empty divs). v1 has no sticky label, so no bar.

## Product page premium pass (24 Dec 2026, theme commits d9cb8d3b, e4cba2da)
Studied lymphoria.co's product page (see source/lymphoria-pdp-teardown.md). Same sections, new look and copy.
- New `assets/lp-premium.css`, loaded by lp-product.liquid after lp-pdp.css. Serif section headings (Libre Baskerville via a new `serif_font` setting on the product section), deep green + cream palette, dark green buttons, mint icon chips, gold accents, hairline cards, rounded tops on the deep green sections.
- Section headings: text in [square brackets] renders as a serif italic phrase (all lp-*.liquid h2s).
- Buy box benefit rows now take `icon | title | one-line description`.
- Copy: headings get one italic phrase; benefit rows rewritten; "Low stock - selling fast" -> "Choose your supply"; shipping line "Packed in 1–3 business days · Free tracked shipping".
- Note: lp-product.liquid, lp-lymph-map.liquid and templates/product.lymph-drops.json had small differences between repo and theme before this pass. The same edits were applied to both; the theme copy is the source of truth.
- Orange in the product images recoloured to green and gold by source/recolor-badges.py (images/lymphur-v4): hero (headline + 90-day badge), guarantee, vs-tried ticks, herbs (labels + circle rims), signs (circle round "lymph"). Photos untouched.
  New Shopify files lymphur-hero-v4 / -guarantee-v4 / -vs-tried-v4 / -herbs-v4 / -signs-v4 swapped into the product gallery in the same positions; the old files are detached but kept in Files. The problem section now uses lymphur-signs-v4.jpg (theme commit 470bb017).
  Note: the product gallery is store-wide, so these show on every theme, not just the draft.
- Free gifts box (theme commits fb7e8bd1, 479c2ef5, 6bfea2de): bordered mint panel with a tab label "Bundle & unlock free gifts", open columns (picture, struck value, "FREE" + name), locked gifts blurred with a lock until the bundle that unlocks them is picked. lp-product.liquid: gift tag replaced by .lp-gift__value; names start with <strong>Free</strong>. ship_label "Global shipping". Same bundle logic, no subscription.

## Our Story founder page (theme commits f5fb3124, 638cb439)
- New `sections/lp-story.liquid` + `assets/lp-story.css` + `templates/page.lymph-story.json`; `snippets/lymphur-scope.liquid` now also matches the `lymph-story` suffix (Lymphur header/footer).
- Copy is the brief in `source/our-story-brief.pdf`, headline option 1. Blocks: hero, chapter, vet quote, values, sign-off, disclaimer.
- Empty photo slots show a dashed "Photo needed" box with what goes there; [PLACEHOLDERS] in text are highlighted yellow until replaced.
- Uses existing images: lymphur-pl-diagram.jpg (same diagram as the pre-lander), mirevia-vet-emily-hartwell.jpg, lymphur-herbs-v4.jpg.
- Shopify page "Our Story" (gid://shopify/Page/166038929688), handle `our-story`, suffix `lymph-story`, left UNPUBLISHED until the placeholders and real photos are in. Unpublished pages 404 even in theme preview.
- Navigation: `lymphur-menu` is now Home → Our story (page link) → Contact. Footer (footer-pet-group, theme commit a08245f4) Help column starts with "Our story" → /pages/our-story. Only the draft theme uses these, and the link 404s until the page is published.

## Founder voice message on the product page (theme commit 4c347a3c)
- New block `founder_audio` in lp-product.liquid (rendered by `snippets/lp-founder-audio.liquid`), placed in the template right above `tiers_5` as `founder_audio_1`.
- Kate's photo `shopify://shop_images/lymphur-kate-founder.jpg` (MediaImage 47616441188632) and the MP3 (GenericFile 47616441221400, cdn .../files/lymphur-kate-founder-message.mp3), 57 s. Copies in source/founder/.
- Waveform bars (48) are the RMS of the real recording, stored in the block's `waveform` setting. Play/pause, click or drag to seek, arrow keys on the waveform. Optional transcript setting (empty).
- Our Story images (theme commits e9f72bb3, 9ef8d103): hero = Kate and Charlie (user's photo, lymphur-story-kate-charlie.jpg); "It started with Charlie" = charlie-young + charlie-now; experts = development table (herbs, v1–v5 sample bottles, notes; no people); "Where Charlie is now" = charlie-loves; sign-off small photo = lymphur-kate-founder.jpg. Charlie images rendered on Polaris (GPT Image 2.5, 2K, 1:1) from the Kate and Charlie photo; copies in images/our-story/. Hero capped at 560px wide on desktop.
- [CHARLIE TODAY] filled in (theme commit 8852d4bd), without the "no more lumps" line (cure claim). [COUNTRIES] and [DR HARTWELL ROLE] removed (theme commit 9f103ffa): "across the world to create Lymphur" and "is Dr. Emily Hartwell." No placeholders left. Page still unpublished.

## Lymphur footer (theme commits 85bdd332, 1f972f04, 00871266, a6c97b09)
- New `sections/lymphur-footer.liquid` + `assets/lymphur-footer.css`. `footer-pet-group.json` (only used on Lymphur pages, see layout/theme.liquid) now holds just this section; the old `custom-footer` section is left in the theme, unused here.
- Look modelled on Lymphoria's footer, our own content: rounded deep-green gradient panel, faint botanical line art of the formula's herbs (Polaris, white lines → alpha PNG, `shopify://shop_images/lymphur-footer-botanical.png`), logo + tagline, "Tips for your senior dog" signup (Shopify customer form, tags newsletter,lymphur), Shop / Help / Policies columns, boxed vet disclaimer, copyright + payment icons.
- Policies column loops `shop.policies`, so only published policies show (no shipping policy yet, so no 404 link).
- Social icons dropped: the theme's social links point to huel.com.
- Theme gotchas handled: button gets `disable-global-button-styling`; `.lyf.lyf.lyf` + `--font-body-family-override` keep Poppins; `.lyf__art` forced `display:block` (base theme hides empty divs).

## Customer reviews section (theme commits 851da9bb, b6885586, 45cd7c49) + rating line hidden (701f3405)
- New `sections/lp-reviews.liquid` + `assets/lp-reviews.css`, added as `reviews` at the end of `product.lymph-drops` (after FAQ, above the footer).
- Data is Judge.me's: summary (average, count, histogram) from the `judgeme.review_widget_data` metafield; cards from Judge.me's public widget API (`api.judge.me/reviews/reviews_for_widget`, paged, `sort_by`/`sort_dir`, `filter_rating`).
- Design follows the user's reference: score + stars + count, clickable star histogram, green "Write a review" pill, "Showing 1 - N of X", filter + sort pills, 5/4/3/2/1-column masonry cards (left-to-right order), "Is this helpful?" thumbs, Load more.
- Names masked (first letter *** last letter of first name). Imported-review label setting exists ("Label on imported reviews") but is cleared at the user's request.
- Helpful votes POST to `judge.me/thumbs` (same as Judge.me's widget), one per review per browser (localStorage `lyr_votes`).
- Write a review: own modal posting to `api.judge.me/api/v1/reviews` (rating, title, body, name, email); Judge.me moderation applies. Not test-submitted, to avoid adding a junk review; client-side validation checked.
- Star rating line under the product title (block `rating_3`) disabled at the user's request.

## FAQ green panel (theme commit 026059ba)
- `sections/lp-faq.liquid` gains a `style` setting: "classic" (old list, the default) or "panel" (new). New `assets/lp-faq-panel.css` and `art` image setting.
- Panel, modelled on Lymphoria's FAQ: deep-green gradient, faint botanical line art (`lymphur-footer-botanical.png`, same as footer), centred white heading with the serif italic accent, questions split into two columns (first half left), translucent rows with a cream circular chevron that turns gold and rotates when open, answers open one at a time (`<details name>`), smooth height animation where supported, small print centred underneath. One column below 900px.
- Product template FAQ set to style panel, padding 80/80. FAQ JSON-LD unchanged. Copy unchanged.

## Contact page rebuild (theme commits f02fca4d, e97baf77) + 2-bottle default (d39a4c5f)
- New `sections/lymphur-contact.liquid` + `assets/lymphur-contact.css`; `templates/page.contact.json` now holds just this section (content carried over from the old mirevia-page-header / mirevia-contact / mirevia-faq sections, which stay in the theme unused here).
- Deep-green hero with botanical art, gold eyebrow, serif-italic accent, three reassurance chips (guarantee, free shipping, a real person replies); white form card overlapping the hero (Shopify contact form, same field names as before); cream "Before you write" panel with arrow links; "Quick answers" accordion rows on cream, FAQ JSON-LD kept.
- The theme paints every `<section>` cream, overridden on `.lyc__main`.
- Product page `default_tier` was 3 on the theme; now 2 (2 Bottles loads selected).

## Cart drawer (Lymphur, dark green, modelled on Lymphoria)
- `assets/lymphur-cart.css` and `assets/lymphur-cart.js` load only on Lymphur pages: `layout/theme.liquid`, inside the `lym_scope == 'lym'` stylesheet line.
- CSS is scoped to `body.lym-site #CartDrawer`, so ParaPatrol pages are unchanged.
- `snippets/lymphur-cart-scope.liquid` returns "lym" on Lymphur pages or when the cart holds Lymphur, because cart section re-renders have no page template.
- `sections/cart-drawer.liquid`:
  - The `pp_text_banner` block shows "Free shipping worldwide on every order" on Lymphur.
  - `{%- render 'lymphur-cart-upgrade' -%}` goes just before `#CartDrawer-LiveRegionText`.
- `snippets/lymphur-cart-upgrade.liquid` is the "Upgrade your supply" card: 1 → 2 bottles ("Most popular"), 2 → 3 bottles ("Best value").
  - The button swaps the line through `/cart/update.js` and re-renders the drawer (delegated click in `lymphur-cart.js`).
  - Variant `position` is blank in the cart context, so the next bundle is found by variant order.
- `snippets/cart-money_back_guarantee.liquid` shows "90-Day Money Back Guarantee" on Lymphur and drops the inline navy colour there.

## Everything goes to the Lymphur product page
- `snippets/lymphur-redirect.liquid` is rendered first thing in `<head>` (`layout/theme.liquid`).
  - Any page outside Lymphur scope is sent to `/products/lymphur`, keeping the query string, with `noindex`.
  - That covers the home page (where the checkout logo links), 404s, collections, search, blogs, old Mirevia/ParaPatrol pages and products.
  - Kept: cart, customer accounts, password page, gift cards, the theme editor.
- `sections/header.liquid`: `logo_href` is always `/products/lymphur`.
- Continue shopping goes to `/products/lymphur`: `snippets/cart-empty.liquid`, `sections/main-cart-items.liquid` line 243.
- Breadcrumb home links go to `/products/lymphur`: `sections/breadcrumb.liquid`, `content-sidebar.liquid`, `content-sidebar-v2.liquid`.
- Old URL redirects (31 to the archived FetchCam product, 1 to archived ReadySip) still 404 at their target. The theme then forwards those visitors to Lymphur.

## Track your order page (/pages/track-order)
- `sections/lymphur-track.liquid` + `assets/lymphur-track.css` + `templates/page.lymph-track.json` (reuses the contact page hero from `lymphur-contact.css`).
- Tracking number: shown inline with the official 17TRACK widget (`https://www.17track.net/externalcall.js`, `YQV5.trackSingle`). If the script can't load, it opens `t.17track.net/en#nums=…`. `?nums=NUMBER` on the page URL tracks straight away.
- Order number + email: GET to the 17TRACK app page `/apps/17TRACK` (app proxy) with fields `order` and `email`; the URL and both field names are section settings. Not verified against 17TRACK (its page sits behind a bot check), so test with a real order.
- Log in: `routes.account_login_url`, or "View my orders" (`routes.account_url`) when signed in.
- `snippets/lymphur-scope.liquid`: adds `lymph-track`. `snippets/lymphur-redirect.liquid`: `/apps/` paths are not redirected.
- `layout/theme.liquid`: the `lp-pdp.css` / `lymphur-site.css` line also loads for `template.suffix == 'lymph-track'` (fonts).
- Footer Help → "Track your order" now goes to `/pages/track-order`.
- Page created in admin: "Track your order", handle `track-order`, template `lymph-track`.
- Header: "Track order" added to the `lymphur-menu` navigation (admin menu, between Our story and Contact), so it shows on desktop and in the mobile menu.

## Pre-lander v2 colours (Lymphur palette)
- `sections/lp-adv.liquid`: new setting "Button and accent colours" (`palette`: classic | lymphur). `lymphur` adds `adv--lymphur` to the article.
- `assets/lp-adv.css`: `.adv--lymphur` overrides at the end: green #163f33 buttons with cream text and 10px corners (same as the product page), gold #c9a13b dots, quote bar, seal ring and FREE tags, leaf #2f6b55 eyebrows, mint #e4eee6 urgency and P.S. boxes. Problem callouts and crosses stay warm red.
- `templates/page.lymph-prelander-v2.json`: `palette: "lymphur"`. v1 (`page.lymph-prelander.json`) has no setting, so it stays on the classic orange.

## Product page sticky bar: Buy Now scrolls to the bundle box (theme only)
- `sections/lp-product.liquid` (theme copy): the sticky bar's button is now `<a href="#buy" data-lp-jump>` instead of a submit button for the cart form, so it no longer adds to cart.
- A small inline script right after the sticky bar scrolls smoothly to `.lp-tiers-wrap` ("Choose your supply"), leaving room for the header. It calls `stopPropagation()` because the theme's global `a[href^="#"]` handler (assets/global.js) would otherwise scroll to the top of `#buy` instead.
- Label stays the section setting `sticky_label` ("Buy Now"). Tested on mobile and desktop: lands with the bundles in view, cart stays empty.

## Founder message hidden; Diane's age
- `templates/product.lymph-drops.json`: the `founder_audio` block (Kate's voice message) has `"disabled": true`. Code, photo and audio settings are kept; turn it back on in the theme editor (eye icon on the block).
- `templates/page.lymph-prelander-v2.json`: byline is now "By Diane, 55, dog mum to Buster (9)".
- Pre-lander v2: new `text_meet` block straight after `text_intro`: "I'm Diane. I'm 55, and for the last nine years my best friend has been Buster…".
- Pre-lander v2: `image_3` (under "Let's just keep an eye on it") is now `lymphur-pl-needle-check.png`, a darker, low-key photo of Buster having the needle test with Diane holding him (Polaris GPT Image 2.5, 2K, 1:1; copy in images/). v1 still uses `lymphur-pl-waiting-room.jpg`.
- Pre-lander v2 photos re-rendered to look like real phone photos (Polaris GPT Image 2.5, 2K, 1:1; copies in images/, all saved under new names so v1 keeps the originals):
  - Hero: `lymphur-pl-hero-split-v2.png`, "What you feel" / "What's going on underneath" in a lived-in kitchen.
  - `image_6` nightly check: `lymphur-pl-nightly-split-v3.png`, Month 1 / Month 4 from above, no hands, lumps circled in red pen (v2 had a hand that faded out between panels; replaced).
  - `image_scale`: `lymphur-pl-scale-v2.png`, Buster on the bathroom scale reading 28.6 kg.
  - `image_16` (right after "It's called Lymphur™"): `lymphur-pl-intro-hand.png`, Diane's hand (55) holding the Lymphur bottle up in her kitchen with Buster eating behind. Replaces `lymphur-pl-inside-v2.jpg` (bottle and 7 herbs) on v2 only; v1 still uses that file.

## Packaging v5 (Labrador-head emblem replaces the paw print)
- Reference packshot: Shopify Files `lymphur-packaging-v5.png`; copies of every new image in `images/lymphur-v5/`.
- Built from the exact packshot (no AI): `lymphur-hero-v5.jpg`, `lymphur-benefits-v5.jpg`, `lymphur-compare-us-v5.jpg`, `lymphur-bundle-cream-v5.jpg`, `lymphur-tier-{1,2,3}-v5.png`.
- Emblem swapped on the existing image (rest untouched): `lymphur-herbs-v5.jpg`, `lymphur-vs-tried-v5.jpg`, `lymphur-guarantee-v5.jpg`, `lymphur-pl-intro-hand-v5.jpg`.
- Re-rendered on Polaris with the packshot as reference: `lymphur-dropper-v5.png`, `lymphur-bundle-v5.png`, `lymphur-life-{boxer,lab,sofa}-v5.png`, `lymphur-pl-inside-v5.png`, `lymphur-pl-offer-v5.png`.
- Product media replaced in place with fileUpdate (same IDs and order; file names keep the old v4 names): hero, benefits, vs-tried, herbs, dropper, guarantee, bundle. Product media is not theme-scoped, so this is already live.
- Theme refs updated in product.lymph-drops.json (life x3, tiers x3, compare-us, bundle-cream), page.lymph-prelander.json (inside, dropper, offer), page.lymph-prelander-v2.json (intro-hand, dropper, offer), page.lymph-story.json (herbs).
- Not changed, still showing the paw packaging: product media `lymphur-vet-quote.jpg` (fabricated vet endorsement, recommend removing) and `Lymphur_Dog_Care_Collage.png` (merchant-made collage). The header logo also still uses the paw mark.
- The local copy of templates/product.lymph-drops.json is stale; the theme copy is the source of truth.
- Pre-lander v2 `image_pair_20` left image ("A few drops on dinner"): `lymphur-pl-drops-before.png`, an evening phone photo in the same kitchen as `lymphur-pl-bowl.jpg`, with Diane's hands adding drops while Buster waits. v1 still uses `lymphur-dropper-v5.png` there.
- Pre-lander v2 disclaimer: the dramatised-story line is shortened to "Story and images are illustrative." (kept on purpose: the story and photos are not real customers).
- Header and footer logo: the paw is replaced by the Labrador-head emblem, traced to vector from the v5 packaging. Shopify Files `lymphur-logo-v5.svg` and `lymphur-logo-light-v5.svg`; `sections/header.liquid` (lines 659 and 704) and `sections/lymphur-footer.liquid` (line 24) now use `| file_url`.
- Pre-lander v2: the "what I tried" photo is now `lymphur-pl-tried-v5.jpg`, the user's photo. The masthead "Advertorial" badge is blanked (`masthead_badge: ""`). v1 is unchanged.
- New 1:1 product image "Flowing vs sluggish lymph", using the same tube animation as the product page mechanism section: `images/lymphur-v5/lymphur-flow-1x1.{png,mp4,gif}`. Source is in `images/lymphur-v5/flow-1x1/index.html`. Not uploaded to the product yet.
- The flow image is added to the product gallery as an animated GIF (MediaImage 47762099175704) in position 3, after the signs image. Checked that the storefront serves it as an animated image/gif.
- Product page: the `vet` section (lp-vet, Dr. Emily Hartwell) is hidden. Pre-lander v2: text_27, quote_28, text_29 and cta_vet are hidden. The v2 offer_40 is now a plain step-by-step "Try Your Dog’s Backlog Flush Today" CTA with no images, using the new `plain` checkbox on the offer block (`.adv-offer--plain` in lp-adv.css). The theme copies of sections/lp-adv.liquid, assets/lp-adv.css and product.lymph-drops.json are the source of truth.
- New 1:1 three-tile product image: `images/lymphur-v5/lymphur-tiles-1x1.jpg` (2160²). The tiles read "When ‘just watch it’ isn’t enough", "7-herb lymphatic blend" and "More good years together". The photo is a Polaris render of the evening sofa scene with a sleeping senior Lab (job 1798712946341). Source is in `images/lymphur-v5/tiles-1x1/`. Not uploaded yet.
- The three-tile image is now the first product gallery image (MediaImage 47762655150360). Checked on mobile: it shows first, followed by benefits, signs and the flow GIF.
- Product page title block `title_2`: the custom headline is cleared, so the H1 now shows the Shopify product title "Lymphur™ Lymphatic Support Drops". The subheading is unchanged. The theme copy of product.lymph-drops.json is the source of truth.
- Three-tile image: the photo is now a kitchen counter shot with the bottle beside a steel bowl of kibble (Polaris job 1798717381410). It was swapped in place on MediaImage 47762655150360 with fileUpdate, so it stays first in the gallery. The old evening sofa photo is kept as `tiles-1x1/lymphur-life-evening-v5.png`.
- New e-guide "The 5-Minute Lymph Massage", a 16-page A4 PDF intended as the free gift for the 2-bottle bundle: `images/lymphur-v5/massage-guide/lymphur-5-minute-lymph-massage.pdf`. The HTML source and images are in the same folder. Photos are Polaris renders: cover 1798718240231, steps 1798718292629 to 1798718311350. The lymph map is Suami et al. 2013 (CC BY), credited on page 6.
- Bundle gifts changed. The 2-bottle bundle now gets the eBook (product `the-5-minute-lymph-massage-guide-ebook`, gid 10758849462552, digital, $0, DRAFT until the PDF is attached). The 3-bottle bundle gets the eBook plus the Gentle Massage Brush; the Soothing Massage Gel is dropped. tiers_5 gift_2 and gift_3 are updated, and the v2 offer step 2 now names both gifts. The automatic BXGY discounts 1591167385880 and 1591167418648 were re-pointed (live).
- Comment under the buy box (block `comment_15`, which exists only in the theme because it was added in the editor): changed to Susan Mitchell's review, word for word, with her photo `shopify://shop_images/lymphur-review-susan-mitchell.jpg` (MediaImage 47764651606296). The user confirmed she is a real customer and consented. The featured-review block review_8 stays empty and hidden.
- Bundle tiers: the note now shows only "N-day supply". A per-bottle price (`.lp-tier__per`, rounded) is shown under the crossed-out price.
- The 3-bottle BXGY discount now covers only the Massage Brush (get 1). The eBook is $0, so it needs no discount.
- Bundle tiles: the "Save X%" pill next to the bundle name is removed.
- Comparison section: new Polaris photos for the other two columns (jobs 1798720282193 and 1798720286075), uploaded as lymphur-compare-prebiotic-v2.jpg and lymphur-compare-mushroom-v2.jpg. Column 3 is now "Mushroom powder".
- New 1:1 gallery image `images/lymphur-v5/lymphur-compare-1x1.jpg`, headline "Support the drain, don't just watch the lump" (MediaImage 47764842184984, gallery position 5, after the flow GIF). Source is in compare-1x1/.
- eBook product image replaced in place with a transparent PNG (MediaImage 47764595474712). The CDN filename still ends in .jpg, but the file is served as an RGBA PNG.
- Comparison 1:1 image: the headline now matches the other gallery images (Poppins 700 at 60px, second line in leaf green #2f6b55, not italic, ending with a period). The background is #f4efe4, as in the flow image. Replaced in place, so the gallery position is unchanged.
- Comparison 1:1 image: the headline is now "Why chews and powders didn't help. / They weren't made for the drain." at 52px. Replaced in place, with the alt text updated.
- Comparison 1:1 image: the headline is now "Lymphur vs. / what you've already tried." at 62px, echoing the old vs-tried image. Replaced in place.
- Bundle images: three 1:1 "What's included" images, one per bundle, in Shopify Files as lymphur-bundle-1/2/3.jpg (MediaImage 47787658019096, 47787658051864, 47787658084632). They are NOT product media. Each shows the bottles, the free gifts, free global shipping and the 90-day guarantee; source is in images/lymphur-v5/bundle-images/. The tiers block has new image_picker settings bundle_img_1..3. An overlay `.lp-gallery__bundle` is placed over the gallery, and lp-pdp.js shows the matching image when a tier is changed. It hides on a thumbnail click, the close button, or a swipe. It stays hidden on page load. Tested in the preview: tiers 1, 2 and 3 each show their own image, and it hides on a thumbnail click.
- The eBook now has a $14.99 value (changed in admin), so the 3-bottle BXGY once again covers the eBook + brush (get 2). Cart test: 2 bottles makes the eBook $14.99 → $0; 3 bottles makes the brush $24.99 and the eBook $14.99 both → $0.
- Pre-lander v2 "drain" text: now names processed kibble, medication, flea/tick treatments and lawn chemicals as the load the drain has to clear. It is framed as workload, not as the cause of lumps. v1 is unchanged.
- Pre-lander v2 image_25: the notebook photo is replaced by lymphur-pl-routine-table.jpg (MediaImage 47793302372632). It is an iPhone-style shot of the daily checklist with the printed massage guide. v1 still uses the notebook photo.
- Pre-lander v2: the paragraph above image_25 now describes the daily checklist (drops in dinner, five minutes of massage, a short walk) to match the new photo, and keeps the Sunday measuring and vet lines.
- Bundle images v2, in the style of the reference examples: products on a clean cream/sage backdrop with a leaf shadow (Polaris job 1798883863918), a "FREE GIFT(S)" starburst, gift labels, and pills for the 90-day guarantee and free global shipping. They replace lymphur-bundle-2.jpg and -3.jpg in place (same MediaImage ids). Source is in images/lymphur-v5/bundle-images-v2/. bundle_img_1 is cleared, so picking the 1-bottle tile hides the overlay and scrolls the gallery back to the first image (the kitchen three-tile hero). Tested: tier 3 shows bundle 3, tier 2 shows bundle 2, tier 1 hides the overlay and sets scrollLeft to 0.
