# Stepper

Status: **Reconciled** · Source: Orbit · Figma `197:6819` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Increases or decreases a value with minus and plus buttons around the current value. Enabled and Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Stepper (`2010:331`) |
| Component set | `Stepper` (`197:6819`) · 2 variants |
| Expert examples | `2016:1110` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| State | Variant | Enabled · Disabled | Enabled |
| Value | Text | any text | 0 |

Both variants are 128 × 48.

## Rules

- **Use it to raise or lower a value one step at a time.** Minus on the left, plus on the right, the current value between them. For a number that is also typed, use Stepper field.
- **The buttons are Orbit Buttons.** Each is a Secondary, Circle, Small Button with an icon only. Do not draw your own circles; pressed and disabled looks come from Button.
- **Each button keeps a 48 touch box.** The visible circle is 36 inside a 48 box with `Space/150` padding, so the whole Stepper is 128 by 48. Do not crop it to the circles.
- **The value has a fixed 24 width and is centred.** It is set in `Heading/heading-md`, so the buttons do not move as the number changes.
- **Disabled is the whole control.** Both buttons take `Color/bg/fill/fill-disabled` with `Color/icon/icon-disabled`, and the value takes `Color/text/text-disabled`. The value stays shown.
- **The value is the only text.** The Stepper has no label of its own; the row or card it sits in names what is counted.

## States

| State | What changes |
| --- | --- |
| Enabled | Buttons `Color/bg/fill/fill-secondary` with `Color/icon/icon`. Value `Color/text/text` |
| Disabled | Buttons `Color/bg/fill/fill-disabled` with `Color/icon/icon-disabled`. Value `Color/text/text-disabled` |

## Tokens

| Part | Token |
| --- | --- |
| Layout | `Space/100` · `Space/150` |
| Button | `Color/bg/fill/fill-secondary` · `Color/bg/fill/fill-disabled` · `Border/border-radius-button-full` · `Space/250` |
| Button icon | `Color/icon/icon` · `Color/icon/icon-disabled` |
| Value | `Color/text/text` · `Color/text/text-disabled` · `Heading/heading-md` |

## Notes from Figma

- Two Secondary, Circle, Small Buttons (Minus and Plus) and a value.
- The buttons are named Subtract and Add. Each is a 48 box around a 36 circle with a 16 icon.
- The Minus icon is a plain 10.7 by 2 bar. Plus is the Solid, X Small icon.
- The set has no Pressed variant. A pressed button takes Button's Secondary, Pressed fill, `Color/bg/fill/fill-secondary-selected`.
- No variant disables one button alone, for a value at its lowest or highest.
