# Segmented slider (Beta)

Status: **Reconciled** · Source: Orbit · Figma `268:1342` · Theme: Snabbit Expert · Orbit status: Beta (17 Dec 2026)

Picks a value on a scale of up to 10 discrete segments by dragging a knob. Hide segments for fewer steps. Enabled and Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Segmented slider - Beta (`2010:324`) |
| Component set | `Segmented slider - Beta` (`268:1342`) · 22 variants |
| Expert examples | `2015:5149` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | 10 segments active · 9 segments active · 8 segments active · 7 segments active · 6 segments active · 5 segments active · 4 segments active · 3 segments active · 2 segments active · 1 segment active · No segment active | 10 segments active |
| State | Variant | Enabled · Disabled | Enabled |
| Knob state | Instance swap | a knob component | `Knob / Enabled` (`267:1640`, on the ❖ Slider - Beta page) |
| Segment 3 | Boolean | true · false | true |
| Segment 4 | Boolean | true · false | true |
| Segment 5 | Boolean | true · false | true |
| Segment 6 | Boolean | true · false | true |
| Segment 7 | Boolean | true · false | true |
| Segment 8 | Boolean | true · false | true |
| Segment 9 | Boolean | true · false | true |
| Segment 10 | Boolean | true · false | true |

## Rules

- **Use it for a short scale of fixed steps.** The track is cut into up to 10 segments and the knob rests only at the end of a segment. For a continuous value or a range, use the Slider.
- **Layout is the value.** `Layout` says how many segments are active, from No segment active to 10 segments active. The knob always sits on the end of the last active segment.
- **Hide segments from the end for fewer steps.** Segment 3 to Segment 10 can be hidden, so the scale has at least two steps. Keep `Layout` within the segments that are shown: the knob is part of its segment, and hiding that segment hides the knob.
- **The end caps follow the value.** The leading cap is active as soon as one segment is active. The trailing cap is active only at 10 segments active.
- **Active is brand, the rest is neutral.** Active segments are `fill-brand` and the others are `fill-secondary`. Do not recolour segments to show success, warning or error.
- **Disabled keeps its value.** A disabled slider still shows how many segments are active, in `fill-brand-disabled`, with `Knob / Disabled`.
- **Reuse the Slider's knobs.** Knob state swaps between the knob components on the Slider page. Do not draw a separate knob for this component.
- **Keep the 48 high box.** Segments are 4 high and the knob is 28, inside a 375 × 48 box with `Space/400` at each side. The box is the touch area.

## States

| State | What changes |
| --- | --- |
| Enabled | Active segments and end caps `Color/bg/fill/fill-brand`, the rest `Color/bg/fill/fill-secondary`. Knob as set by Knob state, `Knob / Enabled` by default: `Color/bg/surface/surface` |
| Disabled | Active segments and end caps `Color/bg/fill/fill-brand-disabled`. Knob is `Knob / Disabled`: `Color/bg/fill/fill-secondary-selected` |
| No segment active | Every segment and both caps `Color/bg/fill/fill-secondary`. The knob sits on the start of the leading cap |
| 1 to 9 segments active | The leading cap and that many segments are active. The knob sits on the end of the last active segment |
| 10 segments active | Every segment and both caps are active. The knob sits on the end of Segment 10 |

## Sizes

| Part | Box |
| --- | --- |
| Segmented slider, every variant | 375 × 48 |
| End cap | 14 × 4 |
| Segment | 4 high, equal widths that fill the space between the caps, `Space/050` apart |
| Knob | 28 × 28 |

## Tokens

| Part | Token |
| --- | --- |
| Container · Slider · spacing | `Space/0` · `Space/400` |
| Core segments · spacing | `Space/0` · `Space/050` |
| Segments and end caps · shape | `Border/Radius/full` |
| Segments and end caps · fill | `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-brand-disabled` · `Color/bg/fill/fill-secondary` |
| Knob · shape | `Border/Radius/full` · `Border/Width/025` |
| Knob · fill | `Color/bg/surface/surface` · `Color/bg/fill/fill-secondary-selected` |
| Knob · stroke | `Color/border/border-secondary` |
| Knob · shadow | `Shadow/lowest` |
| Knob · shadow variables | `Elevation/shadow-lowest/key-color` · `Elevation/shadow-lowest/key-blur` · `Elevation/shadow-lowest/key-y` · `Elevation/shadow-lowest/ambient-color` · `Elevation/shadow-lowest/ambient-blur` · `Elevation/shadow-ambient-y` · `Elevation/shadow-offset-x` · `Elevation/shadow-spread` |

## Notes from Figma

- There are 10 segments. Layout sets how many are active.
- Active segments are `fill-brand`, or `fill-brand-disabled` when disabled. The rest are `fill-secondary`.
- Hide Segment 3 to Segment 10 for fewer steps.
- Knob state swaps the knob.
- Every variant is 375 × 48.
- The page says the knob is set through the Knob state swap and that the knob masters live on the Slider - Beta page.
- The knob is a child of the last active segment, or of the leading end cap when no segment is active. Hiding the segment that holds it hides the knob.
- The trailing end cap stays `fill-secondary` in every layout below 10 segments active, also when trailing segments are hidden.
- The Expert examples show all 11 layouts in Enabled, and 10 segments active in Disabled.
