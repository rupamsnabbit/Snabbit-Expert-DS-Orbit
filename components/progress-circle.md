# Progress circle

Status: **Reconciled** · Source: Orbit · Figma `214:14660` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A circular ring that shows progress, with an optional label outside. Small, Medium, Large and X large.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Progress circle (`2010:319`) |
| Component set | `Progress circle` (`214:14660`) · 8 variants |
| Expert examples | `2015:3587` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Large · X large · Medium · Small | Large |
| Layout | Variant | Label none · Label outside | Label none |
| Label | Text | any text | Uploading… |

## Rules

- **Use it for progress in a small square space.** The ring is 24 to 64 across, where the progress bars are drawn the full 375 width of a screen.
- **The arc starts at the top and runs clockwise.** The Indicator arc begins at 12 o'clock. Edit its sweep to set progress; do not rotate the ring to start elsewhere.
- **Track is neutral, indicator is brand.** The Track ring is `Color/bg/fill/fill-secondary` and the Indicator arc is `Color/bg/fill/fill-brand`, in every size. Do not recolour it.
- **Pick the ring by size.** Small is 24, Medium is 36, Large is 48 and X large is 64 across. Do not scale a ring to a size in between.
- **Ring thickness is fixed per size.** Small and Medium are 3 thick, Large and X large are 4 thick. The arc ends are flat, not rounded.
- **The label goes outside, under the ring.** `Layout=Label outside` puts one line in `Color/text/text` under the ring at `Space/100`, centred. Nothing is drawn inside the ring.
- **The label follows the size.** Small takes `Body/body-sm/medium`, Medium `Body/body-md/medium`, Large `Body/body-lg/medium` and X large `Body/body-xl/semibold`.

## States

| State | What changes |
| --- | --- |
| Progress | The sweep of the Indicator arc, clockwise from the top. Figma draws a quarter turn. Nothing else changes |
| Layout=Label outside | A Label in `Color/text/text` is added under the ring at `Space/100` |
| Layout=Label none | The ring alone |

## Sizes

| Size | Label none | Label outside | Ring thickness |
| --- | --- | --- | --- |
| Small | 24 × 24 | 66 × 44 | 3 |
| Medium | 36 × 36 | 72 × 56 | 3 |
| Large | 48 × 48 | 77 × 68 | 4 |
| X large | 64 × 64 | 90 × 86 | 4 |

## Tokens

| Part | Token |
| --- | --- |
| Container · gap | `Space/100` |
| Track | `Color/bg/fill/fill-secondary` |
| Indicator | `Color/bg/fill/fill-brand` |
| Label | `Color/text/text` |
| Label, by size | `Body/body-sm/medium` · `Body/body-md/medium` · `Body/body-lg/medium` · `Body/body-xl/semibold` |

## Notes from Figma

- A `fill-secondary` ring carries a `fill-brand` arc.
- Edit the Indicator arc to set progress.
- Ring sizes are Small 24, Medium 36, Large 48 and X large 64.
- Progress is not a property. Every variant draws the Indicator as a quarter turn from the top, with flat ends.
- There is no indeterminate variant of the circle.
- The X large label is `Body/body-xl/semibold`; the other three sizes use a medium weight.
- The `Label outside` box is as wide as its label, so the widths above are for the default text "Uploading…".
