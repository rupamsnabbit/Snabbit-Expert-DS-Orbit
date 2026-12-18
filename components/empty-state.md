# Empty state

Status: **Reconciled** · Source: Orbit · Figma `224:22699` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Fills an area that has nothing to show yet, with artwork, a headline, an optional paragraph and an optional button. Classes: First time use, Progress, Success, Warning, Failure and Custom.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Empty state (`2010:296`) |
| Component set | `Empty state` (`224:22699`) · 6 variants |
| Expert examples | `2014:1986` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Class | Variant | First time use · Progress · Success · Warning · Failure · Custom | First time use |
| Headline | Text | any text | Single line headline |
| Paragraph text | Text | any text | two lines of Latin placeholder text |
| Paragraph | Boolean | true · false | true |
| Button | Boolean | true · false | true |

## Rules

- **Use it for an area with nothing to show yet.** The empty state fills the space where content will be: a list before its first item, a result that is still loading, an action that finished or failed.
- **Class picks the artwork, not the layout.** First time use, Success, Warning, Failure and Custom share one layout; only the 64 artwork and its icon token change. Do not recolour the artwork outside its class.
- **Progress stands alone.** `Class=Progress` draws the Progress circle (X large) and a headline only. Its Paragraph and Button layers are hidden in the variant and the boolean properties do not bring them back.
- **Headline is one line.** The property is named for a single line headline in `Heading/heading-lg`. What needs more words goes in the paragraph.
- **Paragraph and Button are optional.** Switch them off with the `Paragraph` and `Button` properties rather than leaving default text in place.
- **One action, and it is quiet.** The only action is a Button (Pill, Secondary, Small) on `Color/bg/fill/fill-secondary`. The empty state has no primary button and no second button.
- **Everything is centred in a 375 wide box with `Space/800` padding.** Artwork, headline, paragraph and button stack in that order, each with its own bottom padding token. Do not re-space them by hand.
- **Status colour comes from the icon tokens.** Success uses `Color/icon/icon-success`, Warning `Color/icon/icon-warning`, Failure `Color/icon/icon-critical`. The text stays `Color/text/text` and `Color/text/text-secondary` in every class.

## States

Class is the only axis. The component has no pressed, disabled or loading variants of its own; the Button inside it carries the Button states.

| Class | What changes |
| --- | --- |
| First time use | Artwork Question (Solid, 64) in `Color/icon/icon` |
| Progress | Artwork is Progress circle (X large, 64): track `Color/bg/fill/fill-secondary`, a quarter indicator in `Color/bg/fill/fill-brand`. Paragraph and Button hidden; box 375 × 180 |
| Success | Artwork in `Color/icon/icon-success` |
| Warning | Artwork in `Color/icon/icon-warning` |
| Failure | Artwork in `Color/icon/icon-critical` |
| Custom | Artwork Bonus gift in `Color/icon/icon-brand`; swap it for the artwork the screen needs |

## Sizes

| Class | Box |
| --- | --- |
| First time use · Success · Warning · Failure · Custom | 375 × 276 |
| Progress | 375 × 180 |

## Tokens

| Part | Token |
| --- | --- |
| Container · padding | `Space/800` |
| Artwork · bottom padding | `Space/400` |
| Artwork · First time use | `Color/icon/icon` |
| Artwork · Success | `Color/icon/icon-success` |
| Artwork · Warning | `Color/icon/icon-warning` |
| Artwork · Failure | `Color/icon/icon-critical` |
| Artwork · Custom | `Color/icon/icon-brand` |
| Artwork · Progress circle | `Color/bg/fill/fill-brand` (indicator) · `Color/bg/fill/fill-secondary` (track) · `Space/100` |
| Headline | `Heading/heading-lg` · `Color/text/text` · `Space/300` (bottom padding) |
| Paragraph | `Body/body-xl/default` · `Color/text/text-secondary` · `Space/300` (bottom padding) |
| Button slot · padding | `Space/150` |
| Button | `Color/bg/fill/fill-secondary` · `Border/border-radius-button-full` · `Space/250` · `Space/400` |
| Button · label | `Heading/heading-sm` · `Color/text/text` |

## Notes from Figma

- Class sets the artwork: First time use (Question), Progress (Progress circle, X large), Success, Warning, Failure, Custom (Bonus gift).
- The action is a Button (Pill, Secondary, Small).
- Paragraph and Button are switched on and off with the boolean properties.
- The Progress class has no Button tokens bound in Figma. Its Paragraph and Button layers are hidden inside the variant, so the `Paragraph` and `Button` properties have no effect there.
- The default value of `Paragraph text` is Latin placeholder text. Replace it in every use.
- The Progress circle is drawn at a fixed quarter. Figma does not say whether it is determinate or spinning; the example headline is "Loading...".
