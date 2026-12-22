# Aisle: spec for v0.5 (sending lists to stores)

Builds on [DESIGN.md](DESIGN.md) and [SPEC.md](SPEC.md) (v0.4).

**Goal:** go from the list to a filled store cart in a tap or two. The app learns what each person likes, so a short list ("coffee") turns into *their* coffee.

Later milestones use the same data:
- **v0.6:** compare prices across stores.
- **v0.7:** spot what's running low and what kind of trip is due.

## Principles

1. **Works without AI.** Every store gets a path that needs no assistant, even if it's only a checklist.
2. **Your own AI is a bonus.** People can connect Aisle to the assistant they already use (Claude, ChatGPT…). Where stores won't let an app fill a cart, the assistant can, using its own store connections.
3. **Every send reports back.** Whichever path is used, the app learns what was added, swapped or missing. If nothing reports back, the app asks the person.
4. **Preferences are hints, not locks.** When something's out, the app picks the next best thing and says so, unless the person said "only this one".

---

## 1. Preferences

Each item can carry two layers. Both are optional and filled in over time, never through a setup form.

**What I like (any store)**
- Brands, in order of preference
- Must-haves: organic, gluten-free, unscented…
- Avoid: brands or ingredients
- A short note: "whole bean, medium roast"

**My usual at each store**
- Product name, size, photo, the store's product number, last price
- How strict to be:

| Setting | Meaning | Example |
|---|---|---|
| **Exact** | Only this product. If it's missing, ask | One specific peanut butter |
| **Brand** | Same brand or line, closest size | A dish soap brand |
| **Similar** | Anything that fits the item and the "what I like" layer | Bananas |

**How preferences get filled in**
- **Asked once:** the first time an item is sent to a store, the review screen asks one quick question: pick a product, or "any brand is fine".
- **Learned:** whatever ends up in the cart becomes the usual. A swap the person keeps becomes the new usual.
- **Told:** "I only buy unscented" said to a connected assistant is saved too.

Where to see them: the item's **⋮** → **Preferences**.

## 2. Ways to send, store by store

| Store | Without AI | With the person's assistant |
|---|---|---|
| **Instacart stores** (Costco, Aldi, Hy-Vee, Target…) | **Instacart shopping-list link.** The app sends the list with hints (brands, organic and similar, exact product numbers). Instacart opens with items matched; the person picks the store (Instacart remembers it) and adds everything. Needs Instacart's developer program. | The assistant's Instacart connection searches the real store and fills the cart. |
| **Walmart** | **Review screen, then one "add to cart" link.** The app suggests a product per item, the person fixes any wrong picks, and Walmart's cart opens filled. The link isn't documented by Walmart; it works once signed in with a store set. | Walmart's own app inside ChatGPT, after linking a Walmart account. |
| **Kroger stores** (later) | Kroger offers an official cart connection. | — |
| **Thrive Market and others** | **Checklist:** each item with its usual product and size, to check off in the store's own app. | An assistant that can use a browser. |

## 3. The send flow

1. In a store view, tap **Send to Costco**.
2. **Review screen:** one row per item.
   - The suggested product (or "Instacart will match").
   - **New:** no preference yet. One tap to pick or say "any is fine".
   - **Not sold here:** see section 4.
3. Tap **Send**. The cart opens in the store's app or site.
4. The items change to **In cart · Costco**: still on the list, greyed, not yet checked off.
5. Next time the app opens: **"Did your Costco order go through?"**
   - **Yes:** everything is checked off, and purchase dates are recorded (they power v0.4 suggestions).
   - **Some were missing:** tap the missing ones. They go back on the list (section 4).

With an assistant, steps 1–4 happen in the chat instead. The assistant reports the results, so step 5 is usually already answered.

## 4. Can't find

| Situation | What happens |
|---|---|
| **The store doesn't sell it** (cilantro at Costco) | It stays on the list, tagged "not at Costco", and isn't sent there again. If it has another store tag, it moves there. |
| **The usual product is out** | **Brand / Similar:** the next best match by the person's preferences, marked as a swap. **Exact:** ask first. |
| **Out of stock at delivery time** | The store's own replacement settings handle it. If the item didn't arrive, the "anything missing?" question catches it. |

Nothing is dropped silently.

## 5. Connecting your own assistant (MCP)

This extends "Connect any AI" in [SPEC.md](SPEC.md). The person adds Aisle as a connector in their assistant once. After that, any of these works:

- In the assistant: **"Send my Costco list to Instacart."**
- In the app: **Send with my assistant** opens the assistant with that request already typed, where the assistant allows it. Otherwise it's copied, ready to paste.

**What Aisle offers the assistant**

| Tool | What it does |
|---|---|
| **Get the list for a store** | Items still needed there, with quantities and both preference layers, including the usual product's number at that store. It also returns short instructions: match by these rules, then report back. |
| **Report a send** | For each item: added, swapped, not found or skipped. Also the product, brand, size, the store's product number, price, quantity and a cart link. |
| **Save a preference** | Saves what the person says in the chat ("only unscented"). |
| **Add, read, check off** | As in SPEC.md. |

A ready-made **"Send my list to a store"** prompt makes it one click in assistants that support saved prompts.

**What comes back, and why it matters**

| Data | Used for |
|---|---|
| The product picked at each store | Next send is exact: no search, no guessing |
| Swaps the person kept | Preferences follow what's actually in stock |
| Not found | Remember what a store doesn't sell, and move to the next store |
| Price | Price history per store (v0.6 comparisons) |
| Date and quantity | When things run low (v0.7) |

If the assistant doesn't report back, the app asks "anything missing?" as in section 3, so the history stays complete.

## 6. What this needs

- **An online server with sign-in.** It's needed for the assistant connection, to keep store keys off phones, and for other people's phones. SPEC.md already picked Cloudflare. Home sync can stay for personal use.
- **Instacart developer program:** a free account, then approval for the full key. Approval asks for a short screen recording of the app.
- **Product search for Walmart's review screen:**
  - **HasData:** paid per search; it scrapes Walmart's site, so check its terms before launch.
  - **Walmart's affiliate program:** read-only; needs approval.
- **Privacy:** purchase data stays with each person, and they can export or delete it.

## 7. Build order

1. ✅ **Preferences on items, the "In cart" state and the "did it go through?" check.** Built (v0.5, below). Works today, with no server.
2. **Checklist send.** Works for any store. A first version is in: **Copy list** on the send screen.

### What step 1 built

- **Preferences:** an item's **⋮** → **Preferences** opens a full page: brands, must-haves, a note, avoid, and the usual product per store (product, size, product number or link, Exact/Brand/Similar). Saves as you type. In a store view, the usual product there shows under the item's name.
- **Send list** (in a store view): every item still to buy there, each with its usual product or preferences, or **New** if it has none. Tap one to set it. Uncheck what you'll get elsewhere. **Not sold here** takes it off that store for good (undo in the item's **⋮**).
  - **Copy list:** plain text with products, to paste into a store's app or an assistant.
  - **Mark as in cart:** the items turn grey with an **In cart** tag and stop counting as to buy.
- **"Did your Costco order go through?"** appears once you've left the app and come back (or after 20 minutes): **Yes, all of it**, **Some were missing** (tap those; they go back on the list), or **Not yet**.
- **Purchase dates:** every check-off now records when, and where if known.
- The phone's **back** button closes these pages before it leaves the app.
- Older app versions drop these new details when they sync, so update every device.
3. **Online server, sign-in and the assistant connection.** This is the biggest step: Instacart and Walmart become possible through the person's own assistant.
4. **Instacart link**, once the key is approved.
5. **Walmart review screen.**
6. **Price history and comparison** (v0.6).

## Open questions

1. ~~Should **In cart** items stay visible on the list, or fold away?~~ Built as visible and grey; revisit after real use.
2. The list has no quantities yet (DESIGN.md: "x2" in the name). Sending defaults to 1. Is that enough?

---

## Today (personal setup)

Until the above exists, a Claude session on this repo can send the list. Say **"send my Costco list"**; the steps are in [.claude/skills/shop/SKILL.md](.claude/skills/shop/SKILL.md). It's an early version of section 5.

Personal history and usual products live in a private Google Sheet, never in this repo, because the repo is public.
