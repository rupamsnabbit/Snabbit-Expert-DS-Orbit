# Dialog

Status: **Reconciled** · Source: Orbit · Figma `238:2814` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A centred web modal, 480 wide, with a title, description, optional artwork and up to four actions plus an X dismiss.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Dialog (`2010:294`) |
| Component set | `Dialog` (`238:2814`) · 3 variants |
| Expert examples | `2014:1659` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Artwork none · Artwork trailing · Artwork top | Artwork none |
| Title | Text | any | Title |
| Description | Text | any | Your booking is almost done. Confirm the slot and address, and we will assign a trusted expert right away. |
| Confirm | Boolean | true · false | true |
| Dismiss | Boolean | true · false | false |
| Secondary 1 | Boolean | true · false | false |
| Secondary 2 | Boolean | true · false | false |
| X dismiss | Boolean | true · false | false |

## Rules

- **Dialog is the web modal.** It is 480 wide and centred. On mobile the blocking surface is Modal sheet.
- **A dialog blocks the page, so it always sits on the scrim.** It carries `Shadow/high`, which Orbit always pairs with the `Color/bg/overlay` scrim. Place it on Modal overlay with Platform=Web.
- **One Confirm, on the trailing side.** Confirm is the only Primary button; it is the one action on by default and sits last in the row. Dismiss (Rect, Tertiary) sits just before it.
- **Other actions are Secondary and lead.** Secondary 1 and Secondary 2 (Rect, Secondary, Medium) sit on the leading side of the row, away from Confirm.
- **Four actions is the limit.** Each button is 96 wide and the row gap is `Space/400`, so four buttons fill the 432 row exactly. There is no room for a fifth or for a long label.
- **X dismiss is separate from the actions.** It is a Circle, Tertiary, Small icon button at the top trailing corner, 8 from each edge, off by default. It floats over the dialog and does not reserve space beside the title.
- **Title, then description, then actions.** Title is `Heading/heading-2xl`, Description is `Body/body-xl/default`, both in `Color/text/text`, `Space/400` apart; the actions follow after `Space/1000`.
- **Artwork is a layout.** Artwork top is a 200 high band across the top, clipped by the dialog's `Border/Radius/400`. Artwork trailing is a 72 square with `Border/Radius/300` beside the description. Artwork none has neither.
- **The surface does not change.** Every layout keeps `Color/bg/surface/surface`, `Border/Radius/400`, `Shadow/high` and `Space/600` of padding.

## States

| State | What changes |
| --- | --- |
| Layout · Artwork none | Title, description and actions in one container with padding `Space/600` |
| Layout · Artwork trailing | The description shares a row with a 72 square in `Color/bg/surface/surface-brand`, `Border/Radius/300`, gap `Space/400`; the description wraps narrower |
| Layout · Artwork top | A 480 × 200 band in `Color/bg/surface/surface-brand` above the container; the dialog's own padding moves to the container under it |
| Confirm · true | Button, Rect, Primary: `Color/bg/fill/fill-brand`, label `Color/text/text-inverse`. Last on the trailing side |
| Dismiss · true | Button, Rect, Tertiary: no fill, label `Color/text/text`. Before Confirm |
| Secondary 1 · Secondary 2 · true | Button, Rect, Secondary: `Color/bg/fill/fill-secondary`, label `Color/text/text`. On the leading side |
| X dismiss · true | Circle, Tertiary, Small icon button at the top trailing corner; 36 circle in a 48 box with `Space/150` around it |
| Button · Pressed | Primary takes `Color/bg/fill/fill-brand-selected`, Secondary `Color/bg/fill/fill-secondary-selected`, Tertiary and X dismiss `Color/bg/fill/fill-selected` (states of Button) |

## Sizes

| Layout | Box |
| --- | --- |
| Artwork none | 480 × 228 |
| Artwork trailing | 480 × 264 |
| Artwork top | 480 × 428 |

## Tokens

| Part | Token |
| --- | --- |
| Surface | `Color/bg/surface/surface` · `Border/Radius/400` · `Shadow/high` |
| Container | padding `Space/600` · gap `Space/1000` |
| Content frame | gap `Space/400` |
| Title | `Color/text/text` · `Heading/heading-2xl` |
| Description | `Color/text/text` · `Body/body-xl/default` |
| Artwork placeholder | `Color/bg/surface/surface-brand` · trailing artwork `Border/Radius/300` |
| Actions row · Leading and Trailing groups | gap `Space/400` |
| Confirm button | `Color/bg/fill/fill-brand` · `Color/text/text-inverse` · `Heading/heading-md` · `Border/border-radius-button` · padding `Space/350` · `Space/400` |
| X dismiss | outer padding `Space/150` |

`Shadow/high` resolves through the `Elevation/shadow-high/*` variables.

## Notes from Figma

- Dialog is for web, 480 wide.
- Actions: Secondary 1 and Secondary 2 (Button, Rect, Secondary, Medium), Dismiss (Rect, Tertiary), Confirm (Rect, Primary), X dismiss (Circle, Tertiary, Small, Cross).
- Use it on the Modal overlay with Platform=Web.
- The Figma description names the elevation "Elevations/08dp". The effect style applied is `Shadow/high`.
- Every action button is 96 × 48. Four buttons and three `Space/400` gaps fill the 432 wide row exactly.
- X dismiss is placed over the dialog at the top trailing corner, 8 from the top and the trailing edge. The title keeps its full width, so a long title runs under it.
- The Description's default text is Consumer wording (a booking). The Expert examples keep it.
