# Pasting the Lymphur policies into Shopify

The Shopify connection can't edit policies (it has no `write_legal_policies` access), so these are pasted by hand.

1. Open Settings → Policies: https://admin.shopify.com/store/ivu9q3-0y/settings/legal
2. For each policy below, click it, click the `<>` (Show HTML) button in the editor toolbar, select all, paste the file's contents, then Save.

| Policy in admin | File | What changes |
|---|---|---|
| Refund policy | refund-policy.html | 30-day returns → 90-day money-back guarantee; Lymphur wording |
| Terms of service | terms-of-service.html | Every "Mirevia" → "Lymphur"; [LINK] placeholders → real policy links |
| Contact information | contact-information.html | Trade name Mirevia → Lymphur |
| Shipping policy (new) | shipping-policy.html | Free worldwide shipping, 1–3 days packing, 6–12 days delivery |
| Privacy policy | none | Already says Lymphur |

The support email is still Customersupport@mirevia.com.co in all of them. It's the store's only working inbox, so it was kept. Once you have a Lymphur address, swap it in these files (and in Settings → Store details) before pasting.
