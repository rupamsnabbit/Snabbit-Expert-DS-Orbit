# Menu

Status: **Reconciled** · Source: Orbit · Figma `261:68428` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A popover list of options shown as a List, Grouped list, Profile list or No results, with an optional search field. Four sizes.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Menu (`2010:304`) |
| Component set | `Menu` (`261:68428`) · 16 variants |
| Expert examples | `2014:4410` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Class | Variant | List · Grouped list · Profile list · No results | List |
| Size | Variant | XSmall · Small · Medium · Large | XSmall |
| Search | Boolean | true · false | false |

## Rules

- **A menu is a non-blocking surface.** It takes `Shadow/mid`, the level Orbit gives to menus, popovers and dropdowns, and has no `Color/bg/overlay` scrim behind it. A choice that must block the screen is a Modal sheet or a Dialog.
- **The container is fixed.** Fill `Color/bg/surface/surface`, radius `Border/border-radius-popover`, no padding and no gap. The rows supply all the spacing.
- **Every row is a Menu item.** Options, headers and the search row are *Menu item* instances. Do not build a menu row from a List item.
- **Pick the class by the content.** List for plain options, Grouped list when options fall under headers, Profile list when each option is a person, No results when a search finds nothing.
- **One size for the whole menu.** Every row in a menu uses the menu's Size. Do not mix sizes in one menu.
- **Search goes first.** `Search=true` shows a Menu item of `Class=Search` as the first row, above the options.
- **No results is the Empty state.** It is the nested Empty state with a headline and a paragraph, 148 high at every size. Do not write a one line message in an option row instead.
- **Profile rows carry an avatar from Small up.** Small, Medium and Large show a 16, 20 or 24 Avatar before the label. XSmall is drawn without one.
- **A longer list scrolls inside the menu.** Figma draws four rows of a List or Profile list and six rows of a Grouped list, with a 4 wide scroll bar in `Color/border/border-selected` inside the trailing edge.

## States

| Class | What it draws |
| --- | --- |
| List | Option rows (`Class=Option`, `Layout=Standard`) in `Color/text/text`, and the scroll bar |
| Grouped list | Header rows in `Color/text/text-secondary` with the medium weight style, each followed by its option rows, and the scroll bar |
| Profile list | Option rows with a leading Avatar (`Color/bg/surface/surface-success`, `Color/icon/icon-success`, `Border/Radius/full`) from Small up, and the scroll bar |
| No results | The Empty state only: headline `Heading/heading-lg` in `Color/text/text`, paragraph `Body/body-xl/default` in `Color/text/text-secondary`, `Space/800` padding. No scroll bar |
| Search on | A `Class=Search` Menu item is added as the first row |

A row's own Hover, Focus, Active and Disabled looks are the Menu item's states.

## Sizes

| Size | List | Grouped list | Profile list | No results |
| --- | --- | --- | --- | --- |
| XSmall | 375 × 96 | 375 × 160 | 375 × 96 | 375 × 148 |
| Small | 375 × 128 | 375 × 196 | 375 × 144 | 375 × 148 |
| Medium | 375 × 168 | 375 × 252 | 375 × 192 | 375 × 148 |
| Large | 375 × 184 | 375 × 276 | 375 × 224 | 375 × 148 |

## Tokens

| Part | Token |
| --- | --- |
| Container · fill | `Color/bg/surface/surface` |
| Container · radius | `Border/border-radius-popover` |
| Container · shadow | `Shadow/mid` |
| Container · padding and gap | `Space/0` |
| Menu item · fill | `Color/bg/surface/surface` |
| Menu item · padding and gap | `Space/400` · `Space/250` |
| Menu item · text vertical padding, by size | `Space/100` · `Space/200` · `Space/300` · `Space/350` |
| Menu item · label colour | `Color/text/text` |
| Menu item · secondary text colour (Grouped list, Profile list) | `Color/text/text-secondary` |
| Menu item · text, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-xl/default` · `Body/body-xl/default` |
| Grouped list · medium-weight text | `Body/body-sm/medium` (XSmall) · `Body/body-xl/medium` (Small to Large) |
| Profile list · leading artwork (Small to Large) | `Color/bg/surface/surface-success` · `Color/icon/icon-success` · `Border/Radius/full` |
| Scroll bar (all classes but No results) | `Color/border/border-selected` · `Border/Radius/full` |
| No results · Empty state padding | `Space/800` |
| No results · headline | `Heading/heading-lg` · `Color/text/text` · `Space/300` |
| No results · paragraph | `Body/body-xl/default` · `Color/text/text-secondary` · `Space/300` |

## Notes from Figma

- The set uses Snabbit tokens and keeps the same variants and properties as its source component.
- No results is drawn with a nested Empty state (`Class=Failure`).
- The search row is a hidden Menu item in every variant. Its Size does not always match the menu: Profile list XSmall and No results XSmall hold the Small search row.
- Option rows inside one menu differ in whether they carry their own `Color/bg/surface/surface` fill. The container has the same fill, so nothing shows.
- The scroll bar is 4 × 32 (4 × 28 in List XSmall), 4 from the trailing edge. These are plain numbers with no token.
- Profile list rows are taller than List rows from Small up (36, 48, 56) because the avatar slot sets the height.
