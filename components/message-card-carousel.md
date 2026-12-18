# Message card - Carousel

Status: **Reconciled** · Source: Orbit · Figma `232:25194` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A horizontal row of Message cards for scrolling through promotions, with artwork trailing or on top.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Message card - Carousel (`2010:307`) |
| Component set | `Message card - Carousel` (`232:25194`) · 2 variants |
| Expert examples | `2014:5041` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Artwork | Variant | Artwork trailing · Artwork top | Artwork trailing |

## Rules

- **Use it when there is more than one promotion.** The carousel is a horizontal row of Message cards that the expert scrolls sideways. A single promotion is a Message card.
- **Every card is the same Message card layout.** All cards are `Layout=Headline + paragraph` with `Sub layout=Button pill`, so the row keeps one rhythm. Do not mix cards with and without a button or paragraph.
- **One artwork position per row.** `Artwork` is set once for the whole carousel: every card is Artwork trailing or every card is Artwork top.
- **Styles may alternate.** The row is drawn mixing White, Dark and Light cards. Style is the only thing that varies from card to card.
- **Cards are 343 wide so the next one shows.** In a 375 wide screen the row has `Space/200` at each end and each card carries `Space/200` at its sides, which leaves the edge of the next card in view.
- **The row sits on `Color/bg/surface/surface` and clips its content.** It has no shadow, no border and no page indicator of its own.
- **Card rules still apply.** Colours, artwork sizes and the two line paragraph come from Message card. Change them there, not in the carousel.

## States

The carousel has one look per `Artwork` value and no states of its own. Its cards are Message cards in `State=Enabled`.

| Artwork | What changes |
| --- | --- |
| Artwork trailing | Each card has 112 wide artwork at its trailing side; the row is 204 high |
| Artwork top | Each card has 132 high artwork above its content; the row is 320 high |

## Sizes

| Artwork | Box |
| --- | --- |
| Artwork trailing | 1388 × 204 |
| Artwork top | 1388 × 320 |

## Tokens

The carousel is built from Message card instances, so its tokens are the Message card tokens.

| Part | Token |
| --- | --- |
| Card · shape | `Border/Radius/300` |
| Card · fills | `Color/bg/surface/surface` · `Color/bg/surface/surface-brand` · `Color/bg/surface/surface-inverse` |
| Card · border | `Color/border/border` · `Border/Width/050` |
| Content · padding and gap | `Space/card-padding` · `Space/100` · `Space/200` |
| Heading | `Heading/heading-lg` · `Color/text/text` · `Color/text/text-inverse` |
| Paragraph | `Body/body-lg/default` · `Color/text/text-secondary` · `Color/text/text-inverse-secondary` |
| Artwork | `Color/bg/surface/surface-brand` · `Color/bg/surface/surface-brand-selected` · `Color/bg/fill/fill-brand` · `Color/icon/icon-brand` · `Color/icon/icon-brand-on-bg-fill` |
| Button | `Border/border-radius-button-full` · `Color/bg/fill/fill-secondary` · `Heading/heading-sm` · `Space/150` · `Space/250` · `Space/400` |

## Notes from Figma

- A horizontal row of Snabbit Message card instances, each set to Headline + paragraph with Button pill.
- The row mixes White, Dark and Light card styles.
- Artwork is trailing or on top.
- The masters hold four cards in the order White, Dark, Light, White and are 1388 wide, the full length of the row. Scrolling is not drawn.
- Inside the carousel each Message card has `Space/200` side padding in place of its own `Space/400`, which makes the card 343 wide.
- White cards are 4 taller than Dark and Light cards in the same row, so the cards do not share a bottom edge.
