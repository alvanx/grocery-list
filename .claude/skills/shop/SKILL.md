---
name: shop
description: Send the Aisle grocery list to a store (any Instacart store, Walmart, or Thrive Market), matching each item to the household's usual product. Use when the user asks to send, shop or order the list, fill a cart, or asks what they usually buy where.
---

# Send the list to a store

This repository is public. Purchase history, product choices and links to the user's files never go into it. They live in the user's own Google Sheet and Claude memory.

## Where things are

- **The list.** The user's "Aisle" Claude artifact keeps it in its database. Call `db_whoami` on the artifact, then `db_get` with path `data/users/<id>/state`. Items with `done: false` are still needed. An item's `stores` holds store ids; their names are in `state.stores`. No store means Anywhere. `once: true` marks a one-off.
- **Usual products.** The Google Sheet "Aisle usual products" (find it in Drive by title). Tab **Usual products**: List item, Store, Product, Size, Match, Store item ID, Notes; the other columns are formulas. Tab **Purchases**: one row per receipt line. Read the Sheets reference in the google-workspace skill before writing to it.

## Steps

1. **Store.** Use the store the user names. Take the still-needed items tagged for that store. Include Anywhere items unless the user says otherwise.
2. **Match** each item using its row for that store in Usual products:
   - **Exact**: that product only. If the store doesn't have it, ask.
   - **Brand**: same brand or product line, closest size.
   - **Similar**: anything that fits the item's name.
   - **No row**: pick the best match and list it as new, for the user to confirm.
3. **Send.**
   - **Instacart stores** (Aldi, Costco, Hy-Vee and others): the Instacart `cart` tool with `retailer_name` and `quick_add_search_queries` (product names only, no sizes). For Exact items, check with `search_products` first. Then show the cart. Never check out.
   - **Walmart**: the `walmart` server's search tool gives each product's item id. Reuse the Store item ID from the sheet when there is one: each search costs 10 HasData credits, and the free plan has 1,000 a month. Build one link, `https://affil.walmart.com/cart/addToCart?items=ID|QTY,ID|QTY`, and give it to the user to open while signed in to Walmart. This link is undocumented. If it fails, try `https://affil.walmart.com/cart/buynow?items=ID|QTY` for a single item, and tell the user.
   - **Thrive Market**: no cart access. Give a checklist with the usual product and size for each item.
4. **Write back** to Usual products: add rows for new items, and record the product, size and Store item ID the user kept. Ask before changing an Exact row.
5. **Report** in a few plain lines: what was added, what needs a choice, and the link or cart to open.

## If something is missing

- **No `walmart` tools:** the HasData key isn't set. The user adds it in the cloud environment's settings, under Network secrets, for host `mcp.hasdata.com` with header `x-api-key`, then starts a new session. On their own computer, they set `HASDATA_API_KEY` instead.
- **No Instacart tools:** the Instacart connector is off or disconnected in this chat.
