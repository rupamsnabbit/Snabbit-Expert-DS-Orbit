# Snackbar

Status: **Reconciled** · Source: Orbit · Figma `223:22696` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Brief one-line feedback shown at the bottom of the screen, with an optional leading icon, progress circle or image and an optional Undo button.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Snackbar (`2010:329`) |
| Component set | `Snackbar` (`223:22696`) · 8 variants |
| Expert examples | `2016:520` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Leading content | Variant | True · False | True |
| Leading content type | Variant | Image · N/A · Progress · Icon | Image |
| Button | Variant | False · True | False |
| Icon | Instance swap | any Orbit icon | `28:4675` |

Every variant is 359 × 56.

## Rules

- **Use a snackbar for brief feedback after an action.** It is one line at the bottom of the screen. A status message that stays in the page is a Banner.
- **Keep the message to one line.** Every variant is 56 high with a single line of `Body/body-xl/default` in `Color/text/text-inverse`.
- **It does not block the screen.** The container is `Color/bg/surface/surface-inverse` with `Shadow/mid`, the shadow for non-blocking surfaces. Do not put the `Color/bg/overlay` scrim behind it.
- **Show at most one piece of leading content.** It is an Icon, a Progress circle or an Image, each 24 × 24. With Leading content False the type is N/A and the text starts at the leading edge.
- **Match the leading content to the message.** The Icon (swappable, default Booking confirmed check, in `Color/icon/icon-inverse`) confirms something done, the Progress circle (Small) shows something still running, the Image shows the thing acted on.
- **A snackbar has at most one action.** It is a Button (Rect, Tertiary, Small) whose label is `Color/text/text-inverse`. Figma draws it as Undo.
- **Do not restyle it for status.** There is one look. It has no success, warning or critical variant.
- **Keep it clear of the screen edges.** The snackbar is drawn 359 wide for a 375 screen, with a `Border/Radius/300` corner on all four sides.

## States

The snackbar has no interaction states of its own. The variants change what is inside the container, not its colours.

| Variant | What changes |
| --- | --- |
| Leading content False · N/A | No leading frame. The text frame starts `Space/200` from the edge, with its own `Space/200` padding |
| Leading content True · Icon | 24 × 24 icon in `Color/icon/icon-inverse` |
| Leading content True · Progress | Progress circle (Small): track `Color/bg/fill/fill-secondary`, indicator `Color/bg/fill/fill-brand` |
| Leading content True · Image | 24 × 24 placeholder in `Color/bg/fill/fill-secondary` with `Border/Radius/100` |
| Button True | Adds the 72 × 36 button in a 48 high box before the trailing `Space/100`. The text frame gives up the width |

## Tokens

| Part | Token |
| --- | --- |
| Container | `Color/bg/surface/surface-inverse` · `Border/Radius/300` · `Shadow/mid` · `Space/100` · `Space/200` |
| Leading content · spacing | `Space/200` · `Space/400` |
| Leading icon | `Color/icon/icon-inverse` |
| Leading image placeholder | `Color/bg/fill/fill-secondary` · `Border/Radius/100` |
| Progress circle | `Color/bg/fill/fill-secondary` (track) · `Color/bg/fill/fill-brand` (indicator) · `Space/100` |
| Text | `Color/text/text-inverse` · `Body/body-xl/default` · `Space/200` · `Space/400` |
| Button | `Border/border-radius-button` · `Space/150` · `Space/250` · `Space/400` |
| Button label | `Color/text/text-inverse` · `Heading/heading-sm` |

## Notes from Figma

- One line of feedback on surface-inverse.
- The description gives the elevation as "Elevations/04dp". The effect style bound on every variant is `Shadow/mid`.
- The container has `Space/200` on the left and `Space/100` on the right. The leading frame and the text frame each add `Space/200` left and right and `Space/400` top and bottom.
- The message, "A thing happened", and the button label, "Undo", are not component properties. Change them by overriding the layers.
- Leading content and Leading content type say the same thing twice: False always pairs with N/A, True with Icon, Progress or Image.
- Leading content is an Icon (swappable, default Booking confirmed check), a Progress circle (Small) or an Image placeholder.
- The optional Undo action is a Button (Rect, Tertiary, Small) with text-inverse.
