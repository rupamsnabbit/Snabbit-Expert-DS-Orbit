# Progress pill - Determinate

Status: **Reconciled** · Source: Orbit · Figma `271:64427` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A compact pill-shaped progress indicator, in three configurations (Property 1: Default, Variant2, Variant3).

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Progress pill - Determinate (`2010:320`) |
| Component set | `Progress pill - Determinate` (`271:64427`) · 3 variants |
| Expert examples | `2015:3689` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Property 1 | Variant | Default · Variant2 · Variant3 | Default |

## Rules

- **Use it for a compact progress value with its number.** The pill outline fills as progress grows and the percentage is written inside it.
- **The outline is the bar.** Progress is drawn along the pill's outline, starting at the top centre and running clockwise. The inside of the pill stays empty apart from the value.
- **The value text and the outline must agree.** Both are set by hand, so change them together. An outline at half way reads "50%".
- **Base is neutral, progress is brand.** The Base outline is `Color/icon/icon-inverse-secondary` and the Progress outline is `Color/icon/icon-brand`. Do not recolour it.
- **Three fixed sizes.** `Default` is 95 × 48 with an 8 thick outline, `Variant2` is 78 × 36 with a 4 thick outline and `Variant3` is 64 × 26 with a 2 thick outline. Do not scale a pill to a size in between.
- **The value follows the size.** `Default` takes `Body/body-xl/medium`, `Variant2` `Body/body-lg/medium` and `Variant3` `Body/body-sm/medium`, all in `Color/text/text`, centred.

## States

| State | What changes |
| --- | --- |
| Progress | The length of the Progress outline over the Base outline, clockwise from the top centre, and the value text. Nothing else changes |

## Sizes

| Property 1 | Box | Outline thickness |
| --- | --- | --- |
| Default | 95 × 48 | 8 |
| Variant2 | 78 × 36 | 4 |
| Variant3 | 64 × 26 | 2 |

## Tokens

| Part | Token |
| --- | --- |
| Base · stroke | `Color/icon/icon-inverse-secondary` |
| Progress · stroke | `Color/icon/icon-brand` |
| Value text | `Color/text/text` |
| Value text, by variant | `Body/body-sm/medium` · `Body/body-lg/medium` · `Body/body-xl/medium` |

## Notes from Figma

- The set has no description, and its one property is still named `Property 1` with the values `Default`, `Variant2` and `Variant3`. They are a large, a medium and a small pill.
- There is no text or number property. The value is the text layer "100%" and progress is the Progress vector, both edited by hand.
- Every variant reads "100%" while its Progress outline covers about three fifths of the pill.
- Base and Progress are strokes bound to icon colour tokens, `Color/icon/icon-inverse-secondary` and `Color/icon/icon-brand`.
- The Expert examples sit on a `Color/bg/fill/fill-secondary` panel, where the Base outline cannot be seen.
