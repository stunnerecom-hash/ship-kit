# Site fixes, items A to H, 2026-12-23

Draft theme: `Claude Work - Site Fixes Dec 2026` (`gid://shopify/OnlineStoreTheme/191714853168`), duplicated from live 188849455408 on 2026-12-22 22:31 UTC. Not published.

## Live changes (one product)

**Yarbo Lawn Mower Pro Module**, product 15236973723952, changed 2026-12-22 between 22:31 and 22:48 UTC. The old main photo showed the Core as well, but the product is the module only.

| | Before | After |
|---|---|---|
| Main photo | MediaImage/44705190838576 `Yarbo_M1_1.png` (Core and module) | MediaImage/44702781374768 `Yarbo_MPRO_2_...png` (module only) |
| Alt text of the new main photo | Yarbo Lawn Mower Pro Module | Yarbo Lawn Mower Pro Module on its own, front view on a white background |

Old order: 44705190838576, 44705190773040, 44702781374768, Video/44705206337840, 44705190805808, Video/44705206370608. Nothing removed.
Rollback: `productReorderMedia` to move 44702781374768 back to position 2 (zero based), then restore the old alt text with `fileUpdate`.

## Draft theme changes

| File | Before | After |
|---|---|---|
| `snippets/yap-buybox-trust.liquid` | iSkim on its own: "each robot keeps its own Beatbot warranty, 24 or 36 months by model" | "Beatbot warranty, 36 months on the main body" (by handle; bundles unchanged) |
| `snippets/yap-bb.liquid` | Same bundle wording for the iSkim | "36-month warranty" (by handle; bundles unchanged) |
| `templates/index.json` | Beatbot tile: "...and a station that empties itself." | "...and a station that rinses the filter and empties the debris for you." |
| `templates/product.yap-beatbot.json` | "continental US" in the delivery FAQ and closing note | "contiguous US" |
| `sections/bd-specs.liquid` | Printed "continental US" from `bb-copy` | Swaps it to "contiguous US" when printing. `bb-copy.liquid` itself was not edited |

Rollback: do not publish the draft, or copy these five files from the live theme.

## Checked, no change needed

- A: main photo of all 172 active products viewed. Only the module above was wrong.
- B: the 6 trimmer bundles show their new image first.
- D: "Complete system" kit lines already render on Y40 and Y40P bundles.
- F: the Beatbot tile was already on the homepage.
- E: warranty lines on all 10 Beatbot pages and the collection match https://beatbot.com/pages/warranty-policy (read 2026-12-23). Choosing guide and FAQs are present. SEO descriptions no longer say "continental".
- Shipping quote for a Sora 70 and an iSkim to Chattanooga, TN came back as Standard, $0.00 (one address only).

## Decision: iSkim template

`yap-beatbot` does not fit the iSkim (15408402399536). `bb-copy.liquid` treats any handle containing "iskim" as a floor robot bundle, so the page would describe an AquaSense 2 bundle. Not assigned; it stays on the default template.

## Preview check (item G)

Used the browser preview at 390 and 1440 wide. Covered: homepage, `/collections/beatbot`, `/collections/wybot` (phone only), `/cart` empty and with an item, `/pages/support`, `/pages/faqs`, all 11 Beatbot products (Sora 70 and iSkim at both widths, the other 9 at 1440 only), and at least one product on every other template in use.
No Liquid errors, no sideways scroll, no missing buy or notify buttons. No "Call Now To Order", "every inquiry" or 15% restocking wording. "Warehouse" appears only for a supplier's own warehouse. Checkout itself was not run.
