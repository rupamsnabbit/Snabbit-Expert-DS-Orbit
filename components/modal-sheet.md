# Modal sheet

Status: **Reconciled** · Source: Orbit · Figma `237:2682` · Theme: Snabbit Expert · Orbit status: Stable (18 Dec 2026)

A bottom sheet for mobile: a sheet header, content and a button dock, with no artwork, artwork on top or artwork trailing. Modal sheet - Large title adds a large-title sheet with a close button, a swappable content slot and an action, floating or docked.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Modal sheet (`2010:310`) |
| Component set | `Modal sheet` (`237:2682`) · 3 variants |
| Sub-components | `Modal sheet - Large title` (`2045:745`) · 2 variants<br>`Chip - Sheet (private)` (`2045:408`) · 2 variants<br>`Slot - Sheet content (private)` (`2047:799`)<br>`Sheet content - Text (example)` (`2050:541`)<br>`Sheet content - Chips (example)` (`2047:806`) |
| Expert examples | `2014:5333` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Artwork none · Artwork top · Artwork trailing | Artwork none |
| Content | Instance swap | any component | Slot - Sheet content (private) (`2047:799`) |
| Action | Boolean | true · false | true |

### Modal sheet - Large title

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Presentation | Variant | Floating · Docked | Floating |
| Title | Text | any | Account |
| Content | Instance swap | any component | Slot - Sheet content (private) (`2047:799`) |
| Close button | Boolean | true · false | true |
| Action | Boolean | true · false | true |

### Chip - Sheet (private)

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Selected | Variant | False · True | False |
| Label | Text | any | My orders |
| Icon | Boolean | true · false | true |
| Leading icon | Instance swap | any Orbit icon | `42:5174` |

### Sheet content - Text (example)

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Text | Text | any | Snabbit helps you book trusted home experts in minutes. Review the details below and confirm to continue. |

## Rules

- **A modal sheet blocks the screen, so it always sits on the scrim.** The sheet carries `Shadow/high`, the level Orbit keeps for blocking surfaces on mobile, and that level is always paired with the `Color/bg/overlay` scrim (Modal overlay, Scrim=Dark).
- **Pick the set by the title.** Modal sheet has a centred `Heading/heading-lg` title in a Sheet header with a divider. Modal sheet - Large title has a left-aligned `Heading/heading-2xl` title and is for selection, filters, forms, confirmations or any custom content.
- **Swap the Content slot; never ship the placeholder.** The default content is Slot - Sheet content (private), a dashed `border-brand` box that is not for final screens. Text (example) and Chips (example) are the preferred swaps, and any component can be swapped in.
- **One action, full width, in the dock.** The dock holds a single Button (Rect, Primary, Medium). The Action boolean hides it; there is no slot for a second button.
- **Artwork is a layout, not content.** Artwork top is a 200 high band under the header, edge to edge. Artwork trailing is a 72 square with `Border/Radius/300` beside the content. Both are drawn for Modal sheet only; Large title has no artwork layout.
- **Modal sheet has no close button.** Its Sheet header is Title only, Fixed, with no buttons. Only Large title has a Close button, a Circle Tertiary icon button on `surface` with `Shadow/low` at the top trailing corner, 8 from each edge.
- **Leave room for the Close button.** The Large title header keeps `Space/1200` free on the trailing side, so the title wraps before it reaches the button.
- **Floating or Docked is a presentation, not a size.** Floating is inset by `Space/400` on every side with `Border/Radius/500` on all corners and no Home indicator. Docked is full width with `Border/Radius/400` on the top corners only and a Home indicator, the same shape as Modal sheet.
- **Chips in a sheet are the sheet's own chips.** Chip - Sheet (private) is a private part of Modal sheet - Large title; it is not used outside a sheet.
- **The sheet hugs its content.** The header, the padding (`Space/600` by `Space/400` in Modal sheet; `Space/800` top and `Space/400` sides in Large title) and the dock are fixed; the height follows what is in the slot.

## States

| State | What changes |
| --- | --- |
| Layout · Artwork none | Sheet header, Content, Button dock. Content is a column |
| Layout · Artwork top | A 200 high `Color/bg/surface/surface-brand` band between the header and the content |
| Layout · Artwork trailing | Content becomes a row with gap `Space/400`; a 72 square in `Color/bg/surface/surface-brand` with `Border/Radius/300` sits on the trailing side, centred |
| Presentation · Floating | Outer inset `Space/400`; sheet radius `Border/Radius/500` on all corners; bottom padding `Space/400`; no Home indicator |
| Presentation · Docked | No inset; top corners `Border/Radius/400`, bottom corners `Border/Radius/0`; Home indicator under the button with gap `Space/200` |
| Action · false | The Button is hidden. Modal sheet keeps the Home indicator; Large title Floating keeps only its bottom padding |
| Close button · false | The Close button is hidden; the header keeps its `Space/1200` trailing padding |
| Chip · Selected=False | Fill `Color/bg/surface/surface`, border `Color/border/border` at `Border/Width/025`, label `Color/text/text`, icon `Color/icon/icon` |
| Chip · Selected=True | Fill `Color/bg/fill/fill-inverse`, label `Color/text/text-inverse`, icon `Color/icon/icon-inverse` |
| Button · Pressed | The dock button takes `Color/bg/fill/fill-brand-selected`; the Close button takes `Color/bg/fill/fill-selected` (states of Button) |

## Sizes

| Component | Variant | Box |
| --- | --- | --- |
| Modal sheet | Artwork none · Artwork trailing | 375 × 314 |
| Modal sheet | Artwork top | 375 × 514 |
| Modal sheet - Large title | Floating | 375 × 336 |
| Modal sheet - Large title | Docked | 375 × 330 |
| Chip - Sheet (private) | both | 130 × 38 |

## Tokens

### Modal sheet

| Part | Token |
| --- | --- |
| Sheet · elevation | `Shadow/high` |
| Sheet header | `Color/bg/surface/surface` · `Border/Radius/400` · `Space/200` |
| Sheet header · title | `Heading/heading-lg` · `Color/text/text` |
| Sheet header · divider | `Color/border/border` · `Border/Width/050` |
| Content | `Color/bg/surface/surface` · `Size/control-lg` · `Space/200` · `Space/400` · `Space/600` |
| Content slot placeholder | `Color/bg/surface/surface-brand` · `Color/border/border-brand` · `Border/Width/025` · `Border/Radius/400` · `Space/100` · `Space/400` |
| Content slot placeholder · hint | `Body/body-lg/medium` · `Color/text/text-secondary` |
| Artwork top | `Color/bg/surface/surface-brand` |
| Artwork trailing | `Color/bg/surface/surface-brand` · `Border/Radius/300` |
| Button dock | `Color/bg/surface/surface` · `Space/0` · `Space/400` |
| Button | `Color/bg/fill/fill-brand` · `Border/border-radius-button` · `Space/350` · `Space/400` |
| Button · label | `Heading/heading-md` · `Color/text/text-inverse` |
| Home indicator | `Color/bg/fill/fill-inverse` · `Border/Radius/full` · `Space/200` |

### Modal sheet - Large title

| Part | Token |
| --- | --- |
| Outer inset · Floating | `Space/400` |
| Sheet | `Color/bg/surface/surface` · `Shadow/high` |
| Sheet · radius | `Border/Radius/500` (Floating) · `Border/Radius/400` and `Border/Radius/0` (Docked) |
| Sheet · padding and gap | `Space/800` · `Space/400` · `Space/600` |
| Header | `Space/1200` |
| Title | `Heading/heading-2xl` · `Color/text/text` |
| Close button | `Color/bg/surface/surface` · `Border/Radius/full` · `Shadow/low` · `Color/icon/icon` · `Border/Width/040` |
| Content slot placeholder | `Color/bg/surface/surface-brand` · `Color/border/border-brand` · `Border/Width/025` · `Border/Radius/400` · `Space/100` · `Space/400` |
| Button dock | `Space/200` |
| Button | `Color/bg/fill/fill-brand` · `Border/border-radius-button` · `Space/350` · `Space/400` |
| Button · label | `Heading/heading-md` · `Color/text/text-inverse` |
| Home indicator · Docked | `Color/bg/fill/fill-inverse` · `Border/Radius/full` · `Space/200` |

### Chip - Sheet (private)

| Part | Token |
| --- | --- |
| Shape | `Border/Radius/full` · `Border/Width/025` |
| Padding and gap | `Space/200` · `Space/400` · `Space/300` · `Space/150` |
| Unselected | `Color/bg/surface/surface` · `Color/border/border` · `Color/text/text` · `Color/icon/icon` |
| Selected | `Color/bg/fill/fill-inverse` · `Color/text/text-inverse` · `Color/icon/icon-inverse` |
| Label | `Body/body-xl/medium` |
| Icon stroke | `Border/Width/035` |

### Sheet content examples

| Part | Token |
| --- | --- |
| Text example | `Body/body-xl/default` · `Color/text/text` |
| Chips example · gap | `Space/200` |

## Notes from Figma

- Modal sheet is a bottom sheet for mobile: Sheet header (Title only, Fixed, exposed instance), Content, Button dock and Home indicator.
- The Content slot is an instance swap. Its default is the Slot - Sheet content placeholder; Text example and Chips example are the preferred swaps, and any component can be swapped in.
- The Button dock holds a Snabbit Button Rect Primary Medium, exposed. The Action boolean hides it.
- Artwork in the Artwork top and Artwork trailing layouts is a tinted `surface-brand` placeholder.
- Modal sheet - Large title is for selection, filters, forms, confirmations or any custom content. It has a `heading-2xl` title, a floating Close (Circle Tertiary icon button), the Content slot and a Button dock with an "Apply" button.
- Floating is inset by `Space/400` with all corners rounded. Docked is full width with top corners `Border/Radius/400` and a Home indicator.
- Chip - Sheet (private) is a private part of Modal sheet - Large title. Its icon is an instance swap (Outline, Small).
- Slot - Sheet content (private) is a placeholder with a dashed `border-brand` border. It is not for use in final screens.
- The Sheet header instance inside Modal sheet has no shadow of its own; `Shadow/high` is on the whole sheet.
- With the Text example in the slot, as the Expert examples have it, Modal sheet is 375 × 248 (Artwork none), 375 × 448 (Artwork top) and 375 × 266 (Artwork trailing). With the Chips example, Large title is 375 × 300 (Floating) and 375 × 294 (Docked). The Sizes table gives the masters with the 120 high placeholder.
- The Figma description of Modal sheet - Large title names the Close button's elevation "Elevations/04dp". The effect style applied is `Shadow/low`.
- In Presentation=Docked the sheet's bottom padding is bound to `Border/Radius/0`, a radius token used as a space. The value is 0.
- In Chip - Sheet (private), Selected=True, the border is bound to `Color/bg/fill/fill-inverse`, a fill token used as a stroke.
- The Expert examples keep the example chip labels (My orders, Business, Family, Delegate) and the Text example's default paragraph, which are Consumer wording.
