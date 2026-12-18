# List item: core

Status: **Reconciled** · Source: Orbit · Figma `201:7814` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

The base list row: a label, optional paragraph and leading artwork, with a trailing label, chevron, badge or buttons. Compact and Standard sizes, plus a Loading state.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ List item: core (`2010:303`) |
| Component set | `List item: core` (`201:7814`) · 57 variants |
| Expert examples | `2014:3684` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Compact · Standard | Compact |
| Artwork | Variant | None · Icon small · Icon medium · Icon large · Custom | None |
| Layout | Variant | Simple · Label trailing · Chevron · Chevron + Label trailing · Badge · Two buttons · Button | Simple |
| State | Variant | Enabled · Loading | Enabled |
| Label | Text | any text | Label |
| Paragraph | Text | any text | Paragraph |
| Label trailing | Text | any text | Label |
| Paragraph trailing | Text | any text | Paragraph |
| Line 2 | Boolean | true · false | true |
| Divider | Boolean | true · false | true |
| Leading artwork | Instance swap | any Orbit icon | Heart (`20:34813`) |

Not every combination is drawn. Compact is drawn with Artwork None, Icon small or Icon medium, in the Simple, Label trailing, Chevron, Chevron + Label trailing and Badge layouts. Standard is drawn with every Artwork and every Layout. Loading is drawn for the Label trailing layout only, without Custom artwork.

## Rules

- **This is the base row for content and navigation.** A label, an optional paragraph and optional leading artwork, with one trailing element. A row whose trailing element is a switch, check, radio, grabber or stepper is *List item: control*.
- **One trailing layout per row.** Simple, Label trailing, Chevron, Chevron + Label trailing, Badge, Two buttons or Button. Do not combine them beyond what the Layout values give.
- **Compact is one line.** Compact rows have a label and no paragraph, and are drawn with no artwork or an icon only, in the Simple, Label trailing, Chevron, Chevron + Label trailing and Badge layouts.
- **Buttons and Custom artwork need Standard.** Two buttons, Button, Icon large and Custom are drawn for `Size=Standard` only.
- **The trailing buttons are fixed.** Two buttons is two Secondary, Circle, Small buttons. Button is one Secondary, Pill, Small button. A row never holds a Primary button.
- **The badge is the Hint badge.** `Layout=Badge` shows the 8 dot in `Color/bg/fill/fill-brand`. It carries no number or text.
- **Line 2 switches both paragraphs.** Turning Line 2 off hides Paragraph and Paragraph trailing together.
- **Text styles are fixed.** Label and Label trailing are `Heading/heading-md` in `Color/text/text`. Paragraph and Paragraph trailing are `Body/body-lg/default` in `Color/text/text-secondary`.
- **The divider is part of the row.** It is the Cell divider, inset `Space/400` from the leading edge. Turn it off with the Divider property on the last row of a group. Do not add a separate line.
- **Loading is drawn for Label trailing only.** The skeleton keeps the leading and trailing text blocks and the artwork block, without Custom artwork.

## States

| State | What changes |
| --- | --- |
| Enabled | Row `Color/bg/surface/surface`. Label `Color/text/text`, paragraph `Color/text/text-secondary`, leading icon and chevron `Color/icon/icon` |
| Loading | Texts and artwork are replaced by blocks in `Color/bg/fill/fill-secondary`, `Border/Radius/100`: label 96 × 16, paragraph 140 × 12, label trailing 56 × 16, paragraph trailing 36 × 12, artwork 16, 20 or 24 square. The row is 4 shorter in Compact and 8 shorter in Standard. The divider stays |
| Button pressed | A nested button takes its own Pressed look, `Color/bg/fill/fill-secondary-selected` (see Button). The row has no pressed variant |

## Sizes

| Size | Artwork | Enabled | Loading |
| --- | --- | --- | --- |
| Compact | None · Icon small · Icon medium | 375 × 44 | 375 × 40 |
| Standard | None · Icon small · Icon medium · Icon large | 375 × 72 | 375 × 64 |
| Standard | Custom | 375 × 80 | not drawn |

## Tokens

| Part | Token |
| --- | --- |
| Row · fill | `Color/bg/surface/surface` |
| Content frame · side padding and gap | `Space/400` |
| Text frame · vertical padding | `Space/300` (Compact) · `Space/400` (Standard) |
| Text frame · gap | `Space/100` |
| Label, Label trailing | `Heading/heading-md` · `Color/text/text` |
| Paragraph, Paragraph trailing | `Body/body-lg/default` · `Color/text/text-secondary` |
| Leading icon | `Color/icon/icon` · 24 × 24 |
| Custom artwork | `Color/bg/fill/fill` · `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-inverse` · `Color/bg/surface/surface-brand` |
| Artwork frame · vertical padding | `Space/400` |
| Divider | `Color/border/border` · `Border/Width/025` · `Space/400` (left inset) |
| Chevron | `Color/icon/icon` · `Border/Width/035` |
| Badge (Hint badge) | `Color/bg/fill/fill-brand` |
| Two buttons · slot padding | `Space/150` |
| Two buttons · each button | `Color/bg/fill/fill-secondary` · `Border/border-radius-button-full` · `Space/250` |
| Two buttons · icons | `Color/icon/icon` |
| Button · slot padding | `Space/150` |
| Button | `Color/bg/fill/fill-secondary` · `Border/border-radius-button-full` · `Space/250` · `Space/400` |
| Button · label | `Heading/heading-sm` · `Color/text/text` |
| Skeleton blocks (Loading) | `Color/bg/fill/fill-secondary` · `Border/Radius/100` |

## Notes from Figma

- Size: Compact or Standard.
- Artwork: None, Icon small, Icon medium, Icon large, Custom (Artwork container 48).
- The description gives the icon sizes as 16, 20 and 24. In the Enabled variants all three values hold the same 24 × 24 Heart instance, with the text starting 56 from the leading edge. Only the Loading skeleton steps 16, 20 and 24.
- Paragraph and Paragraph trailing are layers of the Standard variants only, so Line 2 has no effect on a Compact row.
- The row has no pressed, selected or disabled variant.
- Layout: Simple, Label trailing, Chevron, Chevron + Label trailing, Badge (Hint badge), Two buttons (two Secondary, Circle, Small buttons), Button (Secondary, Pill, Small).
- State: Enabled or Loading.
- Leading artwork swaps from the Icons set. Heart is the default.
