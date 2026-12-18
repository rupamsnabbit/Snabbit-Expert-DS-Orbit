# Country field

Status: **Reconciled** · Source: Orbit · Figma `143:25294` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A phone-number input: a fixed-width dial-code select (+91) beside a number field, with optional label and hint. Four sizes.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Country field (`2010:292`) |
| Component set | `Country field` (`143:25294`) · 4 variants |
| Expert examples | `2014:1411` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |

## Rules

- **Use it for a phone number.** A dial-code select sits beside a number field, under one label and over one hint. Do not build the pair from two separate fields.
- **The dial code has a fixed width and the number fills the rest.** The select is 116, 128, 140 or 148 wide by size; the number field takes the remaining width after a `Space/200` gap.
- **The dial code carries the meaning.** Orbit has no flag set, so the generic Flag icon stands in the leading artwork slot. Swap that artwork per country; never drop the code.
- **Both fields share one size.** The select and the number field are the same `Input / Field` size, so their height, radius and text style always match.
- **One label and one hint for the pair.** The Label and Hint booleans switch the rows off; neither field gets its own.
- **States come from the nested fields.** The set draws Enabled only. Focus, Active, Error, Disabled and the rest are set on the two nested `Input / Field` instances, with the tokens in [Shared parts](shared-parts.md).
- **Use foundation tokens for everything else.** The gutter is `Space/400` and the row gap is `Space/200`, the same as every other form field.

## States

The set has no State property. Each nested `Input / Field` takes the states listed in [Shared parts](shared-parts.md). As drawn:

| State | What is drawn |
| --- | --- |
| Enabled | Both fields `Color/bg/fill/fill-secondary`, no ring. Dial code and number in `Color/text/text-secondary`. Flag and chevron in `Color/icon/icon` |

## Sizes

Drawn with Label and Hint shown.

| Size | Box |
| --- | --- |
| XSmall [Web] | 375 × 76 |
| Small | 375 × 84 |
| Medium | 375 × 98 |
| Large | 375 × 108 |

## Tokens

| Part | Token |
| --- | --- |
| Outer frame | padding `Space/400` · `Space/0` · gap `Space/200` |
| Fields row | gap `Space/200` |
| Country select and number field · fill | `Color/bg/fill/fill-secondary` |
| Country select and number field · shape | XSmall [Web] `Border/Radius/200` · Small, Medium, Large `Border/border-radius-card` |
| Country select and number field · padding | `Space/200` |
| Leading and trailing artwork | `Color/icon/icon` · padding `Space/200` |
| Label · colour | `Color/text/text` |
| Label · style, by size | `Body/body-sm/default` · `Body/body-lg/semibold` · `Body/body-xl/semibold` · `Heading/heading-md` |
| Value · colour | `Color/text/text-secondary` |
| Value · style, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-xl/medium` · `Body/body-xl/medium` |
| Hint · colour | `Color/text/text-secondary` |
| Hint · style, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-lg/default` · `Body/body-lg/default` |
| Hint row | gap `Space/100` |
| Label row | gap `Space/400` |

## Notes from Figma

- One Size axis. A fixed-width dial-code select (Flag icon, +91, chevron) sits beside a number field that fills the rest of the width.
- The foundation has no flag set, so the generic Flag icon stands in and the dial code carries the meaning. Swap the leading artwork per country.
- Only Enabled is drawn. No variant shows the dial-code list open; the set has no Menu layer.
- The dial code "+91" is drawn in `Color/text/text-secondary`, the placeholder colour, although it is a value.
- The select is 116, 128, 140 and 148 wide at XSmall [Web], Small, Medium and Large.
