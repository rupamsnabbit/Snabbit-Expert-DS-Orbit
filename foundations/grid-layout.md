# Grid & layout

Layout grids align content across mobile, tablet and desktop. Column grids set columns, gutters and margins per breakpoint; 4 px and 8 px base grids keep components on the spacing scale.

---

## Rules

- **Apply the grid style that matches the frame width before placing content.** Grid styles are the tool designers apply to frames.
- **Span whole columns.** Let gutters and margins come from the grid.
- **Do not detach a grid style or type column values by hand.** Each column grid binds its count, gutter and margin to layout primitives, so grids and spacing share one source of values.
- **Use the base grids to check dimensions.** `Grid 8px` and `Grid 4px` check that component dimensions and spacing land on the scale.
- **Do not bind the layout primitives directly.** The `Layout/*` variables are hidden from publishing and exist to feed the grid styles.

## Choosing a grid

The Expert app is drawn on the mobile grid. The wider grids are Orbit's and are listed for completeness.

| Frame width | Grid style | Columns | Gutter | Margin |
| --- | --- | --- | --- | --- |
| Below 599 | `Mobile (Below 599px)` | 4 | 12 | 16 |
| 375 design frames | `↔ 375 grid (Pixel perfect)` | 4 | 13 | 16 |
| 600 to 899 | `Tablet (↔ from 600px to 899px)` | 8 | 16 | 24 |
| 900 to 1199 | `Small desktop (↔ from 900px to 1199px)` | 8 | 16 | 40 |
| 1200 to 1799 | `Medium desktop (↔ from 1200px to 1799px)` | 12 | 24 | 80 |
| 1440 design frames | `↔ 1400 grid (Pixel perfect)` | 12 | 24 | 78 |
| 1800 and above | `Large desktop (↔ above 1800px)` | 12 | 32 | 160 |

| Purpose | Grid style | Cell | Bound to |
| --- | --- | --- | --- |
| Check dimensions and spacing against the 8 px scale | `Grid 8px` | 8 | `Layout/grid/8px/size` |
| Check dimensions and spacing against the 4 px scale | `Grid 4px` | 4 | `Layout/grid/4px/size` |

On the mobile grid a full-width card spans 4 columns and a half-width tile spans 2.

## Examples

### Mobile layout grid

A 375 wide screen with the `Mobile (Below 599px)` grid style: 4 columns, 12 gutter, 16 margin. Content spans whole columns: one full-width card across 4 columns, two half-width tiles across 2 columns each, two more full-width rows and a full-width button. The blocks are hand-built. Layout grids do not show in exports; press Ctrl+G (⌘G on Mac) on the canvas to see them.

### Tablet layout grid

A 600 wide frame with the `Tablet (↔ from 600px to 899px)` grid style: 8 columns, 16 gutter, 24 margin.

### Base grids

A list item ("Painting", "Starts at ₹2,999") placed on `Grid 8px`. Its height of 72 lands on the grid.

Components: List item: core (Standard, Icon large, Chevron).

### Desktop breakpoints

Desktop grids are too wide to show at full size on the page, so the example is a table of frame widths and the grid style to apply at each. It is folded into the table under Choosing a grid.

### Do and don't

| | |
| --- | --- |
| Do | Apply the grid style that matches the frame width before placing content. |
| Do | Span whole columns; let gutters and margins come from the grid. |
| Don't | Detach a grid style or type column values by hand. |

## In Figma

| | |
| --- | --- |
| Page | 🍫 Grid & layout (`91991:1053`) |
| Grid styles | 9: 7 column, 2 base |
| Tokens | 23 layout primitives (`Layout/*`) in *Primitive tokens*, hidden from publishing |
| Breakpoints | Mobile, Tablet, Small desktop, Medium desktop, Large desktop |
| Modes | Same values in every mode |
| Last updated, as the page states | 18 Dec 2026 |

Each column grid has three variables, `count`, `margin` and `gutter`, under `Layout/<grid name>/`. Each base grid has one, `size`. They alias the *Private primitives* `value/*`.

## Review notes

The page lists the first two under "Notes on the current definitions": observed in the file and left unchanged.

- **1400 or 1440.** The grid style is named `↔ 1400 grid (Pixel perfect)` and is bound to the variable group "↔ 1440 grid (Pixel perfect)" (margin 78, 12 columns, gutter 24). The page's breakpoint table applies it to 1440 design frames. `tokens/DESIGN_TOKENS.md` lists this grid as "↔ 1440 grid (Pixel perfect)", which is the variable group's name, not the style's.
- **13 or 12.** `↔ 375 grid (Pixel perfect)` uses a gutter of 13 where `Mobile (Below 599px)` uses 12.
- **Capital letter.** The grid style is named `Mobile (Below 599px)` and its variable group "Mobile (below 599px)". `tokens/DESIGN_TOKENS.md` lists the grid with the lower-case spelling.
- **Breakpoint edges.** The style names leave 599 itself between Mobile ("below 599") and Tablet ("from 600"), and 1800 itself between Medium desktop ("to 1799") and Large desktop ("above 1800"). The page's breakpoint table reads the last one as "1800 px and above".

No disagreement was found between this page's column, gutter and margin values and `tokens/DESIGN_TOKENS.md`.
