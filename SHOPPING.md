# Shopping: sending lists, prices, habits

Goal: take the Aisle list to a store (delivery or pickup), pick the right product at each store, and over time learn habits.

- **MS1**: know what's reachable, match list items to products, send lists. *(in progress)*
- **MS2**: compare prices across stores.
- **MS3**: learn habits: usual products (flexible when out of stock), what's running low, what kind of trip is due.

Say **"send my Costco list"** (or Walmart, Thrive, Aldi…) in a Claude session on this repo. The steps Claude follows are in [.claude/skills/shop/SKILL.md](.claude/skills/shop/SKILL.md).

## What each store allows

| Store | Send a list | Prices | Past purchases |
|---|---|---|---|
| **Instacart stores** (whichever deliver to you) | **Yes.** Claude fills a cart; you check out in Instacart | You see them; Claude doesn't | Not shared by Instacart |
| **Walmart** | **Yes, by link.** Claude finds products with HasData's Walmart server, then builds one "add to cart" link | **Yes**, from HasData | Receipts not reachable yet |
| **Thrive Market** | **Checklist.** No API or connector can fill the cart | From receipts | **Yes**, from order emails |

### Walmart setup (once)

1. Make a free HasData account (1,000 credits a month, about 100 Walmart searches; no card).
2. In the Claude cloud environment's settings, add a **Network secret**: host `mcp.hasdata.com`, header `x-api-key`, value = your key. On your own computer, set `HASDATA_API_KEY` instead.
3. Start a new session. The `walmart` server in [.mcp.json](.mcp.json) loads by itself.

The Walmart cart link (`affil.walmart.com/cart/addToCart?items=ID|QTY,…`) isn't documented by Walmart. It needs a real test.

## Usual products

Your choices and history live in a private Google Sheet, **Aisle usual products**, never in this repo (it's public).

- **Usual products** tab: for each list item and store, the product you normally buy and how strict to be.
- **Purchases** tab: one row per receipt line. Times bought, last bought and last price are calculated from it.

| Match | Meaning | Example |
|---|---|---|
| **Exact** | Only this product. If it's missing, ask | One specific peanut butter |
| **Brand** | Same brand or line, any size | Free & Clear dish soap |
| **Similar** | Anything that fits | Bananas, lemons |

When you swap a product in a cart, Claude updates the sheet, so preferences follow what's actually in stock.

## Open gaps

- **Walmart history:** forward receipts, or connect a purchase-history service (third party; privacy tradeoff).
- **Thrive sending:** checklist for now. Claude in Chrome could fill the cart in your own browser.
- **Instacart prices (MS2):** Claude can't read them, and they often run higher than in store. Walmart prices come from HasData.
