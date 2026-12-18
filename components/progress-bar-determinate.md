# Progress bar - Determinate

Status: **Reconciled** · Source: Orbit · Figma `214:14551` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A horizontal bar that shows known progress, with an optional label. Small, Medium and Large heights.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Progress bar - Determinate (`2010:316`) |
| Component set | `Progress bar - Determinate` (`214:14551`) · 6 variants |
| Expert examples | `2015:3258` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Small · Medium · Large | Small |
| Layout | Variant | Label · Label none | Label |
| Show Label | Boolean | true · false | true |
| Label | Text | any text | Uploading… |

## Rules

- **Use it when the amount done is known.** The indicator's width is the progress. When the length of the wait is not known, use *Progress bar - Indeterminate*; when the work is a set number of steps, use *Progress bar - Stepped*.
- **The indicator grows from the leading edge.** The Indicator layer sits at the start of the Track and is resized to set progress. It never floats in the middle of the track; a centred segment is the indeterminate bar.
- **Track is neutral, indicator is brand.** The Track is `Color/bg/fill/fill-secondary` and the Indicator is `Color/bg/fill/fill-brand`, in every size. Do not recolour the bar to show success, warning or error.
- **Pick the height by size, not by hand.** Small is 2, Medium is 4 and Large is 8 high. Do not draw a bar of another height.
- **The label follows the size.** Small takes `Body/body-sm/medium` with a `Space/100` gap, Medium `Body/body-md/medium` with `Space/150`, Large `Body/body-lg/medium` with `Space/200`. Do not pair a Large bar with a small label.
- **The label sits under the track, centred.** It is a single line in `Color/text/text`. Use `Layout=Label none` when the screen already says what is loading.
- **Both ends are fully round.** Track and Indicator both take `Border/Radius/full`.
- **The bar fills its container.** It is drawn 375 wide, the width of a screen. Stretch the track with its container and keep the height.

## States

| State | What changes |
| --- | --- |
| Progress | The Indicator's width as a share of the Track. Figma draws it at 250 of 375. Nothing else changes |
| Layout=Label | A Label in `Color/text/text` is added under the Track, at the gap for the size |
| Layout=Label none | The Track alone |
| Show Label=false | On a `Layout=Label` variant, hides the Label and leaves the Track alone |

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

- The track is `fill-secondary` and the indicator is `fill-brand`.
- Resize the Indicator layer to set progress.
- Bar heights are Large 8, Medium 4 and Small 2.
- Progress is not a property. It is set by resizing the Indicator layer, which every variant draws at 250 of 375.
- `Show Label` only acts on the `Layout=Label` variants, where turning it off gives the same picture as `Layout=Label none`. The `Label none` variants have no Label layer.
- The Label is centred under the Track.
