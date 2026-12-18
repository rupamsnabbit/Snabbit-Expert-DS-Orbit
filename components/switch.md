# Switch

Status: **Reconciled** · Source: Orbit · Figma `197:6731` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Turns a setting on or off immediately. iOS and Android + web styles, On or Off, Enabled or Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Switch (`2010:333`) |
| Component set | `Switch` (`197:6731`) · 8 variants |
| Expert examples | `2016:1934` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Platform | Variant | iOS · Android + web | iOS |
| Selected | Variant | On · Off | On |
| State | Variant | Enabled · Disabled | Enabled |

## Rules

- **A switch acts at once.** It turns a setting on or off the moment it is pressed. A choice that waits for a confirm button is a Check, not a Switch.
- **Pick the platform, not a look.** `Platform=iOS` on iOS, `Platform=Android + web` everywhere else. Do not mix the two on one screen.
- **The whole 48 high box is the control.** Both platforms keep a 48 high box around a smaller track, so the touch area stays 48 when the track is 32 or 14 high. Do not crop the box to the track.
- **On is brand, Off is neutral.** On takes `fill-brand`; Off takes `fill-secondary` with a `border-selected` outline. Do not recolour a switch to show success, warning or error.
- **Disabled keeps its position.** A disabled switch still shows whether it is On or Off; only the fills change to the disabled tokens.
- **The knob is the only raised part.** It carries `Shadow/lowest`, the local shadow Orbit asks to be used sparingly. Nothing else in the switch has a shadow.
- **It lives in a row.** In lists the switch sits in the trailing slot of *List item: control*, and the row's text is its label. A switch never stands alone without a label beside it.

## States

| State | What changes |
| --- | --- |
| On · Enabled | iOS track `Color/bg/fill/fill-brand`, knob `Color/bg/surface/surface` at the trailing end. Android + web bar `Color/bg/surface/surface-brand`, knob `Color/bg/fill/fill-brand` |
| Off · Enabled | Track or bar `Color/bg/fill/fill-secondary` with a `Border/Width/025` outline in `Color/border/border-selected`; knob `Color/bg/surface/surface` at the leading end |
| On · Disabled | iOS track `Color/bg/fill/fill-brand-disabled`. Android + web bar `Color/bg/fill/fill-disabled`, knob `Color/bg/fill/fill-brand-disabled` |
| Off · Disabled | Track or bar `Color/bg/fill/fill-disabled`; Android + web knob `Color/bg/surface/surface-disabled` |

## Sizes

| Platform | Box | Track |
| --- | --- | --- |
| iOS | 52 × 48 | 52 × 32 |
| Android + web | 36 × 48 | 34 × 14 |

## Tokens

| Part | Token |
| --- | --- |
| Layout | `Space/0` · `Space/050` · `Space/200` · `Space/350` |
| Track and bar · shape | `Border/Radius/full` · `Border/Width/025` |
| Knob · shadow | `Shadow/lowest` |
| iOS track · On | `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-brand-disabled` (Disabled) |
| iOS track · Off | `Color/bg/fill/fill-secondary` · `Color/bg/fill/fill-disabled` (Disabled) · border `Color/border/border-selected` |
| iOS knob | `Color/bg/surface/surface` |
| Android + web bar · On | `Color/bg/surface/surface-brand` · `Color/bg/fill/fill-disabled` (Disabled) |
| Android + web bar · Off | `Color/bg/fill/fill-secondary` · `Color/bg/fill/fill-disabled` (Disabled) · border `Color/border/border-selected` |
| Android + web knob · On | `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-brand-disabled` (Disabled) |
| Android + web knob · Off | `Color/bg/surface/surface` · `Color/bg/surface/surface-disabled` (Disabled) |

## Notes from Figma

- iOS has a 52 × 32 track. Android + web has a 34 × 14 track.
- Selected is On or Off. State is Enabled or Disabled.
- Used in List item: control.
