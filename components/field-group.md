# Field group

Status: **Reconciled** · Source: Orbit · Figma `143:25105` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Up to three fields side by side that share one label and hint, for example a select beside a text field. Four sizes.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Field group (`2010:297`) |
| Component set | `Field group` (`143:25105`) · 4 variants |
| Expert examples | `2014:2320` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |
| Field 1 | Boolean | true · false | true |
| Field 2 | Boolean | true · false | true |
| Field 3 | Boolean | true · false | false |

## Rules

- **Use it when fields make one answer.** Up to three fields sit side by side under one label and one hint, for example a select beside a text field.
- **No more than three fields.** Field 1 and Field 2 are on by default and Field 3 is off. Switch fields with their booleans; do not add a fourth.
- **Field 2 is the wide one.** Field 1 and Field 3 are fixed-width selects (88, 96, 104 or 112 wide by size) and Field 2 fills the rest.
- **One label, one hint.** The fields do not carry labels of their own. The shared Input / Label sits above and the shared Input / Hint below, with `Space/200` between.
- **All fields share the size.** The group has one Size axis; do not mix field heights in a row.
- **Keep `Space/200` between fields.** The row uses the same gap as the stack.
- **Set each field's state on the field.** The group has no State property. Every field is an Input / Field instance and takes its own state.
- **Keep the 16 gutter.** The component is 375 wide with `Space/400` on each side.

## States

The group has one look per size. Each field is an Input / Field instance and takes the field states listed in [Shared parts](shared-parts.md).

## Sizes

| Size | Box | Field height | Field 1 and Field 3 width |
| --- | --- | --- | --- |
| XSmall [Web] | 375 × 76 | 28 | 88 |
| Small | 375 × 84 | 36 | 96 |
| Medium | 375 × 98 | 48 | 104 |
| Large | 375 × 108 | 56 | 112 |

## Tokens

| Part | Token |
| --- | --- |
| Container · side padding | `Space/400` |
| Container · gap between label, fields and hint | `Space/200` |
| Fields row · gap | `Space/200` |
| Field · fill | `Color/bg/fill/fill-secondary` |
| Field · radius, XSmall [Web] | `Border/Radius/200` |
| Field · radius, Small to Large | `Border/border-radius-card` |
| Field · padding | `Space/200` |
| Field · value colour | `Color/text/text-secondary` |
| Field · trailing icon | `Color/icon/icon` |
| Label · colour | `Color/text/text` |
| Hint · colour | `Color/text/text-secondary` |
| Hint · gap | `Space/100` |
| Label text, by size | `Body/body-sm/default` · `Body/body-lg/semibold` · `Body/body-xl/semibold` · `Heading/heading-md` |
| Value text, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-xl/medium` · `Body/body-xl/medium` |
| Hint text, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-lg/default` · `Body/body-lg/default` |

## Notes from Figma

- One Size axis. Up to three Input / Field instances sit side by side with a shared label and hint.
- Field 1 and Field 3 are fixed-width selects. Field 2 fills the rest.
- Field 3 is off by default.
- Field 1 and Field 3 are Input / Field with the trailing artwork switched on and swapped to Chevron down in `Color/icon/icon`. They are not Select instances.
- The sample values Mr. and John Doe are drawn in `Color/text/text-secondary`, the placeholder colour, because every field is in State=Enabled.
- Field 1 and Field 3 are 88, 96, 104 and 112 wide at XSmall [Web], Small, Medium and Large.
