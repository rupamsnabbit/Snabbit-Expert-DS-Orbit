# List item: control

Status: **Reconciled** · Source: Orbit · Figma `202:8230` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A list row with a trailing control (iOS or Android + web switch, check, radio, grabber or stepper) and optional leading artwork. Enabled and Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ List item: control (`2010:302`) |
| Component set | `List item: control` (`202:8230`) · 60 variants |
| Expert examples | `2014:3205` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Control | Variant | iOS switch · Android + web switch · Check · Radio · Grabber · Stepper | iOS switch |
| Artwork | Variant | None · Icon small · Icon medium · Icon large · Custom | None |
| State | Variant | Enabled · Disabled | Enabled |
| Label | Text | any text | Label |
| Paragraph | Text | any text | Paragraph |
| Line 2 | Boolean | true · false | true |
| Divider | Boolean | true · false | true |
| Leading artwork | Instance swap | any Orbit icon | Heart (`20:34813`) |

## Rules

- **Use this row when the row sets a value.** The trailing slot holds a switch, check, radio, grabber or stepper. A row that navigates or only shows content is *List item: core*.
- **One control per row, always trailing.** The control sits at the trailing edge and the artwork at the leading edge. Do not place a control on the leading side.
- **The row's text is the control's label.** Label names what the control changes and Paragraph explains it. A control in a row has no other label.
- **Pick the control by what it does.** A switch acts at once. A check selects any number of options. A radio selects exactly one of a set. A stepper changes a count. A grabber reorders the row.
- **Pick the switch by platform.** `Control=iOS switch` on iOS, `Control=Android + web switch` everywhere else.
- **The control is the nested Orbit component.** Switch, Check, Radio, Grabber - List and Stepper are used as they are, with their own tokens. Do not redraw one inside the row.
- **Disabled dims the whole row.** Label and Paragraph both take `Color/text/text-disabled`, the leading icon takes `Color/icon/icon-disabled`, and the control takes its own Disabled variant.
- **The row is always two lines tall.** Every variant is 72 high, or 80 with Custom artwork. There is no Compact control row.
- **The divider is part of the row.** It is the Cell divider, inset `Space/400` from the leading edge. Turn it off on the last row of a group.

## States

| State | What changes |
| --- | --- |
| Enabled | Label `Color/text/text`, Paragraph `Color/text/text-secondary`, leading icon `Color/icon/icon`, control in its Enabled variant |
| Disabled | Label and Paragraph `Color/text/text-disabled`. Leading icon `Color/icon/icon-disabled`. Custom artwork at 40% opacity. Switch track `Color/bg/fill/fill-brand-disabled` (iOS) or bar `Color/bg/fill/fill-disabled` and knob `Color/bg/fill/fill-brand-disabled` (Android + web). Check box and Radio outer `Color/bg/fill/fill-brand-disabled` with the mark or dot in `Color/icon/icon-brand-on-bg-fill-disabled`. Grabber bars `Color/icon/icon-disabled`. Stepper buttons `Color/bg/fill/fill-disabled`, icons `Color/icon/icon-disabled`, value `Color/text/text-disabled` |
| Control off, unchecked or unselected | Not a variant of the row. The nested control changes as its own spec says (Switch, Check, Radio) |

## Sizes

| Artwork | Box |
| --- | --- |
| None · Icon small · Icon medium · Icon large | 375 × 72 |
| Custom | 375 × 80 |

## Tokens

| Part | Token |
| --- | --- |
| Row · fill | `Color/bg/surface/surface` |
| Content frame · side padding and gap | `Space/400` |
| Text frame · vertical padding | `Space/400` |
| Text frame · gap | `Space/100` |
| Label | `Heading/heading-md` · `Color/text/text` · Disabled `Color/text/text-disabled` |
| Paragraph | `Body/body-lg/default` · `Color/text/text-secondary` · Disabled `Color/text/text-disabled` |
| Leading icon | `Color/icon/icon` · Disabled `Color/icon/icon-disabled` |
| Custom artwork | `Color/bg/fill/fill` · `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-inverse` · `Color/bg/surface/surface-brand` |
| Artwork frame · vertical padding | `Space/400` |
| Divider | `Color/border/border` · `Border/Width/025` · `Space/400` (left inset) |
| iOS switch · track | `Color/bg/fill/fill-brand` · Disabled `Color/bg/fill/fill-brand-disabled` · `Border/Radius/full` · `Space/050` |
| iOS switch · knob | `Color/bg/surface/surface` · `Shadow/lowest` |
| iOS switch · slot padding | `Space/200` |
| Android + web switch · bar | `Color/bg/surface/surface-brand` · Disabled `Color/bg/fill/fill-disabled` · `Border/Radius/full` |
| Android + web switch · knob | `Color/bg/fill/fill-brand` · Disabled `Color/bg/fill/fill-brand-disabled` · `Shadow/lowest` |
| Android + web switch · slot padding | `Space/350` |
| Check · box | `Color/bg/fill/fill-brand` · Disabled `Color/bg/fill/fill-brand-disabled` · `Border/Radius/100` · `Space/050` |
| Check · mark | `Color/icon/icon-inverse` · Disabled `Color/icon/icon-brand-on-bg-fill-disabled` |
| Radio · outer | `Color/bg/fill/fill-brand` · Disabled `Color/bg/fill/fill-brand-disabled` · `Border/Radius/full` · `Space/050` |
| Radio · dot | `Color/icon/icon-brand-on-bg-fill` · Disabled `Color/icon/icon-brand-on-bg-fill-disabled` |
| Grabber · bars | `Color/icon/icon` · Disabled `Color/icon/icon-disabled` · `Space/100` (gap) |
| Stepper · buttons | `Color/bg/fill/fill-secondary` · Disabled `Color/bg/fill/fill-disabled` · `Border/border-radius-button-full` · `Space/250` · `Space/150` |
| Stepper · icons | `Color/icon/icon` · Disabled `Color/icon/icon-disabled` |
| Stepper · value | `Heading/heading-md` · `Color/text/text` · Disabled `Color/text/text-disabled` · `Space/100` (gap) |

## Notes from Figma

- Control: iOS switch, Android + web switch, Check, Radio, Grabber, Stepper. Each is a nested Orbit component (Switch, Check, Radio, Grabber - List, Stepper).
- Artwork: None, Icon small, Icon medium, Icon large, Custom.
- State: Enabled or Disabled.
- Other properties: Label, Paragraph, Line 2, Divider, Leading artwork.
- The row is drawn with the control On, Checked or Selected only. Off, Unchecked and Unselected come from the nested control.
- Icon small, Icon medium and Icon large all hold the same 24 × 24 Heart instance.
- Disabled Custom artwork is shown at 40% opacity, a plain number with no token.
- Control frames: iOS switch 52 × 48, Android + web switch 36 × 48, Check, Radio and Grabber 24 × 24, Stepper 128 × 48.
