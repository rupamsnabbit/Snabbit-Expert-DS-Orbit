# Spacing

Spacing creates rhythm and groups related content. All padding, gaps and margins come from one scale built on a 4 px base unit.

---

## Rules

- **Bind padding and gap to a `Space` variable.** Do not type numbers; a raw number will not follow the scale.
- **Use the semantic token when one names the pattern.** Card padding, card gap, button group gap and table cell padding each have their own token.
- **Keep spacing on the 4 px grid.** 4, 8, 12, 16, 24, 32 and up.
- **Do not use `Space/250` or `Space/350` for layout spacing.** They exist for fine adjustments; use them only where the component already does.
- **Do not type raw numbers for padding when a token matches.**
- **Larger gaps separate larger units of content.** A title sits closer to its subtitle than a group does to the next group, and a group closer than a section.

## Choosing a token

### Semantic spacing

Purpose-named spacing used by components.

| Purpose | Token | Value |
| --- | --- | --- |
| Padding inside Cards and Message cards | `Space/card-padding` | 16 |
| Gap between cards in a list or grid | `Space/card-gap` | 16 |
| Gap between buttons in a group | `Space/button-group-gap` | 8 |
| Padding inside data table cells | `Space/table-cell-padding` | 6 |

### Vertical rhythm

Where no semantic token names the pattern, bind the primitive.

| Purpose | Token | Value |
| --- | --- | --- |
| Label to value | `Space/050` | 2 |
| Title to subtitle | `Space/100` | 4 |
| Between groups | `Space/400` | 16 |
| Between sections | `Space/600` | 24 |

### Horizontal spacing

| Purpose | Token | Value |
| --- | --- | --- |
| Icon to label | `Space/100` | 4 |
| Chips in a row | `Space/200` | 8 |
| Larger chips in a row | `Space/300` | 12 |

The scale runs from `Space/0` to `Space/3200` (0 to 128) and the base unit is `Space/100` (4). The full scale is in `tokens/DESIGN_TOKENS.md`.

## Examples

### Card padding and card gap

Two stacked cards ("Kitchen cleaning", "Sofa shampoo"). Cards use `Space/card-padding` inside and `Space/card-gap` between them. A pink area inside each card shows the bound padding. Hand-built frames, bound to the tokens.

### Button group gap

Two Button instances (Rect, Medium), "Call expert" and "Track booking", side by side in a frame whose gap is bound to `Space/button-group-gap`.

### Table cell padding

A dense three-column data table (Service, Date, Amount) whose cells are padded with `Space/table-cell-padding`.

### Vertical rhythm

A booking confirmation block. Each gap is bound to a `Space` primitive: `Space/100` from title to subtitle, `Space/400` between groups, `Space/050` from label to value and `Space/600` between sections.

### Horizontal spacing

Inline gaps between icons, labels and chips: `Space/100` from icon to label inside a Tag, `Space/200` between three chips in a row and `Space/300` between two larger chips.

Components: Tag (Selection, Secondary, Gray, Small). The gaps between Tags are bound to `Space` primitives.

### Do and don't

| | |
| --- | --- |
| Do | Bind padding and gap to a `Space` variable. Use the semantic token when one names the pattern. |
| Do | Keep spacing on the 4 px grid: 4, 8, 12, 16, 24, 32 and up. |
| Don't | Use `Space/250` (10) or `Space/350` (14) for layout spacing unless the component already does; they exist for fine adjustments. |
| Don't | Type raw numbers for padding when a token matches. |

## In Figma

| | |
| --- | --- |
| Page | ↔ Spacing (`4841:47`) |
| Collections | *Primitive tokens* (the scale), *Semantic tokens* (the four named spacings) |
| Tokens | 19 primitive, 4 semantic |
| Base unit | 4 px (`Space/100`) |
| Range | 0 to 128 px |
| Modes | Same values in every mode |
| Last updated, as the page states | 18 Dec 2026 |

Each primitive aliases a *Private primitives* `size/*` value. Do not bind to the private values directly.

## Review notes

The page lists these under "Notes on the current definitions": observed in the file and left unchanged. Raise with the design system team if they need fixing.

- **Code syntax spelling.** The primitive code syntax is spelled `var(--p-sapce-*)`, not "space".
- **Reused code syntax.** `Space/250` and `Space/350` reuse the code syntax of `Space/200` and `Space/300`.
- **Malformed code syntax.** The code syntax of `Space/2000` reads "Space/var(--p-sapce-2000)".
- **Steps off the 4 px grid.** The rule says to keep spacing on the 4 px grid, while the scale also holds `Space/025` (1), `Space/050` (2), `Space/150` (6), `Space/250` (10) and `Space/350` (14). The page's own examples use `Space/050` for label to value, and `Space/table-cell-padding` is 6.

No disagreement was found between this page's values and `tokens/DESIGN_TOKENS.md`.
