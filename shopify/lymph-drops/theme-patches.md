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
