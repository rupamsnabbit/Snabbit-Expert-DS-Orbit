# Stepper field

Status: **Reconciled** · Source: Orbit · Figma `140:25385` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A numeric input field with up and down stepping controls, with optional label and hint. Four sizes and 12 states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Stepper field (`2010:332`) |
| Component set | `Stepper field` (`140:25385`) · 48 variants |
| Expert examples | `2016:1589` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| State | Variant | Enabled · Focus · Active · Active - Typing · Error · Success · Incomplete · Complete · Pressed · Read only · Disabled · Loading | Enabled |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |

## Rules

- **Use it for a number that is typed or stepped.** The value can be entered directly, and the two chevrons raise or lower it. For a small count changed only by tapping, use Stepper.
- **The chevrons are the trailing control.** Chevron up sits over Chevron down in one slot at the trailing edge. There is no clear button and no other trailing artwork.
- **Status sits before the chevrons.** The check, warning or loader takes its own slot between the value and the chevrons, so the stepping control never moves.
- **It looks like every other field.** Surfaces, rings, radii and type match `Input / Field`. Do not restyle it because its frame is built inline.
- **Disabled greys the chevrons too.** On Disabled the chevrons take `Color/icon/icon-disabled` with the value in `Color/text/text-disabled`. On every other state they stay `Color/icon/icon`.
- **Pick the size with the form.** The chevrons are 12, 16, 20 or 24 by size, stacked in a slot as high as two of them. `XSmall [Web]` is for web.
- **Label and Hint are optional rows.** Switch them off with the booleans.

## States

| State | What changes |
| --- | --- |
| Enabled | Field `Color/bg/fill/fill-secondary`, no ring. Placeholder `Color/text/text-secondary` |
| Focus | Ring `Border/Width/050` in `Color/bg/fill/fill-brand`. Fill stays `fill-secondary` |
| Active | Field `Color/bg/surface/surface`, ring in `Color/border/border-inverse`. Placeholder still shown |
| Active - Typing | As Active, with the value in `Color/text/text` |
| Error | Field `Color/bg/surface/surface`, ring in `Color/bg/fill/fill-critical`. Value `Color/text/text` |
| Success | Field `Color/bg/surface/surface`, ring in `Color/bg/fill/fill-success`. Simple check in `Color/icon/icon-success` before the chevrons |
| Incomplete | Field `fill-secondary`, no ring. Value `Color/text/text`. Warning Triangle in `Color/icon/icon-caution` before the chevrons |
| Complete | Field `fill-secondary`, no ring. Value `Color/text/text`. Simple check in `Color/icon/icon-success` before the chevrons |
| Pressed | Field `Color/bg/fill/fill-selected` |
| Read only | Field `Color/bg/surface/surface`, ring in `Color/border/border-secondary`. Value `Color/text/text` |
| Disabled | Field `Color/bg/surface/surface-disabled`. Placeholder `Color/text/text-disabled`. Chevrons `Color/icon/icon-disabled` |
| Loading | Field `fill-secondary`. Loader in `Color/icon/icon-secondary` before the chevrons |

## Sizes

Boxes include the label and the hint.

| Size | Box |
| --- | --- |
| XSmall [Web] | 375 × 76 |
| Small | 375 × 84 |
| Medium | 375 × 98 |
| Large | 375 × 108 |

## Tokens

| Part | Token |
| --- | --- |
| Layout | `Space/0` · `Space/100` · `Space/200` · `Space/400` |
| Label | `Color/text/text` |
| Label, by size | `Body/body-sm/default` · `Body/body-lg/semibold` · `Body/body-xl/semibold` · `Heading/heading-md` |
| Field · shape | `Border/Radius/200` · `Border/border-radius-card` · `Border/Width/050` |
| Field · fill, Enabled, Focus, Incomplete, Complete, Loading | `Color/bg/fill/fill-secondary` |
| Field · fill, Active, Active - Typing, Error, Success, Read only | `Color/bg/surface/surface` |
| Field · fill, Pressed | `Color/bg/fill/fill-selected` |
| Field · fill, Disabled | `Color/bg/surface/surface-disabled` |
| Field · border, Focus | `Color/bg/fill/fill-brand` |
| Field · border, Active, Active - Typing | `Color/border/border-inverse` |
| Field · border, Error | `Color/bg/fill/fill-critical` |
| Field · border, Success | `Color/bg/fill/fill-success` |
| Field · border, Read only | `Color/border/border-secondary` |
| Value | `Color/text/text-secondary` · `Color/text/text` · `Color/text/text-disabled` (Disabled) |
| Value, by size | `Body/body-sm/default` · `Body/body-lg/default` · `Body/body-xl/medium` |
| Stepper chevrons | `Color/icon/icon` · `Color/icon/icon-disabled` (Disabled) |
| Status icon | `Color/icon/icon-success` (Success, Complete) · `Color/icon/icon-caution` (Incomplete) · `Color/icon/icon-secondary` (Loading) |
| Hint | `Color/text/text-secondary` · `Body/body-sm/default` · `Body/body-lg/default` |

## Notes from Figma

- Size by State, with 12 states.
- The field frame is built inline and does not nest Input / Field, because a stacked up and down control does not fit the single-icon trailing artwork slot.
- Surfaces, rings, radii and type match Input / Field.
- There is no clear button. The chevrons are the trailing control.
- The chevrons are 12, 16, 20 and 24 at XSmall [Web], Small, Medium and Large, in a 28, 32, 36 or 40 wide slot.
- The status slot sits before the chevrons. In Select it sits after the chevron.
- The Focus, Error and Success rings are bound to fill tokens (`fill-brand`, `fill-critical`, `fill-success`), as in `Input / Field`, not to `Color/border/border-focus`, `Color/border/border-critical-strong` and `Color/border/border-success-strong`.
- No pressed or disabled look is drawn for a single chevron; the chevrons change only with the whole field.
