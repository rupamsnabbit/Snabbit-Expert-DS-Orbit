# Sheet header

Status: **Reconciled** · Source: Orbit · Figma `236:3049` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

The header of a bottom sheet: title, optional description and leading or trailing buttons. Draggable (with grabber) or Fixed, with Default, Defined progress and Indefinite progress states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Sheet header (`2010:326`) |
| Component set | `Sheet header` (`236:3049`) · 36 variants |
| Sub-components | `Grabber - Sheet` (`236:2323`) |
| Expert examples | `2015:6518` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Title only · Hint only · Title + description | Title only |
| Behavior | Variant | Draggable · Fixed | Draggable |
| State | Variant | Default · Defined progress · Indefinite progress | Default |
| Buttons | Variant | True · False | True |
| Button leading | Boolean | true · false | true |
| Button trailing | Boolean | true · false | true |
| Title | Text | any text | Title |
| Description | Text | any text | Description |

## Rules

- **It is the top of a sheet, nothing else.** The header has `Border/Radius/400` on its top corners only and fills the sheet's width. It is not used as a page header; Navigation header does that.
- **The header stays above the sheet's content.** It carries `Shadow/low`, the level Orbit uses for navigation that stays above scrolling content. Inside Modal sheet the header's own shadow is off and the sheet carries `Shadow/high`.
- **Behavior says whether the sheet can be dragged.** Draggable shows the Grabber - Sheet bar on top; Fixed has no grabber and `Space/200` of top padding instead. Do not show a grabber on a sheet that does not move.
- **Pick the Layout by what the sheet needs to say.** Title only is a `Heading/heading-lg` title. Title + description adds one `Body/body-lg/default` line under it. Hint only drops the title and shows one `Body/body-xl/default` line in `Color/text/text-secondary`.
- **Text is centred and stays on one row.** The content row is `Size/control-lg` high in every layout; Title + description fits its two lines (24 and 16) inside that 48.
- **Buttons are Circle, Tertiary, icon only.** Leading is Back arrow, trailing is Cross, each in a 48 box, `Color/icon/icon`. Button leading and Button trailing hide one side; Buttons=False removes both and gives the text the full width with `Space/400` side padding.
- **The bottom edge shows one thing: a divider or progress.** Default draws the Section divider. Defined progress and Indefinite progress replace it with a Small Progress bar (2 high), determinate or indeterminate. A header never shows both.
- **Progress is brand on neutral.** The track is `Color/bg/fill/fill-secondary` and the indicator `Color/bg/fill/fill-brand`, both `Border/Radius/full`, edge to edge.

## States

| State | What changes |
| --- | --- |
| Behavior · Draggable | A 12 high grabber row on top with a 48 × 4 bar in `Color/bg/fill/fill-secondary`; no top padding. Header is 76 high |
| Behavior · Fixed | No grabber; top padding `Space/200`. Header is 64 high |
| State · Default | Divider (Class=Section) on the bottom edge: `Color/border/border` at `Border/Width/050` |
| State · Defined progress | The divider is replaced by Progress bar - Determinate, Small: 2 high track `Color/bg/fill/fill-secondary`, indicator `Color/bg/fill/fill-brand`. Header is 2 taller |
| State · Indefinite progress | The divider is replaced by Progress bar - Indeterminate, Small: same tokens, a 120 wide indicator. Header is 2 taller |
| Layout · Title only | Title in `Heading/heading-lg`, `Color/text/text` |
| Layout · Hint only | Description alone in `Body/body-xl/default`, `Color/text/text-secondary` |
| Layout · Title + description | Title, then Description in `Body/body-lg/default`, `Color/text/text-secondary`, with no gap |
| Buttons · True | Row padding `Space/200`; a 48 Circle Tertiary button on each side, text between them |
| Buttons · False | Row padding `Space/400`; text only |
| Button · Pressed | The pressed button takes `Color/bg/fill/fill-selected` (state of Button) |

## Sizes

| Behavior | State | Box |
| --- | --- | --- |
| Draggable | Default | 375 × 76 |
| Draggable | Defined progress · Indefinite progress | 375 × 78 |
| Fixed | Default | 375 × 64 |
| Fixed | Defined progress · Indefinite progress | 375 × 66 |

The grabber is 375 × 12.

## Tokens

| Part | Token |
| --- | --- |
| Container | `Color/bg/surface/surface` · `Border/Radius/400` · `Shadow/low` · `Space/0` · `Space/200` |
| Grabber bar | `Color/bg/fill/fill-secondary` · `Border/Radius/full` |
| Content row | `Size/control-lg` · `Space/0` · `Space/200` · `Space/400` |
| Title | `Color/text/text` · `Heading/heading-lg` |
| Description | `Color/text/text-secondary` · `Body/body-xl/default` · `Body/body-lg/default` |
| Button | `Border/border-radius-button-full` · `Space/350` |
| Button icon | `Color/icon/icon` |
| Divider (Default) | `Color/border/border` · `Border/Width/050` |
| Progress track | `Color/bg/fill/fill-secondary` · `Border/Radius/full` · `Space/100` |
| Progress indicator | `Color/bg/fill/fill-brand` · `Border/Radius/full` |

## Notes from Figma

- The container is on surface with a top radius of `Border/Radius/400`.
- Title is `Heading/heading-lg` in text.
- Description is body-xl for Hint only and body-lg for Title + description, in text-secondary.
- Actions are Button, Circle, Tertiary, Icon only (Back arrow, Cross).
- Default shows a section divider. Defined progress shows a Small determinate progress bar. Indefinite progress shows a Small indeterminate progress bar.
- `Grabber - Sheet` is a private part of the Draggable header. Its bar is fill-secondary with `Border/Radius/full`.
- The Figma description names the elevation "Elevations/04dp". The effect style applied is `Shadow/low`.
- The divider is 0 high with a centred `Border/Width/050` stroke, so half of it falls outside the header. Inside Modal sheet the content covers that half.
- The two button frames hug their button. With Buttons=True and only one of Button leading or Button trailing on, the text fills the space that is left and is no longer centred to the sheet.
- The header's shadow is turned off on the instance inside Modal sheet.
