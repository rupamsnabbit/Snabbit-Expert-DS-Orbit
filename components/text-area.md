# Text area

Status: **Reconciled** · Source: Orbit · Figma `148:26294` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A multi-line text input with optional label, hint and character count. Three sizes, Mobile and Web (Web adds a resize handle), and 14 states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Text area (`2010:337`) |
| Component set | `Text area` (`148:26294`) · 84 variants |
| Expert examples | `2016:2789` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Small · Medium · Large | Small |
| Platform Device | Variant | Mobile · Web | Mobile |
| State | Variant | Enabled · Focus · Active · Active - Typing · Error · Error - Char · Success · Success - Char · Incomplete · Complete · Pressed · Read only · Disabled · Loading | Enabled |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |

## Rules

- **Use it for more than one line.** A single line is a Text field.
- **Pick the size by the box height.** 76 (Small), 88 (Medium) or 100 (Large). There is no XSmall size.
- **Pick the platform, not a look.** `Platform Device=Web` adds a resize grip in the footer. Mobile has none; do not draw a grip on mobile.
- **The footer holds the icons.** Clear, status and loader sit at the bottom trailing corner of the box, under the text, not beside it.
- **On Mobile the footer appears only when it has an icon.** Enabled, Focus, Active, Pressed, Read only and Disabled give the whole box to the text.
- **Show the character count with the Char states.** Error - Char and Success - Char are Error and Success with the label's character count switched on. The count sits at the end of the label row in `Body/body-sm/default`.
- **Show validation with the state.** Error takes a `Color/bg/fill/fill-critical` ring, Success a `Color/bg/fill/fill-success` ring. Do not recolour the label or the hint.
- **The hint stays one size.** It is Input / Hint at `Size=Default` in all three sizes.
- **Keep the 16 gutter.** The component is 375 wide with `Space/400` on each side.

## States

| State | What changes |
| --- | --- |
| Enabled | Fill `Color/bg/fill/fill-secondary`, no ring. Placeholder in `Color/text/text-secondary` |
| Focus | Fill stays `Color/bg/fill/fill-secondary`; a `Border/Width/050` inside ring in `Color/bg/fill/fill-brand`. Placeholder unchanged |
| Active | Fill `Color/bg/surface/surface`; `Border/Width/050` ring in `Color/border/border-inverse`. Still the placeholder |
| Active - Typing | As Active, with the value in `Color/text/text`. The footer shows the Clear cross in `Color/icon/icon-secondary` |
| Error | Fill `Color/bg/surface/surface`; ring `Color/bg/fill/fill-critical`. The footer keeps the Clear cross |
| Error - Char | Error, with the character count shown at the end of the label row in `Color/text/text-secondary` |
| Success | Fill `Color/bg/surface/surface`; ring `Color/bg/fill/fill-success`. Footer Simple check in `Color/icon/icon-success` |
| Success - Char | Success, with the character count shown at the end of the label row |
| Incomplete | Fill `Color/bg/fill/fill-secondary`, no ring. Value in `Color/text/text`; footer Warning Triangle in `Color/icon/icon-caution` |
| Complete | Fill `Color/bg/fill/fill-secondary`, no ring. Value in `Color/text/text`; footer Simple check in `Color/icon/icon-success` |
| Pressed | Fill `Color/bg/fill/fill-selected`, no ring. Placeholder unchanged |
| Read only | Fill `Color/bg/surface/surface`; ring `Color/border/border-secondary`. Value in `Color/text/text`; no footer icon |
| Disabled | Fill `Color/bg/surface/surface-disabled`, no ring. Placeholder in `Color/text/text-disabled`. On Web the resize grip turns `Color/icon/icon-disabled` |
| Loading | Fill `Color/bg/fill/fill-secondary`, no ring. Placeholder in `Color/text/text-secondary`; footer Loader in `Color/icon/icon-secondary` |

On Web every state also shows the resize grip in `Color/icon/icon-secondary`.

## Sizes

| Size | Component (label and hint on) | Box height |
| --- | --- | --- |
| Small | 375 × 124 | 76 |
| Medium | 375 × 138 | 88 |
| Large | 375 × 152 | 100 |

Mobile and Web are drawn at the same sizes.

## Tokens

| Part | Token |
| --- | --- |
| Component · spacing | `Space/400` · `Space/200` · `Space/0` |
| Label | `Color/text/text` · `Space/400` |
| Label · text style by size | Small `Body/body-lg/semibold` · Medium `Body/body-xl/semibold` · Large `Heading/heading-md` |
| Character count | `Color/text/text-secondary` · `Body/body-sm/default` · `Space/100` |
| Box · shape and spacing | `Border/border-radius-card` · `Space/200` · `Space/0` |
| Box · Enabled, Incomplete, Complete, Loading | `Color/bg/fill/fill-secondary` |
| Box · Focus | `Color/bg/fill/fill-secondary` · ring `Color/bg/fill/fill-brand` · `Border/Width/050` |
| Box · Active, Active - Typing | `Color/bg/surface/surface` · ring `Color/border/border-inverse` · `Border/Width/050` |
| Box · Error, Error - Char | `Color/bg/surface/surface` · ring `Color/bg/fill/fill-critical` · `Border/Width/050` |
| Box · Success | `Color/bg/surface/surface` · ring `Color/bg/fill/fill-success` · `Border/Width/050` |
| Box · Pressed | `Color/bg/fill/fill-selected` |
| Box · Read only | `Color/bg/surface/surface` · ring `Color/border/border-secondary` · `Border/Width/050` |
| Box · Disabled | `Color/bg/surface/surface-disabled` |
| Value · placeholder | `Color/text/text-secondary` |
| Value · entered text | `Color/text/text` |
| Value · Disabled | `Color/text/text-disabled` |
| Value · text style by size | Small `Body/body-lg/default` · Medium and Large `Body/body-xl/medium` |
| Footer icon · Active - Typing, Error, Loading | `Color/icon/icon-secondary` |
| Footer icon · Success, Complete | `Color/icon/icon-success` |
| Footer icon · Incomplete | `Color/icon/icon-caution` |
| Resize grip (Web) | `Color/icon/icon-secondary` · `Border/Width/050` |
| Hint | `Color/text/text-secondary` · `Body/body-lg/default` · `Space/100` |
| Resize grip (Web) · Disabled | `Color/icon/icon-disabled` |

## Notes from Figma

- The variants are Size (3) by Platform Device (2) by State (14).
- Error - Char and Success - Char are Error and Success with the label character count switched on.
- Web adds a resize grip in the footer.
- Mobile has no resize grip, so the footer hides on states with no status icon.
- Box heights are 76, 88 and 100.
- The footer icon layer is named Status in every state, including the Clear cross on Active - Typing and Error.
- The character count reads 0/100 beside a filled value in both Char states. It is a fixed text.
- The Focus, Error and Success rings are bound to fill tokens (`Color/bg/fill/fill-brand`, `Color/bg/fill/fill-critical`, `Color/bg/fill/fill-success`), not to border tokens.
- Footer icons and the grip are 16 (Small), 20 (Medium) and 24 (Large).
- The box is its own frame here, not an Input / Field instance. Label and hint are the shared parts.
