# Text field

Status: **Reconciled** · Source: Orbit · Figma `121:22359` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A single-line text input with optional label and hint. Four sizes and 12 states, from Enabled and Focus to Error, Success, Read only, Disabled and Loading.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Text field (`2010:338`) |
| Component set | `Text field` (`121:22359`) · 48 variants |
| Nested parts (on the Shared parts page, `2010:343`) | `Input / Label` (`119:21507`) · `Input / Field` (`120:22452`) · `Input / Hint` (`119:21524`) |
| Expert examples | `2016:3427` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| State | Variant | Enabled · Focus · Active · Active - Typing · Error · Success · Incomplete · Complete · Pressed · Read only · Disabled · Loading | Enabled |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |

The label text, value, hint, artwork swaps and slot toggles belong to the nested `Input / Label`, `Input / Field` and `Input / Hint` parts. See [Shared parts](shared-parts.md).

## Rules

- **Use it for one line of typed text.** More than one line is a Text area; a password is a Password field; finding content is a Search field.
- **Do not rebuild it from parts.** The component is Input / Label, Input / Field and Input / Hint stacked with `Space/200` between. Change the label, value, hint, artwork and slot toggles on the instance.
- **Pick the size by the field height.** 28 (XSmall [Web]), 36 (Small), 48 (Medium) or 56 (Large). XSmall [Web] is for web only.
- **Keep the 16 gutter.** The component is 375 wide with `Space/400` on each side, and the height hugs.
- **Label and Hint are optional rows.** Switch them off with their booleans; do not hide them by emptying the text.
- **Show validation with the state.** Error takes a `Color/bg/fill/fill-critical` ring, Success a `Color/bg/fill/fill-success` ring. Do not recolour the label or the hint.
- **Incomplete and Complete are quiet.** They keep the rest fill and show only a status icon, in `Color/icon/icon-caution` or `Color/icon/icon-success`.
- **Clear comes with the state.** The cross shows on Active - Typing and Error only. Do not add a clear button to other states.
- **Read only is not Disabled.** Read only keeps the value in `Color/text/text` inside a `Color/border/border-secondary` ring. Disabled drops to `Color/bg/surface/surface-disabled` and `Color/text/text-disabled`.

## States

| State | What changes |
| --- | --- |
| Enabled | Fill `Color/bg/fill/fill-secondary`, no ring. Placeholder in `Color/text/text-secondary` |
| Focus | Fill stays `Color/bg/fill/fill-secondary`; a `Border/Width/050` inside ring in `Color/bg/fill/fill-brand`. Placeholder unchanged |
| Active | Fill `Color/bg/surface/surface`; `Border/Width/050` ring in `Color/border/border-inverse`. Still the placeholder |
| Active - Typing | As Active, with the value in `Color/text/text` and the Clear cross in `Color/icon/icon-secondary` |
| Error | Fill `Color/bg/surface/surface`; ring `Color/bg/fill/fill-critical`. Value in `Color/text/text`; the Clear cross stays |
| Success | Fill `Color/bg/surface/surface`; ring `Color/bg/fill/fill-success`. Simple check in `Color/icon/icon-success` |
| Incomplete | Fill `Color/bg/fill/fill-secondary`, no ring. Value in `Color/text/text`; Warning Triangle in `Color/icon/icon-caution` |
| Complete | Fill `Color/bg/fill/fill-secondary`, no ring. Value in `Color/text/text`; Simple check in `Color/icon/icon-success` |
| Pressed | Fill `Color/bg/fill/fill-selected`, no ring. Placeholder unchanged |
| Read only | Fill `Color/bg/surface/surface`; ring `Color/border/border-secondary`. Value in `Color/text/text`; no trailing icon |
| Disabled | Fill `Color/bg/surface/surface-disabled`, no ring. Placeholder in `Color/text/text-disabled` |
| Loading | Fill `Color/bg/fill/fill-secondary`, no ring. Placeholder in `Color/text/text-secondary`; Loader in `Color/icon/icon-secondary` |

The label and hint do not change with the state.

## Sizes

| Size | Component (label and hint on) | Field height |
| --- | --- | --- |
| XSmall [Web] | 375 × 76 | 28 |
| Small | 375 × 84 | 36 |
| Medium | 375 × 98 | 48 |
| Large | 375 × 108 | 56 |

## Tokens

| Part | Token |
| --- | --- |
| Component · spacing | `Space/400` · `Space/200` · `Space/100` · `Space/0` |
| Label | `Color/text/text` |
| Label · text style by size | XSmall [Web] `Body/body-sm/default` · Small `Body/body-lg/semibold` · Medium `Body/body-xl/semibold` · Large `Heading/heading-md` |
| Field · radius | `Border/border-radius-card` · XSmall [Web] `Border/Radius/200` |
| Field · Enabled, Incomplete, Complete, Loading | `Color/bg/fill/fill-secondary` |
| Field · Focus | `Color/bg/fill/fill-secondary` · ring `Color/bg/fill/fill-brand` · `Border/Width/050` |
| Field · Active, Active - Typing | `Color/bg/surface/surface` · ring `Color/border/border-inverse` · `Border/Width/050` |
| Field · Error | `Color/bg/surface/surface` · ring `Color/bg/fill/fill-critical` · `Border/Width/050` |
| Field · Success | `Color/bg/surface/surface` · ring `Color/bg/fill/fill-success` · `Border/Width/050` |
| Field · Pressed | `Color/bg/fill/fill-selected` |
| Field · Read only | `Color/bg/surface/surface` · ring `Color/border/border-secondary` · `Border/Width/050` |
| Field · Disabled | `Color/bg/surface/surface-disabled` |
| Value · placeholder | `Color/text/text-secondary` |
| Value · entered text | `Color/text/text` |
| Value · Disabled | `Color/text/text-disabled` |
| Value · text style by size | XSmall [Web] `Body/body-sm/default` · Small `Body/body-lg/default` · Medium and Large `Body/body-xl/medium` |
| Clear icon · Active - Typing, Error | `Color/icon/icon-secondary` |
| Status icon · Success, Complete | `Color/icon/icon-success` |
| Status icon · Incomplete | `Color/icon/icon-caution` |
| Loader · Loading | `Color/icon/icon-secondary` |
| Hint | `Color/text/text-secondary` · `Body/body-lg/default` · XSmall [Web] `Body/body-sm/default` |

## Notes from Figma

- The variants are Size (4) by State (12).
- The component is a vertical stack of three nested components: Input / Label, Input / Field and Input / Hint.
- Each nested part is exposed, so the label text, value, hint, artwork swaps and the four slot toggles are reachable from an instance.
- The Label and Hint booleans switch the top and bottom rows off.
- It is 375 wide with a 16 gutter, and the height hugs.
- All colour, radius, spacing, stroke weight and type are bound to Snabbit Foundation.
- No state shows a typed value at rest without an icon. After typing, the drawn choices are Active - Typing, Complete, Incomplete, Error, Success or Read only.
- The Focus, Error and Success rings are bound to fill tokens (`Color/bg/fill/fill-brand`, `Color/bg/fill/fill-critical`, `Color/bg/fill/fill-success`), not to border tokens.
- The label stays `Color/text/text` and the hint stays `Color/text/text-secondary` in Disabled.
