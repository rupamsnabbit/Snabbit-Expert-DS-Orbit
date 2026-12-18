# Search field

Status: **Reconciled** · Source: Orbit · Figma `126:23243` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A text field with a leading search icon for finding content, with optional label and hint. Four sizes and 8 states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Search field (`2010:323`) |
| Component set | `Search field` (`126:23243`) · 32 variants |
| Expert examples | `2015:4689` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| State | Variant | Enabled · Focus · Active · Active - Typing · Pressed · Disabled · Loading · Complete | Enabled |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |

## Rules

- **Use it to find content.** It is the Text field shell with the leading slot switched on and swapped to the Search icon.
- **The search icon leads and stays.** It is in every state in `Color/icon/icon`. Do not move it to the trailing edge or swap it.
- **It has eight states and no validation.** There is no Error, Success, Incomplete or Read only. A search does not fail validation; show an empty result in the content below.
- **Loading and Complete report the search.** Loading shows the loader, Complete shows the check in `Color/icon/icon-success`. Both keep the rest fill with no ring.
- **Clear comes with typing.** The cross shows on Active - Typing only.
- **Switch Label and Hint off for a bare search bar.** Both are on by default to match the rest of the family.
- **Pick the size by the field height.** 28 (XSmall [Web]), 36 (Small), 48 (Medium) or 56 (Large). XSmall [Web] is for web only.
- **Do not rebuild it from parts.** Label, field and hint are the shared Input / Label, Input / Field and Input / Hint.

## States

| State | What changes |
| --- | --- |
| Enabled | Fill `Color/bg/fill/fill-secondary`, no ring. The word Search in `Color/text/text-secondary` |
| Focus | Fill stays `Color/bg/fill/fill-secondary`; a `Border/Width/050` inside ring in `Color/bg/fill/fill-brand`. Placeholder unchanged |
| Active | Fill `Color/bg/surface/surface`; `Border/Width/050` ring in `Color/border/border-inverse`. Still the placeholder |
| Active - Typing | As Active, with the value in `Color/text/text` and the Clear cross in `Color/icon/icon-secondary` |
| Pressed | Fill `Color/bg/fill/fill-selected`, no ring. Placeholder unchanged |
| Disabled | Fill `Color/bg/surface/surface-disabled`, no ring. Placeholder in `Color/text/text-disabled` |
| Loading | Fill `Color/bg/fill/fill-secondary`, no ring. Placeholder in `Color/text/text-secondary`; Loader in `Color/icon/icon-secondary` |
| Complete | Fill `Color/bg/fill/fill-secondary`, no ring. Value in `Color/text/text`; Simple check in `Color/icon/icon-success` |

The search icon is `Color/icon/icon` in every state.

## Sizes

Boxes are drawn with Label and Hint on.

| Size | Box |
| --- | --- |
| XSmall [Web] | 375 × 76 |
| Small | 375 × 84 |
| Medium | 375 × 98 |
| Large | 375 × 108 |

## Tokens

| Part | Token |
| --- | --- |
| Container · spacing | `Space/200` · `Space/400` |
| Label | `Color/text/text` · `Space/400` |
| Label, by size | `Body/body-sm/default` · `Body/body-lg/semibold` · `Body/body-xl/semibold` · `Heading/heading-md` |
| Field · shape | `Border/Radius/200` · `Border/border-radius-card` · `Border/Width/050` · `Space/0` · `Space/200` |
| Field · fill, by state | `Color/bg/surface/surface` · `Color/bg/surface/surface-disabled` · `Color/bg/fill/fill-secondary` · `Color/bg/fill/fill-selected` |
| Field · stroke, by state | `Color/border/border-inverse` · `Color/bg/fill/fill-brand` |
| Leading artwork · Clear · Loader · Status · spacing | `Space/0` · `Space/200` |
| Icons | `Color/icon/icon` · `Color/icon/icon-secondary` · `Color/icon/icon-success` |
| Value | `Color/text/text` · `Color/text/text-secondary` · `Color/text/text-disabled` · `Space/0` · `Space/200` |
| Value, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-xl/medium` |
| Hint | `Color/text/text-secondary` · `Space/100` |
| Hint, by size | `Body/body-sm/default` · `Body/body-lg/default` |

## Notes from Figma

- The set is Size (4) × State (8).
- It is the same shell as Text field with the leading slot switched on and swapped to the Search icon. The value reads "Search" rather than "Placeholder".
- Label and Hint default on, matching the rest of the family. Switch them off for a bare search bar.
- There is no Error, Success, Incomplete or Read only state.
- The search icon stays `Color/icon/icon` in Disabled while the value drops to `Color/text/text-disabled`.
- The search icon is drawn at the artwork size: 8, 11, 14 or 17 inside a 28, 32, 36 or 40 slot.
- The Focus ring is bound to `Color/bg/fill/fill-brand`, a fill token, not to a border token.
