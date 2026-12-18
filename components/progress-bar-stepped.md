# Progress bar - Stepped

Status: **Reconciled** · Source: Orbit · Figma `214:14616` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A segmented bar that shows progress through a set number of steps, with an optional label. Medium and Large.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Progress bar - Stepped (`2010:318`) |
| Component set | `Progress bar - Stepped` (`214:14616`) · 4 variants |
| Expert examples | `2015:3463` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Medium · Large | Medium |
| Layout | Variant | Label none · Label | Label none |
| Label | Text | any text | 20% complete |
| Bar 3 | Boolean | true · false | true |
| Bar 4 | Boolean | true · false | true |
| Bar 5 | Boolean | true · false | true |
| Bar 6 | Boolean | true · false | false |
| Bar 7 | Boolean | true · false | false |
| Bar 8 | Boolean | true · false | false |

## Rules

- **Use it when the work is a set number of steps.** Each bar is one step. For progress that is a continuous amount, use *Progress bar - Determinate*; to name the steps, use *Progress steps*.
- **Two to eight steps.** Bar 1 and Bar 2 are always present, and Bar 3 to Bar 8 are switched on to set the count. Do not draw a ninth bar.
- **Three fills, three meanings.** A completed step is `Color/bg/fill/fill-brand`, the current step is `Color/bg/surface/surface-brand` and an upcoming step is `Color/bg/fill/fill-secondary`. Do not add a fourth colour.
- **Bars share the width equally.** Every bar fills an equal share of the row, with `Space/100` between bars. Do not size one bar wider to show a longer step.
- **Medium and Large only.** Bars are 4 high in Medium and 8 high in Large. There is no Small stepped bar.
- **The label follows the size.** Medium takes `Body/body-md/medium` with a `Space/150` gap and Large takes `Body/body-lg/medium` with `Space/200`.
- **The label sits under the bars, centred.** It is a single line in `Color/text/text`. `Layout=Label none` is the default.
- **Every bar is fully round.** Each bar takes `Border/Radius/full` on its own, so the row reads as separate segments and not as one cut track.

## States

| Step | What changes |
| --- | --- |
| Completed | Bar fill `Color/bg/fill/fill-brand`. Figma draws Bar 1 this way |
| Current | Bar fill `Color/bg/surface/surface-brand`. Figma draws Bar 2 this way |
| Upcoming | Bar fill `Color/bg/fill/fill-secondary`. Figma draws Bar 3 to Bar 8 this way |
| Bar 3 to Bar 8 = false | The bar is removed and the remaining bars widen to fill the row |

## Sizes

| Size | Label none | Label |
| --- | --- | --- |
| Medium | 375 × 4 | 375 × 26 |
| Large | 375 × 8 | 375 × 32 |

## Tokens

| Part | Token |
| --- | --- |
| Container · spacing, by size | `Space/150` · `Space/200` |
| Bars row · gap | `Space/100` |
| Bar · shape | `Border/Radius/full` |
| Bar 1 (completed step) | `Color/bg/fill/fill-brand` |
| Bar 2 (current step) | `Color/bg/surface/surface-brand` |
| Bar 3 to Bar 8 (upcoming steps) | `Color/bg/fill/fill-secondary` |
| Label | `Color/text/text` |
| Label, by size | `Body/body-md/medium` · `Body/body-lg/medium` |

## Notes from Figma

- A completed step is `fill-brand`, the current step is `surface-brand` and upcoming steps are `fill-secondary`.
- Toggle Bar 3 to Bar 8 to set the number of steps.
- Progress is not a property. Bar 1 is always drawn completed and Bar 2 current; to show a later step, the fill of each bar is overridden with the three tokens above.
- The default is five bars with the label "20% complete", one of five steps done.
- Small is not drawn for this component.
