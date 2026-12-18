# Select

Status: **Reconciled** · Source: Orbit · Figma `136:25737` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A field that opens a list of options so the user can choose one, with optional label and hint. Four sizes and 11 states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Select (`2010:325`) |
| Component set | `Select` (`136:25737`) · 44 variants |
| Expert examples | `2015:5914` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| State | Variant | Enabled · Focus · Active · Error · Success · Incomplete · Complete · Pressed · Read only · Disabled · Loading | Enabled |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |

## Rules

- **Use a Select to choose one option from a list.** The field shows the choice and opens a Menu of options below it. It is not a text input: there is no Active - Typing state and no clear button.
- **The chevron is the only trailing control.** Chevron down sits in the field's trailing artwork slot on every state. Do not put other artwork in that slot.
- **The Menu shows on Active only.** It is hidden on the other ten states. Opening the Select is what moves it to Active.
- **The Menu floats over the hint.** It is an absolute overlay that starts at the field's bottom edge and does not push the hint or the content below it down. Leave room for it: the Active box is 180, 220, 282 or 324 high by size.
- **The Menu is a non-blocking surface.** It sits on `Color/bg/surface/surface` at `Border/border-radius-card` with `Shadow/mid`, the level Orbit gives to menus and dropdowns, and has no scrim.
- **Menu rows match the field.** Each option is as high as the field (28, 36, 48 or 56) and uses the field's value text style, with `Space/400` side padding. Four rows show at once; more options scroll under the scroll bar at the right edge.
- **Pick the size with the form, not per field.** The label, value, hint and row height all step together with Size. `XSmall [Web]` is for web; the Expert app uses Small, Medium or Large.
- **Status is shown twice on Error and Success, once on the rest.** Error and Success change the ring. Success, Complete, Incomplete and Loading add a status icon after the chevron. Do not recolour the value or the label to show status.
- **Label and Hint are optional rows.** Switch them off with the booleans; do not hide them by emptying the text.
- **Edit the shell in Shared parts.** The field is the shared `Input / Field` with its Clear switched off; the label and hint are `Input / Label` and `Input / Hint`.

## States

| State | What changes |
| --- | --- |
| Enabled | Field `Color/bg/fill/fill-secondary`, no ring. Value `Color/text/text-secondary`. Chevron `Color/icon/icon` |
| Focus | Ring `Border/Width/050` in `Color/bg/fill/fill-brand`. Fill stays `fill-secondary` |
| Active | Field `Color/bg/surface/surface`, ring `Border/Width/050` in `Color/border/border-inverse`. The Menu shows |
| Error | Field `Color/bg/surface/surface`, ring in `Color/bg/fill/fill-critical`. Value `Color/text/text` |
| Success | Field `Color/bg/surface/surface`, ring in `Color/bg/fill/fill-success`. Value `Color/text/text`. Simple check in `Color/icon/icon-success` after the chevron |
| Incomplete | Field `fill-secondary`, no ring. Value `Color/text/text`. Warning Triangle in `Color/icon/icon-caution` after the chevron |
| Complete | Field `fill-secondary`, no ring. Value `Color/text/text`. Simple check in `Color/icon/icon-success` after the chevron |
| Pressed | Field `Color/bg/fill/fill-selected` |
| Read only | Field `Color/bg/surface/surface`, ring in `Color/border/border-secondary`. Value `Color/text/text` |
| Disabled | Field `Color/bg/surface/surface-disabled`. Value `Color/text/text-disabled`. The chevron stays `Color/icon/icon` |
| Loading | Field `fill-secondary`. Loader in `Color/icon/icon-secondary` after the chevron |

## Sizes

Boxes include the label and the hint.

| Size | Box | Box when State=Active (menu open) |
| --- | --- | --- |
| XSmall [Web] | 375 × 76 | 375 × 180 |
| Small | 375 × 84 | 375 × 220 |
| Medium | 375 × 98 | 375 × 282 |
| Large | 375 × 108 | 375 × 324 |

## Tokens

| Part | Token |
| --- | --- |
| Layout | `Space/0` · `Space/100` · `Space/200` · `Space/400` |
| Label | `Color/text/text` |
| Label, by size | `Body/body-sm/default` · `Body/body-lg/semibold` · `Body/body-xl/semibold` · `Heading/heading-md` |
| Field · shape | `Border/Radius/200` · `Border/border-radius-card` · `Border/Width/050` |
| Field · fill, Enabled, Focus, Incomplete, Complete, Loading | `Color/bg/fill/fill-secondary` |
| Field · fill, Active, Error, Success, Read only | `Color/bg/surface/surface` |
| Field · fill, Pressed | `Color/bg/fill/fill-selected` |
| Field · fill, Disabled | `Color/bg/surface/surface-disabled` |
| Field · border, Focus | `Color/bg/fill/fill-brand` |
| Field · border, Active | `Color/border/border-inverse` |
| Field · border, Error | `Color/bg/fill/fill-critical` |
| Field · border, Success | `Color/bg/fill/fill-success` |
| Field · border, Read only | `Color/border/border-secondary` |
| Value | `Color/text/text-secondary` · `Color/text/text` · `Color/text/text-disabled` (Disabled) |
| Value, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-xl/medium` |
| Chevron | `Color/icon/icon` |
| Status icon | `Color/icon/icon-success` (Success, Complete) · `Color/icon/icon-caution` (Incomplete) · `Color/icon/icon-secondary` (Loading) |
| Menu | `Color/bg/surface/surface` · `Border/border-radius-card` · `Shadow/mid` |
| Menu option | `Color/text/text` · `Space/400` |
| Menu option, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-xl/medium` |
| Menu scroll bar | `Color/border/border-selected` · `Border/Radius/100` |
| Hint | `Color/text/text-secondary` · `Body/body-sm/default` · `Body/body-lg/default` |

## Notes from Figma

- Size by State, with 11 states. There is no Active - Typing state.
- The field shell holds a Chevron down in its trailing slot.
- The Menu has four options and is hidden on every state but Active.
- On Active the Menu floats over the hint as an absolute overlay. It does not push the hint down.
- The Menu carries a scroll bar at its right edge.
- Menu rows match the field height.
- The set's description says the Menu shadow is the one unbound value because the Foundation has no elevation tokens. The Menu is bound to the `Shadow/mid` effect style.
- The Focus, Error and Success rings are bound to fill tokens (`fill-brand`, `fill-critical`, `fill-success`), not to `Color/border/border-focus`, `Color/border/border-critical-strong` and `Color/border/border-success-strong`, which the Foundation names for focus rings and for invalid and valid inputs.
- The status icon sits after the chevron. In Stepper field it sits before the trailing control.
- The four Menu options all read "Option". No selected, pressed or disabled option is drawn.
- The chevron is 8, 11, 14 or 17 in a 28, 32, 36 or 40 wide slot, by size. The status icon is 20 at Medium.
