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
