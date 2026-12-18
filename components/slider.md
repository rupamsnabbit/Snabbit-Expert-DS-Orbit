# Slider (Beta)

Status: **Reconciled** · Source: Orbit · Figma `269:995` · Theme: Snabbit Expert · Orbit status: Beta (17 Dec 2026)

Selects a single value (Simple) or a range (Range) by dragging knobs along a track, with optional leading and trailing icons. Enabled and Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Slider - Beta (`2010:328`) |
| Component set | `Slider - Beta` (`269:995`) · 4 variants |
| Sub-components | `Knob / Enabled` (`267:1640`) · `Knob / Active` (`267:1641`) · `Knob / Active + value` (`267:1647`) · `Knob / Disabled` (`267:1642`) · `_valueLabel` (`267:1643`) |
| Expert examples | `2016:360` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Simple · Range | Simple |
| State | Variant | Enabled · Disabled | Enabled |
| Enhancers | Boolean | true · false | false |
| Icon leading | Instance swap | any Orbit icon | `41:4837` |
| Icon trailing | Instance swap | any Orbit icon | `41:4837` |
| Knob state | Instance swap | Knob / Enabled · Knob / Active · Knob / Active + value · Knob / Disabled | Knob / Enabled |
| Knob 2 state | Instance swap | Knob / Enabled · Knob / Active · Knob / Active + value · Knob / Disabled | Knob / Enabled |

### _valueLabel

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Label | Text | any text | Label |

## Rules

- **Simple picks one value, Range picks two.** `Layout=Simple` has one knob and the active bar runs from the start of the track to it. `Layout=Range` has two knobs and the active bar runs between them.
- **The knob shows what it is doing.** `Knob / Enabled` at rest, `Knob / Active` while it is dragged, `Knob / Active + value` when the value should be read while dragging, `Knob / Disabled` when the slider is off. In Range, set each knob on its own with Knob state and Knob 2 state.
- **The value pin belongs to an active knob.** `_valueLabel` is nested only in `Knob / Active + value` and sits above the knob. Do not place a pin over a resting or disabled knob.
- **Keep the 48 high box.** The track is 4 high and the knob is 28, inside a 375 × 48 box with `Space/400` at each side. The box is the touch area, so do not crop it to the track.
- **Active is brand, the rest is neutral.** The track is `fill-secondary` and the active bar is `fill-brand`. Do not recolour the bar to show success, warning or error.
- **Disabled keeps its value.** A disabled slider still shows where the knobs are. The active bar turns to `fill-brand-disabled` and every knob is `Knob / Disabled`.
- **The knob is the only raised part.** It carries `Shadow/lowest`, the local shadow Orbit asks to be used sparingly, with a `Border/Width/025` outline in `border-secondary`.
- **Enhancers come as a pair.** The Enhancers property shows a 24 icon at each end of the track, `Space/400` away from it. Swap them with Icon leading and Icon trailing.
- **For a few fixed steps, use the Segmented slider.** This slider is a continuous track with no marks. The Segmented slider shows up to 10 discrete steps.

## States

| State | What changes |
| --- | --- |
| Enabled | Track `Color/bg/fill/fill-secondary`, active bar `Color/bg/fill/fill-brand`, knobs as set by Knob state and Knob 2 state |
| Disabled | Active bar `Color/bg/fill/fill-brand-disabled`. Every knob is `Knob / Disabled` |
| `Knob / Enabled` | Fill `Color/bg/surface/surface` |
| `Knob / Active` | Fill `Color/bg/fill/fill-brand` |
| `Knob / Active + value` | `Knob / Active` with the `_valueLabel` pin above it: head and needle `Color/bg/fill/fill-inverse`, label `Color/text/text-inverse` in `Body/body-md/semibold` |
| `Knob / Disabled` | Fill `Color/bg/fill/fill-secondary-selected` |

Every knob keeps the `Border/Width/025` outline in `Color/border/border-secondary` and `Shadow/lowest`.

## Sizes

| Part | Box |
| --- | --- |
| Slider, every variant | 375 × 48 |
| Track and active bar | 4 high |
| Knob, every state | 28 × 28 |
| `_valueLabel` | 66 × 60: a 40 high head and a 2 × 20 needle |
| Enhancer icon | 24 × 24 |

The knob is centred on the end of the active bar, so at either end of the track half of it overhangs. The pin's needle ends at the knob's centre.

## Tokens

| Part | Token |
| --- | --- |
| Layout | `Space/0` · `Space/400` |
| Track | `Color/bg/fill/fill-secondary` · `Border/Radius/full` |
| Active range | `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-brand-disabled` (Disabled) · `Border/Radius/full` |
| Knob · shape | `Border/Radius/full` · `Border/Width/025` · `Color/border/border-secondary` · `Shadow/lowest` |
| Knob / Enabled · fill | `Color/bg/surface/surface` |
| Knob / Active · fill | `Color/bg/fill/fill-brand` |
| Knob / Disabled · fill | `Color/bg/fill/fill-secondary-selected` |
| Value pin · head and needle | `Color/bg/fill/fill-inverse` · `Border/Radius/full` · `Space/300` · `Space/400` |
| Value pin · label | `Color/text/text-inverse` · `Body/body-md/semibold` |
| Enhancer icons | `Border/Width/040` |

## Notes from Figma

- Layout is Simple or Range.
- The track is fill-secondary. The active range is fill-brand, and fill-brand-disabled when disabled.
- In Enabled variants, Knob state and Knob 2 state swap the knob between Knob / Enabled, Active, Active + value and Disabled.
- Disabled variants always use Knob / Disabled.
- Enhancers shows the leading and trailing icons. Swap them with Icon leading and Icon trailing.
- In Figma, drag the Active bar width to set the value.
- Knob / Active + value is the active knob with the value pin above it. Edit the pin Label from the nested instance.
- The description of `Knob / Enabled` names its shadow Elevations/01dp. The effect style applied to every knob is `Shadow/lowest`.
- The default enhancer icon is Lightbulb (Outline). The Expert examples show Simple, Range and Simple Disabled, all with Enhancers off and `Knob / Enabled`.
- The page header counts 9 variants: the 4 of the set and the 5 supporting components.
