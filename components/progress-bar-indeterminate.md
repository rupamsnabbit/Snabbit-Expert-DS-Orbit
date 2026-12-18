# Progress bar - Indeterminate

Status: **Reconciled** · Source: Orbit · Figma `214:14573` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A horizontal bar for progress of unknown length, with an optional label. Small, Medium and Large heights.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Progress bar - Indeterminate (`2010:317`) |
| Component set | `Progress bar - Indeterminate` (`214:14573`) · 6 variants |
| Expert examples | `2015:3353` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Large · Medium · Small | Large |
| Layout | Variant | Label none · Label | Label none |
| Label | Text | any text | Uploading… |

## Rules

- **Use it when the length of the wait is not known.** The bar shows that work is going on, not how much is done. When the amount done is known, use *Progress bar - Determinate*.
- **The indicator is a short segment that moves.** Figma draws a 120 wide segment centred on the 375 wide track as a still frame. In prototype and in code the segment is animated along the track.
- **Do not size the segment to mean a percentage.** The segment stays the same length. A bar whose fill grows is the determinate bar.
- **Track is neutral, indicator is brand.** The Track is `Color/bg/fill/fill-secondary` and the Indicator is `Color/bg/fill/fill-brand`, in every size. Do not recolour it.
- **Pick the height by size.** Small is 2, Medium is 4 and Large is 8 high, the same three heights as the determinate bar.
- **The label follows the size.** Small takes `Body/body-sm/medium` with a `Space/100` gap, Medium `Body/body-md/medium` with `Space/150`, Large `Body/body-lg/medium` with `Space/200`.
- **The label sits under the track, centred.** It is a single line in `Color/text/text`. `Layout=Label none` is the default.
- **Both ends are fully round.** Track and Indicator both take `Border/Radius/full`.

## States

| State | What changes |
| --- | --- |
| Running | The Indicator travels along the Track. Figma holds one frame of it, the segment centred at 127 from the leading edge |
| Layout=Label | A Label in `Color/text/text` is added under the Track, at the gap for the size |
| Layout=Label none | The Track alone |

## Sizes

| Size | Label none | Label |
| --- | --- | --- |
| Small | 375 × 2 | 375 × 22 |
| Medium | 375 × 4 | 375 × 26 |
| Large | 375 × 8 | 375 × 32 |

## Tokens

| Part | Token |
| --- | --- |
| Container · spacing, by size | `Space/100` · `Space/150` · `Space/200` |
| Track | `Color/bg/fill/fill-secondary` · `Border/Radius/full` |
| Indicator | `Color/bg/fill/fill-brand` · `Border/Radius/full` |
| Label | `Color/text/text` |
| Label, by size | `Body/body-sm/medium` · `Body/body-md/medium` · `Body/body-lg/medium` |

## Notes from Figma

- A centred `fill-brand` segment sits on a `fill-secondary` track.
- Animate the Indicator in prototype or code.
- The Indicator is 120 wide in every size and sits 127 from the leading edge of the 375 wide Track.
- Unlike the determinate bar, this set has no `Show Label` property. The label is set by `Layout` alone.
