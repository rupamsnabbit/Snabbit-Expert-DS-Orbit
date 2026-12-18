# Banner

Status: **Reconciled** · Source: Orbit · Figma `224:23865` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

An inline message that communicates brand, success, warning or critical status. It has an optional heading and paragraph, badge or icon artwork, and an icon or text button. Low and High hierarchy.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Banner (`2010:286`) |
| Component set | `Banner` (`224:23865`) · 72 variants |
| Expert examples | `2014:546` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Hierarchy | Variant | Low · High | Low |
| Layout | Variant | Simple · Icon button · Text button | Simple |
| Artwork | Variant | Badge · Icon · None | Badge |
| Style | Variant | Accent · Positive · Warning · Negative | Accent |
| Heading | Boolean | true · false | true |
| Paragraph | Boolean | true · false | true |
| Heading text | Text | any | Headline text |
| Paragraph text | Text | any | Paragraph text |

Every variant is drawn at 375 × 104: a 343 × 72 container inside `Space/400` padding. The container hugs its text, so it grows when the text wraps and shrinks when the heading or paragraph is turned off.

## Rules

- **Use a banner for a status message that sits in the page.** It is inline content with a `Border/Radius/300` container and no shadow. A message across the top of the screen is a System banner, and brief feedback after an action is a Snackbar.
- **Style names the status, not a colour.** Accent is brand, Positive is success, Warning is warning and Negative is critical. Each Style also brings its own artwork icon: Info, Booking confirmed check, Warning Triangle and Payment failed – Exclamation.
- **Low is the default hierarchy.** Low puts `Color/text/text` on the status surface. High puts the matching on-bg-fill text and icons on the status fill.
- **Warning keeps `Color/text/text` and `Color/icon/icon` in both hierarchies.** There is no on-bg-fill pair for Warning. Do not put light text on the warning fill.
- **A banner has at most one action.** Layout is Simple, Icon button or Text button. The icon button is the Cross that dismisses the banner. The text button is one Button (Pill, Secondary, Small).
- **Choose the artwork by weight.** Badge is the 40 px icon, Icon is the 24 px icon, None has no artwork and the text starts `Space/400` from the edge.
- **Heading and paragraph are both optional.** The heading is `Body/body-xl/semibold` and the paragraph `Body/body-xl/default`, `Space/100` apart, in the same colour.
- **The button takes the banner's text colour.** Its fill is `Color/bg/fill/fill` on Low and `Color/bg/fill/fill-transparent-selected` on High. Do not give it a brand fill.
- **Keep the `Space/400` margin around it.** The component's outer frame is 375 wide on `Color/bg/surface/surface` with `Space/400` padding, so the container is 343 wide on a phone.

## States

The banner has no interaction states of its own. Hierarchy and Style set every colour.

| Hierarchy · Style | Container | Heading, paragraph, button label | Artwork icon | Cross |
| --- | --- | --- | --- | --- |
| Low · Accent | `Color/bg/surface/surface-brand` | `Color/text/text` | `Color/icon/icon-brand` | `Color/icon/icon` |
| Low · Positive | `Color/bg/surface/surface-success` | `Color/text/text` | `Color/icon/icon-success` | `Color/icon/icon` |
| Low · Warning | `Color/bg/surface/surface-warning` | `Color/text/text` | `Color/icon/icon` | `Color/icon/icon` |
| Low · Negative | `Color/bg/surface/surface-critical` | `Color/text/text` | `Color/icon/icon-critical` | `Color/icon/icon` |
| High · Accent | `Color/bg/fill/fill-brand` | `Color/text/text-brand-on-bg-fill` | `Color/icon/icon-brand-on-bg-fill` | `Color/icon/icon-brand-on-bg-fill` |
| High · Positive | `Color/bg/fill/fill-success` | `Color/text/text-success-on-bg-fill` | `Color/icon/icon-success-on-bg-fill` | `Color/icon/icon-success-on-bg-fill` |
| High · Warning | `Color/bg/fill/fill-warning` | `Color/text/text` | `Color/icon/icon` | `Color/icon/icon` |
| High · Negative | `Color/bg/fill/fill-critical` | `Color/text/text-critical-on-bg-fill` | `Color/icon/icon-critical-on-bg-fill` | `Color/icon/icon-critical-on-bg-fill` |

The text button's fill is `Color/bg/fill/fill` on Low and `Color/bg/fill/fill-transparent-selected` on High.

## Tokens

| Part | Token |
| --- | --- |
| Outer frame | `Color/bg/surface/surface` · padding `Space/400` |
| Banner container · shape | `Border/Radius/300` · padding `Space/400` |
| Banner container · Low | Accent `Color/bg/surface/surface-brand` · Positive `Color/bg/surface/surface-success` · Warning `Color/bg/surface/surface-warning` · Negative `Color/bg/surface/surface-critical` |
| Banner container · High | Accent `Color/bg/fill/fill-brand` · Positive `Color/bg/fill/fill-success` · Warning `Color/bg/fill/fill-warning` · Negative `Color/bg/fill/fill-critical` |
| Heading and paragraph · Low | `Color/text/text` |
| Heading and paragraph · High | Accent `Color/text/text-brand-on-bg-fill` · Positive `Color/text/text-success-on-bg-fill` · Warning `Color/text/text` · Negative `Color/text/text-critical-on-bg-fill` |
| Artwork icon · Low | Accent `Color/icon/icon-brand` · Positive `Color/icon/icon-success` · Warning `Color/icon/icon` · Negative `Color/icon/icon-critical` |
| Cross · Low | `Color/icon/icon` |
| Artwork icon and Cross · High | Accent `Color/icon/icon-brand-on-bg-fill` · Positive `Color/icon/icon-success-on-bg-fill` · Warning `Color/icon/icon` · Negative `Color/icon/icon-critical-on-bg-fill` |
| Heading text | `Body/body-xl/semibold` |
| Paragraph text | `Body/body-xl/default` |
| Text frame | gap `Space/100` · padding `Space/400` top and bottom · `Space/400` left when Artwork is None · `Space/200` right when there is a button |
| Artwork frame | padding `Space/400` |
| Button · fill | Low `Color/bg/fill/fill` · High `Color/bg/fill/fill-transparent-selected` |
| Button · label | `Heading/heading-sm` · same colour as the banner text |
| Button · shape | `Border/border-radius-button-full` · padding `Space/150` · `Space/250` · `Space/350` · `Space/400` |

## Notes from Figma

- Low hierarchy is a status surface with `text/text`. High hierarchy is a status fill with the matching on-bg-fill text and icons.
- Warning uses `text/text` and `icon/icon` in both hierarchies (Figma cites GAP-07).
- Style maps to status: Accent is Brand, Positive is Success, Warning is Warning, Negative is Critical.
- Artwork is a Badge (40 px icon), an Icon (24 px) or None.
- Layout is Simple, Icon button (Cross, 20 px, in a Button: Circle, Tertiary, Medium, Icon only, 48 × 48) or Text button (Button: Pill, Secondary, Small, 36 high inside a 48 high box).
- The artwork frame is 72 × 72 for Badge and 56 × 56 for Icon, both with `Space/400` padding.
- The container has `Space/400` on the right for Simple and Text button, and none for Icon button, where the 48 × 48 button reaches the edge.
- The text button's label, "Label", is not a component property. Change it by overriding the nested Button.
