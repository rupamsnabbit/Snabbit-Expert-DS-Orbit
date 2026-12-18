# Border & radius

Borders separate and outline content; radius sets how soft each container feels. Both come from small primitive scales and a handful of semantic tokens for the components that use them most.

---

## Rules

- **Use the semantic radius for the component type.** Card, button, input and popover each have a radius token, so a future change updates every instance.
- **Do not mix radii inside one component.**
- **Do not use `Border/Radius/full` on rectangular containers.**
- **Use 1 px for default strokes and dividers.** Heavier widths are for emphasis.
- **Pair `Color/border/border-focus` with `Border/border-width-focus` for keyboard focus.** The focus ring is 2 px.
- **Do not use the fractional widths for new work without checking.** `Border/Width/030`, `Border/Width/035` and `Border/Width/040` need a check with the design system team first.
- **Take border colour from the colour tokens.** The 16 semantic `Color/border/*` tokens pair with the widths here; they are documented in `foundations/color.md`.

## Choosing a token

### Radius

| Purpose | Token | Points at | Value |
| --- | --- | --- | --- |
| Cards | `Border/border-radius-card` | `Border/Radius/300` | 12 |
| Buttons | `Border/border-radius-button` | `Border/Radius/300` | 12 |
| Pill buttons | `Border/border-radius-button-full` | `Border/Radius/full` | full |
| Text inputs, text areas, dropdowns and pickers | `Border/border-radius-input` | `Border/Radius/300` | 12 |
| Popovers | `Border/border-radius-popover` | `Border/Radius/300` | 12 |

Where no semantic radius fits, bind a `Border/Radius/*` primitive (see `foundations/orbit.md`, Choosing a token).

### Border width

| Purpose | Token | Value |
| --- | --- | --- |
| Divider or default stroke | `Border/Width/025` | 1 |
| Keyboard focus rings and focused input outlines | `Border/border-width-focus` (points at `Border/Width/050`) | 2 |
| Emphasis outline | `Border/Width/100` | 4 |

### Border colour with radius

| State of a selectable tile | Stroke colour | Radius |
| --- | --- | --- |
| Resting | `Color/border/border-secondary` | `Border/border-radius-card` |
| Selected | `Color/border/border-inverse` | `Border/border-radius-card` |
| Disabled | `Color/border/border-secondary` | `Border/border-radius-card` |

The radius scale has 10 steps, from `Border/Radius/0` to `Border/Radius/full`, and the width scale has 6, from `Border/Width/025` to `Border/Width/100`. Both are in `tokens/DESIGN_TOKENS.md`.

## Examples

### Radius in components

Each component applies its own radius. The label under each one is the radius variable it binds today.

| Sample | Component | Binds |
| --- | --- | --- |
| Card | Card (Isolated, Artwork trailing) | `Border/border-radius-card` |
| Popover | Tooltip (Simple) | `Border/Radius/200` |
| Input | Text field (Medium) | `Border/border-radius-card` |
| Button | Button (Rect, Primary, Medium) | `Border/border-radius-button` |
| Button (full) | Button (Pill, Secondary, Medium) | `Border/border-radius-button-full` |

Two of these are marked Review on the page; see Review notes.

### Border widths

Three hand-built samples of the same field ("Flat 402"): a 1 px divider or default stroke on `Border/Width/025`, a 2 px focus ring on `Border/border-width-focus` and a 4 px emphasis outline on `Border/Width/100`.

### Combining border, radius and colour

A Tile in its resting, selected and disabled states. Under each: the stroke colour and radius variables it binds, as in the table above.

Components: Tile (Selection, Trailing Check).

### Do and don't

| | |
| --- | --- |
| Do | Use the semantic radius for the component type (card, button, input, popover) so a future change updates every instance. |
| Do | Pair `Color/border/border-focus` with `Border/border-width-focus` for keyboard focus. |
| Don't | Mix radii inside one component, or use `Border/Radius/full` on rectangular containers. |
| Don't | Use fractional widths (`Border/Width/030`, `Border/Width/035`, `Border/Width/040`) for new work without checking with the design system team. |

## In Figma

| | |
| --- | --- |
| Page | 🔳 Border & radius (`9903:605`) |
| Collections | *Primitive tokens* (`Border/Radius/*`, `Border/Width/*`), *Semantic tokens* (`Border/border-*`) |
| Radius tokens | 10 primitive, 5 semantic |
| Width tokens | 6 primitive, 1 semantic |
| Border colours | 16 semantic, on the Color page |
| Modes | Same values in every mode |
| Last updated, as the page states | 18 Dec 2026 |

## Review notes

- **Text field radius (marked Review on the page).** Text field binds `Border/border-radius-card` instead of `Border/border-radius-input`. Both are 12 today, so it will not follow a change to the input token.
- **Tooltip radius (marked Review on the page).** Tooltip binds the primitive `Border/Radius/200` (8) instead of `Border/border-radius-popover` (12).
- **Short names on the page.** The border widths example labels its samples "Width/025" and "Width/100". These are `Border/Width/025` and `Border/Width/100`, not the `Width/*` sizing tokens.
- **"1 to 4 px".** The page describes the border-width primitives as 1 to 4 px. The scale also holds 1.4 (`Border/Width/035`) and 1.7 (`Border/Width/040`, which the page's table shows aliasing a private value named `size-045`).

The page lists these under "Notes on the current definitions": observed in the file and left unchanged.

- `Border/Width/030` aliases the private 1 px value, the same value as `Border/Width/025`.
- `Border/Width/030`, `Border/Width/035` and `Border/Width/040` reuse the code syntax of `Border/Width/025`.
- `Border/Radius/750` has no code syntax.
- `Border/border-radius-button-full` reuses the code syntax of `Border/border-radius-button`.
- `Border/Radius/full` is a raw value (99999), not an alias.

No disagreement was found between this page's values and `tokens/DESIGN_TOKENS.md`.
