# List heading

Status: **Reconciled** · Source: Orbit · Figma `198:6829` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Titles a group of list items, on one or two lines, with an optional button, trailing label or icon button. Includes a Loading skeleton.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ List heading (`2010:301`) |
| Component set | `List heading` (`198:6829`) · 12 variants |
| Expert examples | `2014:2855` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Lines | Variant | 1 line · 2 lines | 1 line |
| Layout | Variant | Simple · Button · Label trailing · Icon button | Simple |
| State | Variant | Enabled · Loading | Enabled |
| Heading | Text | any text | Heading |
| Sub heading | Text | any text | Sub heading |
| Label trailing | Text | any text | Label |
| Paragraph trailing | Text | any text | Paragraph |

Loading is drawn for the Simple and Label trailing layouts only.

## Rules

- **A list heading titles a group of list items.** It sits above the rows it names and is part of the list, not a page title.
- **One trailing element at most.** Layout is Simple, Button, Label trailing or Icon button. A heading never carries two of them.
- **The trailing buttons are fixed.** Button is a Secondary, Pill, Small button. Icon button is a Secondary, Circle, Small button. Do not swap in a Primary or a Medium button.
- **Top space depends on the layout.** Simple and Label trailing have `Space/600` above and `Space/200` below. Button and Icon button have `Space/400` above and `Space/0` below, because the button's own 48 box supplies the space.
- **Text styles are fixed.** Heading is `Heading/heading-xl` in `Color/text/text`. Sub heading is `Body/body-xl/default` in `Color/text/text-secondary`. Do not restyle them to make a heading louder or quieter.
- **Paragraph trailing needs two lines.** With `Lines=1 line` the trailing side shows Label trailing only. With `Lines=2 lines` it shows Label trailing above Paragraph trailing.
- **Loading is drawn for Simple and Label trailing only.** A heading with a Button or Icon button has no skeleton in Figma.
- **A skeleton block stands for each line of text.** Blocks are `Color/bg/fill/fill-secondary` with `Border/Radius/100`, stacked `Space/100` apart, and the row is shorter than the Enabled row.

## States

| State | What changes |
| --- | --- |
| Enabled | Heading `Heading/heading-xl` in `Color/text/text`. Sub heading `Body/body-xl/default` in `Color/text/text-secondary`. Label trailing `Heading/heading-md` in `Color/text/text`. Paragraph trailing `Body/body-lg/default` in `Color/text/text-secondary` |
| Loading | Each text is replaced by a block in `Color/bg/fill/fill-secondary`, `Border/Radius/100`: heading 150 × 24, sub heading 210 × 16, label trailing 60 × 16, paragraph trailing 40 × 12. The gap between stacked blocks becomes `Space/100` |
| Button pressed | The nested button takes its own Pressed look, `Color/bg/fill/fill-secondary-selected` (see Button) |

## Sizes

| Lines | Layout | Enabled | Loading |
| --- | --- | --- | --- |
| 1 line | Simple · Label trailing | 375 × 64 | 375 × 56 |
| 1 line | Button · Icon button | 375 × 64 | not drawn |
| 2 lines | Simple · Label trailing | 375 × 82 | 375 × 76 |
| 2 lines | Button · Icon button | 375 × 66 | not drawn |

## Tokens

| Part | Token |
| --- | --- |
| Container · fill | `Color/bg/surface/surface` |
| Container · side padding and gap | `Space/400` |
| Container · top padding | `Space/600` (Simple and Label trailing) · `Space/400` (Button and Icon button) |
| Container · bottom padding | `Space/200` (Simple and Label trailing) · `Space/0` (Button and Icon button) |
| Heading | `Heading/heading-xl` · `Color/text/text` |
| Sub heading | `Body/body-xl/default` · `Color/text/text-secondary` |
| Label trailing | `Heading/heading-md` · `Color/text/text` |
| Paragraph trailing | `Body/body-lg/default` · `Color/text/text-secondary` |
| Button slot · padding | `Space/150` |
| Button | `Color/bg/fill/fill-secondary` · `Border/border-radius-button-full` · `Space/250` · `Space/400` |
| Button · label | `Heading/heading-sm` · `Color/text/text` |
| Icon button | `Color/bg/fill/fill-secondary` · `Border/border-radius-button-full` · `Space/250` |
| Icon button · icon | `Color/icon/icon` |
| Skeleton blocks (Loading) | `Color/bg/fill/fill-secondary` · `Border/Radius/100` · `Space/100` (gap) |

## Notes from Figma

- Lines: 1 line or 2 lines.
- Layout: Simple, Button (Secondary, Pill, Small), Label trailing, Icon button (Secondary, Circle, Small).
- State: Enabled or Loading (skeleton).
- The heading uses `Heading/heading-xl`. The sub heading uses `Body/body-xl/default`.
- Paragraph trailing is a layer of the `Lines=2 lines` variants only.
- The skeleton block sizes and the 36 high button are plain numbers with no token.
