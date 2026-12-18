# Message card

Status: **Reconciled** · Source: Orbit · Figma `232:25055` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A promotional card with a heading, optional paragraph, button and dismiss, and artwork trailing or on top. White, Light and Dark styles, plus a Loading state.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Message card (`2010:306`) |
| Component set | `Message card` (`232:25055`) · 60 variants |
| Expert examples | `2017:1781` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Headline · Headline + paragraph | Headline |
| Sub layout | Variant | Button tertiary · Button pill · Button none | Button pill |
| Style | Variant | White · Light · Dark | Dark |
| Artwork | Variant | Artwork trailing · Artwork top | Artwork trailing |
| State | Variant | Loading · Enabled | Enabled |
| Dismiss button | Boolean | true · false | false |
| Heading text | Text | any | Heading |
| Paragraph text | Text | any | Short supporting copy that explains the offer in two lines. |

## Rules

- **Use it to promote one offer.** A message card carries a heading, an optional paragraph, one optional button and artwork. Several offers go in a Message card - Carousel, not in one card.
- **One action at most.** Sub layout is Button pill, Button tertiary or Button none. There is no variant with two buttons.
- **Button none needs a paragraph.** `Sub layout=Button none` is drawn for `Layout=Headline + paragraph` only. A heading alone always comes with a button.
- **Style sets every colour together.** White, Light and Dark each fix the card fill, the text tokens, the artwork fill and the button fill. Do not mix, for example, Dark text on a Light card.
- **On Dark, use the inverse tokens.** Heading takes `Color/text/text-inverse`, paragraph `Color/text/text-inverse-secondary`, the pill button turns to `Color/bg/surface/surface` and the artwork to `Color/bg/fill/fill-brand` with `Color/icon/icon-brand-on-bg-fill`.
- **Only White has an outline.** White draws a `Border/Width/050` stroke in `Color/border/border`; Light and Dark rely on their fill. No style has a shadow.
- **Artwork is trailing or on top, at fixed sizes.** Trailing artwork is 112 wide and as tall as the card; top artwork is 132 high and as wide as the card. The pink tile with the Bonus gift icon is a placeholder for real artwork.
- **Keep the paragraph to two lines.** The default copy says so, and the heights in *Sizes* assume a one line heading and a two line paragraph.
- **Loading is one neutral skeleton.** Every Loading variant is the White card with `Color/bg/fill/fill-secondary` blocks, whatever its Style. Do not tint a skeleton to match Light or Dark.
- **Dismiss sits in the top trailing corner.** The Dismiss button is a 48 icon Button placed over the corner of the card, switched on with the `Dismiss button` property.

## States

| State or style | What changes |
| --- | --- |
| Enabled · White | Card `Color/bg/surface/surface` with a `Border/Width/050` stroke in `Color/border/border`. Heading `Color/text/text`, paragraph `Color/text/text-secondary`. Artwork `Color/bg/surface/surface-brand`, icon `Color/icon/icon-brand`. Pill button `Color/bg/fill/fill-secondary` |
| Enabled · Light | Card `Color/bg/surface/surface-brand`, no stroke. Artwork `Color/bg/surface/surface-brand-selected`. Text, icon and button as White |
| Enabled · Dark | Card `Color/bg/surface/surface-inverse`, no stroke. Heading `Color/text/text-inverse`, paragraph `Color/text/text-inverse-secondary`. Artwork `Color/bg/fill/fill-brand`, icon `Color/icon/icon-brand-on-bg-fill`. Pill button `Color/bg/surface/surface` with `Color/text/text`; tertiary label `Color/text/text-inverse`, chevron `Color/icon/icon-inverse` |
| Loading | Card as White in every Style. Heading becomes a 160 × 24 block, paragraph a 220 × 16 block (`Border/Radius/100`), button an 80 × 36 block (`Border/Radius/full`), artwork a flat block, all `Color/bg/fill/fill-secondary`. Content gap grows from `Space/100` to `Space/200` |
| Dismiss button on | A 48 × 48 icon Button appears at the top trailing corner of the card |

## Sizes

Every variant is 375 wide. Height depends on Artwork, Layout, Sub layout and State.

| Artwork | Layout | Enabled | Loading |
| --- | --- | --- | --- |
| Artwork trailing | Headline | 148 to 156 | 136 |
| Artwork trailing | Headline + paragraph, with button | 184 to 192 | 160 |
| Artwork trailing | Headline + paragraph, Button none | 136 | 136 |
| Artwork top | Headline | 280 to 288 | 268 |
| Artwork top | Headline + paragraph, with button | 316 to 324 | 292 |
| Artwork top | Headline + paragraph, Button none | 256 to 260 | 248 |

## Tokens

| Part | Token |
| --- | --- |
| Outer padding | `Space/400` |
| Card · shape | `Border/Radius/300` |
| Card · White | `Color/bg/surface/surface` · `Color/border/border` · `Border/Width/050` |
| Card · Light | `Color/bg/surface/surface-brand` |
| Card · Dark | `Color/bg/surface/surface-inverse` |
| Content · padding and gap | `Space/card-padding` · `Space/100` · `Space/200` |
| Heading | `Heading/heading-lg` · `Color/text/text` (White, Light) · `Color/text/text-inverse` (Dark) |
| Paragraph | `Body/body-lg/default` · `Color/text/text-secondary` (White, Light) · `Color/text/text-inverse-secondary` (Dark) |
| Artwork · fill | `Color/bg/surface/surface-brand` (White) · `Color/bg/surface/surface-brand-selected` (Light) · `Color/bg/fill/fill-brand` (Dark) |
| Artwork · icon | `Color/icon/icon-brand` (White, Light) · `Color/icon/icon-brand-on-bg-fill` (Dark) |
| Button · shape and spacing | `Border/border-radius-button-full` · `Space/150` · `Space/250` · `Space/400` |
| Button · fill | `Color/bg/fill/fill-secondary` · `Color/bg/surface/surface` (Button pill on Dark) |
| Button · label | `Heading/heading-sm` · `Color/text/text` · `Color/text/text-inverse` (Button tertiary on Dark) |
| Button tertiary · chevron | `Color/icon/icon` (White, Light) · `Color/icon/icon-inverse` (Dark) |
| Loading skeletons | `Color/bg/fill/fill-secondary` · `Border/Radius/100` · `Border/Radius/full` (pill button) |

## Notes from Figma

- Style: Dark uses `surface-inverse` with `text-inverse`, Light uses `surface-brand`, White uses `surface` with a `border` stroke.
- Artwork is a tinted Snabbit placeholder with the Bonus gift icon. Trailing artwork is 112 wide; top artwork is 132 high.
- Sub layout: Button pill is the Snabbit Button Pill Secondary Small. Button tertiary is described as the Snabbit Button Rect Tertiary Small with a trailing chevron; the instance in the component is Button (Pill, Tertiary, Small) with no fill and no leading padding.
- Loading replaces content with `fill-secondary` skeletons.
- Dismiss button is a Snabbit icon Button with the Cross icon.
- Content padding is `Space/card-padding`.
- White variants are 4 taller than Light and Dark because the `Border/Width/050` stroke is counted in the layout. Button tertiary variants are 4 taller than Button pill.
- With trailing artwork the card is never shorter than 104.
- Loading variants exist for all three Styles but are drawn identically, as the White card.
- The Dismiss button instance is Button (Circle, Tertiary, Medium, Icon only). No example on the page switches it on, and the hidden instance does not expose its icon, so the Cross icon and its colour on Dark are taken from the description, not read from a layer.
- In the Loading variants with trailing artwork the 220 wide paragraph block is wider than its 203 wide container.
