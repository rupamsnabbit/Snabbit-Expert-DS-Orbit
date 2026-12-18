# Card

Status: **Reconciled** · Source: Orbit · Figma `230:23337` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Ready-composed card templates built from Card elements: Isolated or Feed, with artwork trailing, media top, middle or bottom, or an artwork background. Each comes in Enabled and Loading.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Card (`2010:290`) |
| Components | 20 standalone components named `Card / <Context> / <Layout> / <State>`. There is no component set. The first is `Card / Isolated / Artwork trailing / Enabled` (`230:23337`) |
| Sub-components | `Card element - Line item` (`228:23348`) · 10 variants<br>`Card element - Button item` (`228:23420`) · 6 variants<br>`Card element - Media item` (`228:23982`) · 34 variants |
| Expert examples | Isolated `2017:744` (render `site/components/img/card.png`) · Feed `2017:869` (render `site/components/img/card-feed.png`) |

## Properties

The card templates have no component properties. The three parts of the component name act as the axes.

| Name part | Values |
| --- | --- |
| Context | Isolated · Feed |
| Layout | Artwork trailing · Media top · Media middle · Media bottom · Artwork background |
| State | Enabled · Loading |

| Layout | Isolated · Enabled | Isolated · Loading | Feed · Enabled | Feed · Loading |
| --- | --- | --- | --- | --- |
| Artwork trailing | `230:23337` | `230:23358` | `230:23371` | `230:23395` |
| Media top | `230:23412` | `230:23438` | `230:23454` | `230:23484` |
| Media middle | `230:23504` | `230:23532` | `230:23548` | `230:23580` |
| Media bottom | `230:23600` | `230:23626` | `230:23642` | `230:23672` |
| Artwork background | `230:23692` | `230:23713` | `230:23727` | `230:23752` |

### Card element - Line item

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Class | Variant | Eyebrow · Heading · Paragraph · Tags · Compact lists · Progress bar · Currency | Eyebrow |
| State | Variant | Loading · Enabled | Loading |
| Icon leading | Boolean | true · false | false |
| Icon trailing | Boolean | true · false | false |

Loading is drawn for Eyebrow, Heading and Paragraph only.

### Card element - Button item

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Left · Center · Full width | Left |
| State | Variant | Enabled · Loading | Enabled |

### Card element - Media item

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Inset · Bleed | Inset |
| Media | Variant | Logo · Photo · Video · Illustration · Carousel | Logo |
| Size | Variant | None · Small · Large | None |
| State | Variant | Enabled · Loading | Enabled |
| Favorite button | Boolean | true · false | false |

`Size=None` is drawn for the Logo media only.

## Rules

- **Start from a template.** A card is one of the 20 ready-composed templates. Pick by Context, Layout and State; do not assemble a card from loose frames.
- **Build only from Card elements.** Content is Line item, Button item and Media item, stacked in the body with `Space/card-gap` between them and `Space/card-padding` above and below. Anything else in a card is outside Orbit.
- **Isolated stands alone, Feed stacks.** Isolated has `Border/border-radius-card` and a `Border/Width/050` stroke in `Color/border/border`. Feed is full-bleed with square corners and an 8 high `Color/bg/fill/fill-secondary` connector above and below, so stacked cards are separated by 16.
- **Mark the ends of a feed.** Feed templates carry hidden First card and Last card rectangles. Switch them on for the first and last card of a list.
- **Cards are flat.** No template has a shadow. Separation comes from the stroke (Isolated) or the connectors (Feed).
- **Elements keep a `Space/400` side inset.** Line items, Button items and inset Media items all sit 16 from the card edge. The card itself has no horizontal padding.
- **The card action is a quiet button.** Button item is a Button (Pill, Secondary, Small) aligned Left or Center, or a Button (Rect, Secondary, Small) at Full width. A card does not carry a Primary button.
- **Media has two heights.** Media item is Small (142) or Large (216), Inset with `Border/Radius/300` or Bleed at full width. Media top and Media middle use Large; Media bottom uses Small.
- **Artwork background is a placeholder for an image.** The `Color/bg/surface/surface-brand` fill stands in for imagery behind the content, with a 200 high clear area between the text and the button.
- **Loading mirrors the layout.** Each template has a Loading twin in which text, artwork, media and button become `Color/bg/fill/fill-secondary` blocks in the same positions.

## States

| State | What changes |
| --- | --- |
| Enabled · Isolated | `Color/bg/surface/surface`, `Border/border-radius-card`, `Border/Width/050` stroke in `Color/border/border`. Heading `Color/text/text`, paragraph `Color/text/text-secondary`, trailing artwork a 56 circle in `Color/bg/surface/surface-brand` with a 24 icon in `Color/icon/icon-brand` |
| Enabled · Feed | Same content on `Color/bg/surface/surface` with no radius and no stroke; `Color/bg/fill/fill-secondary` connectors top and bottom add 12 to the height |
| Enabled · Artwork background | Card fill `Color/bg/surface/surface-brand`; the Isolated version drops its stroke |
| Loading | Heading a 200 × 32 block and paragraph a 280 × 24 block (`Border/Radius/100`), trailing artwork circle, media area and an 80 × 36 button block (`Border/Radius/full`) all `Color/bg/fill/fill-secondary`. Artwork background goes back to `Color/bg/surface/surface`, with the stroke when Isolated. The card is 6 taller, or 10 for Isolated Artwork background |

## Sizes

All cards and card elements are 375 wide.

| Layout | Isolated · Enabled | Isolated · Loading | Feed · Enabled | Feed · Loading |
| --- | --- | --- | --- | --- |
| Artwork trailing | 375 × 162 | 375 × 168 | 375 × 174 | 375 × 180 |
| Media top | 375 × 394 | 375 × 400 | 375 × 406 | 375 × 412 |
| Media middle | 375 × 394 | 375 × 400 | 375 × 406 | 375 × 412 |
| Media bottom | 375 × 320 | 375 × 326 | 375 × 332 | 375 × 338 |
| Artwork background | 375 × 374 | 375 × 384 | 375 × 390 | 375 × 396 |

| Card element | Variant | Height |
| --- | --- | --- |
| Line item | Eyebrow | 16 |
| Line item | Heading | 32 |
| Line item | Paragraph | 18 (Enabled) · 24 (Loading) |
| Line item | Progress bar | 28 |
| Line item | Currency | 48 |
| Line item | Tags | 56 |
| Line item | Compact lists | 160 |
| Button item | all | 48 |
| Media item | Size=None (Logo) | 36 |
| Media item | Size=Small | 142 |
| Media item | Size=Large | 216 |

## Tokens

| Part | Token |
| --- | --- |
| Card · Isolated | `Color/bg/surface/surface` · `Border/border-radius-card` · `Color/border/border` · `Border/Width/050` |
| Card · Feed | `Color/bg/surface/surface` |
| Card · Feed connectors (First card, Last card, Top and Bottom connector) | `Color/bg/fill/fill-secondary` · connectors 8 high · First card and Last card 16 high, hidden by default |
| Card · Artwork background | `Color/bg/surface/surface-brand` |
| Card · body | padding `Space/card-padding` · gap `Space/card-gap` |
| Card · content | gap `Space/300` · horizontal inset `Space/400` |
| Card · trailing artwork | `Color/bg/surface/surface-brand` · `Border/Radius/full` · Loading `Color/bg/fill/fill-secondary` |
| Line item · inset | `Space/400` |
| Line item · Eyebrow | `Color/text/text-secondary` · `Body/body-lg/default` · gap `Space/200` |
| Line item · Heading | `Color/text/text` · `Heading/heading-xl` |
| Line item · Paragraph | `Color/text/text-secondary` · `Body/body-xl/default` |
| Line item · Currency | `Color/text/text` · `Heading/heading-3xl` |
| Line item · Progress bar | gap `Space/100` · `Space/200` · caption `Color/text/text-secondary` · `Body/body-xl/default` |
| Line item · Tags | row gap `Space/200` · tag `Color/bg/fill/fill-secondary` · `Border/Radius/100` · padding `Space/150` · gap `Space/050` |
| Line item · Compact lists | label `Color/text/text` · value `Color/text/text-secondary` · `Body/body-lg/default` · row padding `Space/200` · `Space/400` · gap `Space/200` |
| Line item · Loading skeleton | `Color/bg/fill/fill-secondary` · `Border/Radius/100` |
| Button item | inset `Space/400` · button outer padding `Space/150` · label `Heading/heading-sm` |
| Button item · Loading skeleton | `Color/bg/fill/fill-secondary` · `Border/Radius/full` · `Border/Radius/300` |
| Media item · Inset | inset `Space/400` · `Border/Radius/300` |
| Media item · Photo and Video, as used in the templates | area `Color/bg/fill/fill-secondary` · Camera icon `Color/icon/icon-secondary` |
| Media item · placeholder artwork | `Color/bg/surface/surface-brand` · `Color/icon/icon-brand` · `Color/icon/icon-secondary` |
| Media item · Logo | `Color/bg/surface/surface-brand` · `Border/Radius/100` |
| Media item · Video play button | `Color/bg/overlay` · `Color/icon/icon-inverse` · `Border/Radius/full` · padding `Space/300` |
| Media item · Carousel | slide `Border/Radius/300` · gap `Space/200` |
| Media item · Loading | `Color/bg/fill/fill-secondary` |

## Notes from Figma

- Each card is a template composed from Card elements: Line item and Button item, plus Media item in the Media layouts.
- Isolated cards use `Border/border-radius-card` with a `border/border` stroke.
- Feed cards are full-bleed with `fill-secondary` connectors. Toggle the First card and Last card rectangles at the ends of a list.
- Artwork background uses `surface-brand` as a placeholder for imagery.
- Line item classes: Eyebrow (optional leading and trailing icons), Heading, Paragraph, Currency, Progress bar (Progress bar, Determinate), Tags (Tag, Display, Secondary, Gray, Small, wrapping) and Compact lists.
- Button item is a Button (Pill, Secondary, Small) aligned Left or Center, or a Button (Rect, Secondary, Small) at Full width.
- Media item is Bleed (full width) or Inset (`Space/400` sides, `Border/Radius/300`). Small is 142 high and Large is 216 high.
- Media artwork is a tinted placeholder with no source imagery. The Favorite button is an icon Button with Heart.
- Loading states are `fill-secondary` skeletons.
- The templates use only the Heading and Paragraph line items, Button item (Left) and Media item (Inset; Photo or Video). Media top is Photo, Large; Media middle is Video, Large; Media bottom is Photo, Small.
- In the Expert theme the Photo and Video media areas are bound to `Color/bg/fill/fill-secondary` with a `Color/icon/icon-secondary` icon, a neutral placeholder and not a brand tint.
- Isolated Artwork background, Enabled, has no stroke and its body is the full 375 wide; its Loading twin has the stroke and a `Color/bg/surface/surface` fill.
- On Artwork background the trailing artwork circle is `Color/bg/surface/surface-brand` on a `Color/bg/surface/surface-brand` card, so only the icon is seen.
- In Loading the 280 wide paragraph block is wider than the 267 wide text column beside the trailing artwork.
- First card and Last card are drawn hidden in every Feed template; no example shows them switched on.
