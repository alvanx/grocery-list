# Shopping: sending lists, prices, habits

Goal: take the Aisle list to a store (delivery or pickup), pick the right product at each store, and over time learn habits.

- **MS1** — know what's reachable, match list items to products, send lists. *(in progress)*
- **MS2** — compare prices across stores.
- **MS3** — learn habits: usual products (flexible when out of stock), what's running low, what kind of trip is due.

## What's reachable (Dec 2026)

| Store | Send a list | Prices | Past purchases |
|---|---|---|---|
| **Instacart stores** nearby: Aldi, Costco, Hy-Vee, Fareway, Target, Sam's Club, Natural Grocers, Fresh Thyme | **Yes.** Claude fills a cart at one store; you review and check out in Instacart | Shown to you, not to Claude | Not shared by Instacart (card statements show only occasional orders) |
| **Walmart** | Not on Instacart. Maybe a Walmart "add to cart" link built from Walmart item numbers (untested) | No | Receipts go to another household inbox, not reachable yet |
| **Thrive Market** | No way to fill the cart. Claude can make a checklist of your usual products | From receipts | **Yes.** Order emails list every item, size, member price, quantity |
| **All stores** | — | — | Card statements (Monarch) show where and when you shop, and how much, but not items |

Where you shop most (Sep–Dec 2026, card statements): Walmart and Aldi most often, then Hy-Vee; Costco now and then; Thrive about every 1–3 months.

## How sending works

1. Aisle saves your list to your Claude account, so Claude reads it directly. No copy and paste.
2. You say *"send my Costco list"*. Claude takes the items you still need that are tagged Costco (and Anywhere items, if you want).
3. Each item is matched to a product using **usual products** (below), then added to an Instacart Costco cart.
4. You open Instacart, swap anything you don't like, and check out. Claude never places the order.

## Usual products (the matching memory)

For each list item, per store: the product you normally buy, and how strict to be.

| Strictness | Meaning | Example |
|---|---|---|
| **Exact** | Only this product. If it's missing, ask | Peanut butter at Thrive: Creamy, Dark Roasted, 16 oz jar |
| **Brand** | Same brand or line, any size | Dish soap at Thrive: Free & Clear, any size |
| **Similar** | Anything that fits the description | Bananas, lemons, cilantro |

- Starts from receipts (Thrive now, others later) and from what you pick or swap in each cart.
- Swapping a product updates the usual one, so preferences follow what's actually in stock.

## Open gaps

- **Walmart sending:** test the add-to-cart link, or use Claude in Chrome to fill the cart in your own browser.
- **Walmart history:** forwarded receipts, or a purchase-history connector (third party; privacy tradeoff).
- **Thrive sending:** checklist, or Claude in Chrome.
- **Prices (MS2):** Instacart prices can run higher than in store, and Claude can't read them. Needs its own approach.
