# Aisle: grocery list design (v0.7)

Working name. A compact, Keep-style list built around three fixes:

1. **Find anything fast**, including items you checked off weeks ago.
2. **Stores are filters, not separate lists.** One master list. Costco, Aldi and Walmart views show what you can buy there.
3. **No settings screens.** Everything is edited in place: tap, hold, drag.

Clickable prototype: `prototype/aisle.html` (published as a private Claude artifact).

## Core ideas

| Thing | What it is |
|---|---|
| **Item** | Free text ("Eggs, 24 pack"). Belongs to one category. Either *on the list* or *checked off*. Never "used up": checked-off items wait in their category until you need them again. |
| **One-off item** | Something you'll buy once ("Birthday candles"). Removed when you check it off (with Undo), so it never clutters your history or search. |
| **Lookout item** | Something you're hunting for and might not find ("Calabrian chili paste"). Lives in a folded **👀 Keep an eye out** section at the bottom, not in the to-buy counts. Its stores mean *maybe at*: a store view only shows lookout items that might be there (or could be anywhere). Optional note ("only if under $8"). Check it off when you find it; inside a store view the app offers to remember that store. |
| **Category** | Your own groups, in your own order. Drag to reorder. Rename by tapping the name. Items added without one wait in **No category** at the top of the list, which only shows while it holds something. |
| **Store** | A tag on an item. No tag = **Anywhere** (bananas). One or more tags = only those stores (paper towels → Costco). |
| **Store view** | Tap a store chip: that store's items **plus** anywhere items. Switch on "Hide items I can buy anywhere" to get a dedicated Costco-only list. |
| **Store aisle order** | Each store can order the categories its own way (Costco: household first, frozen last). Set it by selecting the store and dragging categories. The main list (All) keeps its own order; a store without one follows the main order. |
| **Category tabs** | Always visible under the store chips: **All · Produce · Dairy · … · +**. *All* is the whole list; a category tab shows just that category. Tap or swipe sideways to switch. Inside a store view, only categories with something for that store get a tab. |

## Screen

```
┌──────────────────────────────────────┐
│ [🔍 Add or find an item         ] [⋮]│  find-or-add bar · menu
│ (All 22) (●Costco 15) (●Aldi 15) (+) │  store chips with "to buy" counts
│  ○ Hide items I can buy anywhere  ✎  │  only when a store is selected
│  All  Produce 5  Dairy 3  Meat 2  …  │  category tabs (swipe or tap)
├──────────────────────────────────────┤
│ ⠿ Produce  5                      ⌄ │  handle · name · count · fold
│ ⠿ ☐ Bananas                        ⋮ │  ⋮ = this item's options
│ ⠿ ☐ Avocados        Costco  Aldi   ⋮ │  store tags (blank = anywhere)
│ ⠿ ☐ Hummus               (A)(W)(H) ⋮ │  initials when names don't fit
│   ┆ New item_                        │  writing line: type, Enter, type…
│     ✓ 4 checked off ›                │  tucked away, one tap to open
│ ⠿ Dairy & eggs  3                 ⌄ │
│   …                                  │
│ [ + New category ]                   │
└──────────────────────────────────────┘
```

## Gestures (the whole "settings" surface)

| To do this | Do this |
|---|---|
| Check off / put back | Tap the box |
| Move an item (any category) | Hold the item, or drag its ⠿ handle |
| Move an item to another category | Drag it onto that category's tab (or into the category) |
| Mark where it's bought | Drag it onto a store chip (makes it that store only; Undo available) |
| Un-check by moving | Drag a checked-off item up into the list |
| Add items | Tap **+ Add item** under a category and type. Enter = next line |
| Rename an item | Tap its name and type, like editing a note. Enter = new line below it |
| Erase an item while writing | Clear its text and press Backspace once more (Undo available) |
| Choose stores, make it a one-off or a lookout item, move it, delete | The item's **⋮** button, also on the line you're writing |
| Start or stop keeping an eye out | Drag an item into or out of **👀 Keep an eye out** |
| Reorder categories | Drag a category's ⠿ (everything folds to headers while you drag). On All this sets the main order |
| Set a store's aisle order | Select the store, then drag categories. Undo it from the store's pencil → "Use main order" |
| Rename / delete category | Tap its name |
| Add / rename / delete store | `+ Store` chip; pencil next to the store toggle |
| Undo a delete | "Undo" on the message at the bottom; no confirm dialogs |

## Writing a list

Adding should feel like writing on paper:

- Every category ends with a faint **+ Add item** line. Tap it and type.
- **Enter** saves the line and opens the next one right below it, so the keyboard stays up. **Enter on an empty line** finishes.
- **Backspace on an empty line** jumps back up to the previous item to fix it.
- Writing something you already have shows it right under the line, with the list it's on (see "Already on a list" below). Enter uses that item instead of making a duplicate.
- **Paste a list** (from Keep, a note, a text) and every line becomes an item. Bullets and checkboxes are cleaned up. Ticked lines (☑, [x]) come in as checked off.
- New lines follow the same store rule as everything else: Anywhere on the main list, the store's tag inside a store view.

## The find-or-add bar

One box does both jobs:

- **Empty + tapped:** shows *Recently checked off* as one-tap chips.
- **Typing something new:** the category comes first, then how to add it.
  1. **Category chips**, with the likely one already filled in. The guess comes from the name, never from the last category you used. No guess means nothing is selected: pick one, or skip it.
  2. **Add** (also Enter) and **Add as one-off**, side by side. Both say where the item will go ("to Household").
  3. Below them, quieter: **Might not find it? Keep an eye out**. It uses the same category.
- **Typing something you have:** says so, and on which list. See the next section.
- **Similar items** ("milk" when you have "Oat milk") are listed above the categories with their store. They never change what Add does.
- **What you type stays** until you add it, pick something or clear it. The category chips stand in for the tabs while you type, and switching stores keeps the text.
- **Shortcuts while typing:** `@costco` marks a store, `@anywhere` clears stores, `@once` makes a one-off, `@lookout` keeps an eye out.
- The keyboard stays open, so you can add five things in a row. Pasting a multi-line list here works too; each line gets its own guessed category.

## Already on a list

Checked while you type, across all stores, in the box and in the list. It runs on the phone, without AI.

| You type | It says | You can |
|---|---|---|
| The same item (also a plural, another word order or pack size) | "Already on your **Costco** list" | see the choices below |
| A likely typo | "Did you mean Chicken thighs? On your **Costco** list" | the same, or keep what you typed |
| Something you checked off | "You've bought this before" | Add it back |
| A lookout item | "You're keeping an eye out for this, maybe at **Aldi**" | Put on list (also Enter), or keep looking |

- **On another store's list:** two equal choices. **Put on both** (also Enter) keeps it on Costco and adds Aldi; checking it off once clears both. **Move to Aldi** takes it off Costco. For checked-off items the second one is **Only Aldi**.
- **On the list you're looking at:** Show it.
- Every message afterwards names the list and category, with Undo.
- A typed word that is a real grocery word is never treated as a typo ("beet" and "beef").
- Different names for the same thing (scallions and green onions) are not caught. That would need AI, which is undecided because item names would leave the phone.

## Decisions I made (easy to change)

- **Where new items go:** on the main list (All), new items are **Anywhere**. Inside a store (the Costco chip selected), they're marked **Costco**. The add buttons always show this before you add, and you can change it later from the item's ⋮ menu.
- **Store tags:** every store an item is marked for shows, also the one you're looking at. Names when they fit next to the item; colored initials (same colors as the store chips) when they don't, and always from 3 stores up. Stores that start with the same letter get a second one (Wa, Wh).
- Checked-off items sort most recent first.
- Empty categories are hidden inside store views (less clutter), shown in All.
- In the prototype the bar is at the top so the phone keyboard can't cover it. The Android app can dock it at the bottom for thumbs.

## Not in v1, on purpose

Prices, quantity fields (type "x2" in the name), sharing between people, multiple master lists, auto-sorting into categories, barcode scanning.

## Saving

- **Prototype:** saved in the browser, and privately to your Claude account when opened on claude.ai (follows you between phone and computer). Menu → *Create backup* copies the list as text to paste somewhere safe.
- **Android app:** saved on the phone. Optionally syncs with the home computer (mini PC) over home Wi-Fi: menu → *Sync with home computer*. Works offline at the store and catches up at home; the newest change wins. Keeps *Create backup / Restore* so you can move phones.
- **Home computer:** `web/serve.py` keeps the master copy (plus hourly backups) and serves the list to any browser at home.

## Path to the Android app

1. **Now: nail the UX** with this prototype. Use it for a real shopping trip or two.
2. **Native Android app**: built with Google's standard Android toolkit (Kotlin + Jetpack Compose) and the phone's built-in database. Installed directly from a file (no Play Store). Same screens and gestures, plus haptics and smoother dragging.
3. **Later**: home-screen widget, sharing with a household, whatever the trips teach us.

## Open questions

1. Next step: go straight to the native Android app, or first make this an installable web app on your phone?

Settled: lookout items in a folded section, stores meaning "maybe at" (v0.4); tabs are categories only and always visible, stores stay as chips (v0.4); items added in a store view are marked for that store (v0.2); adding works like writing, and item options live behind ⋮ (v0.3). Other input styles can be trialed later.
