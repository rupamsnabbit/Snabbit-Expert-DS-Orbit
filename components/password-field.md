# Password field

Status: **Reconciled** · Source: Orbit · Figma `131:25348` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A text field for passwords with a show / hide toggle. Default or Masked behaviour, three sizes and 12 states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Password field (`2010:314`) |
| Component set | `Password field` (`131:25348`) · 72 variants |
| Expert examples | `2015:2194` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Small · Medium · Large | Small |
| Behavior | Variant | Default · Masked | Default |
| State | Variant | Enabled · Focus · Active · Active - Typing · Error · Success · Incomplete · Complete · Pressed · Read only · Disabled · Loading | Enabled |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |

## Rules

- **Use it only for passwords.** It is the Text field shell with the trailing slot switched on for a show / hide eye.
- **Behavior says what is on screen now.** `Behavior=Default` shows the typed text with the Visible off eye, which means hide. `Behavior=Masked` shows dots with the Visible eye, which means show.
- **The eye is always there.** It is drawn in all 12 states, Disabled and Read only included, in `Color/icon/icon`.
- **The eye comes before the state icon.** Clear, status and loader sit after it at the trailing edge. Do not swap the order.
- **Pick the size by the field height.** 36 (Small), 48 (Medium) or 56 (Large). There is no XSmall [Web] size.
- **Show validation with the state.** Error takes a `Color/bg/fill/fill-critical` ring, Success a `Color/bg/fill/fill-success` ring. Put the reason in the hint.
- **Label and Hint are optional rows.** Switch them off with their booleans.
- **Do not rebuild it from parts.** Label, field and hint are the shared Input / Label, Input / Field and Input / Hint.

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

| Behavior | What changes |
| --- | --- |
| Default | The value reads as typed. Trailing artwork is Visible off: the eye in `Color/icon/icon` with a `Border/Width/040` slash and a `Color/bg/surface/surface` gap around the slash |
| Masked | The value is dots. Trailing artwork is Visible, in `Color/icon/icon` |

## Sizes

| Size | Box (label and hint on) | Field height |
| --- | --- | --- |
| Small | 375 × 84 | 36 |
| Medium | 375 × 98 | 48 |
| Large | 375 × 108 | 56 |

## Tokens

| Part | Token |
| --- | --- |
| Container · padding and gap | `Space/400` · `Space/200` |
| Label | `Color/text/text` |
| Label, by size | `Body/body-lg/semibold` (Small) · `Body/body-xl/semibold` (Medium) · `Heading/heading-md` (Large) |
| Field · shape | `Border/border-radius-card` · `Space/200` |
| Field · fill | `Color/bg/fill/fill-secondary` (Enabled, Focus, Incomplete, Complete, Loading) · `Color/bg/surface/surface` (Active, Active - Typing, Error, Success, Read only) · `Color/bg/fill/fill-selected` (Pressed) · `Color/bg/surface/surface-disabled` (Disabled) |
| Field · border width | `Border/Width/050` (Focus, Active, Active - Typing, Error, Success, Read only) |
| Field · border colour | `Color/bg/fill/fill-brand` (Focus) · `Color/border/border-inverse` (Active, Active - Typing) · `Color/bg/fill/fill-critical` (Error) · `Color/bg/fill/fill-success` (Success) · `Color/border/border-secondary` (Read only) |
| Value · colour | `Color/text/text-secondary` (Enabled, Focus, Active, Pressed, Loading) · `Color/text/text` (Active - Typing, Error, Success, Incomplete, Complete, Read only) · `Color/text/text-disabled` (Disabled) |
| Value, by size | `Body/body-lg/default` (Small) · `Body/body-xl/medium` (Medium, Large) |
| Trailing icons | `Color/icon/icon` · `Color/icon/icon-secondary` (Active - Typing, Error, Loading) · `Color/icon/icon-success` (Success, Complete) · `Color/icon/icon-caution` (Incomplete) · `Space/200` |
| Eye slash (Behavior=Default) | `Color/icon/icon` · `Border/Width/040` · `Color/bg/surface/surface` |
| Hint | `Body/body-lg/default` · `Color/text/text-secondary` · `Space/100` |

## Notes from Figma

- The set is Size (Small, Medium, Large) by Behavior (Default, Masked) by State (12).
- It is the same shell as Text field with the trailing slot switched on.
- Default shows the typed text and a Visible off eye, meaning "hide".
- Masked shows dots and a Visible eye, meaning "show".
- There is no XSmall size here, so the set has 72 variants rather than 96.
- The eye stays `Color/icon/icon` in Disabled while the value drops to `Color/text/text-disabled`.
- The slash gap of Visible off is bound to `Color/bg/surface/surface`, so it shows as a light line on the `Color/bg/fill/fill-secondary` rest fill.
- The eye is drawn at the artwork size: 11, 14 or 17 inside a 32, 36 or 40 slot.
- The Focus, Error and Success rings are bound to fill tokens, not to border tokens.
