# File drop

Status: **Reconciled** · Source: Orbit · Figma `143:25344` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A dashed drop zone for uploading files, with Enabled, Hover, Processing, Incomplete and Complete states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ File drop (`2010:298`) |
| Component set | `File drop` (`143:25344`) · 5 variants |
| Expert examples | `2014:2544` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| State | Variant | Enabled · Hover · Processing · Incomplete · Complete | Enabled |

## Rules

- **Use it where files are uploaded by dropping or browsing.** One dashed zone holds the icon, one message, the progress bar and one button.
- **The zone keeps its size.** It is 136 high on every state, with a `Space/400` gutter each side. Content is centred; do not let the zone grow or shrink between states.
- **The dashed ring marks the zone.** It is `Border/Width/050`, dashed 2 on and 8 off, drawn inside the edge at `Border/border-radius-card`. Do not replace it with a solid border.
- **Hover is the only state that changes the zone.** It takes `Color/bg/fill/fill-selected` and a ring in `Color/bg/fill/fill-brand`, and drops the button. Every other state keeps `Color/bg/fill/fill-secondary` and `Color/border/border-secondary`.
- **One button, and its label follows the state.** Browse files on Enabled and Complete, Cancel on Processing, Try again on Incomplete.
- **The button is not a pill.** It is 36 high on `Color/bg/fill/fill-selected` at `Border/border-radius-button`.
- **Progress is determinate and coloured by outcome.** The bar is brand while Processing, caution on Incomplete and success on Complete, on a `Color/bg/fill/fill-selected` track.
- **The message says where the upload is.** Processing shows the percentage in the message; the icon is dropped while it runs.

## States

| State | What changes |
| --- | --- |
| Enabled | Zone `Color/bg/fill/fill-secondary`, ring `Color/border/border-secondary`. Upload File icon in `Color/icon/icon-secondary`. Message `Color/text/text-secondary`. Button: Browse files |
| Hover | Zone `Color/bg/fill/fill-selected`, ring `Color/bg/fill/fill-brand`. Icon `Color/icon/icon`. Message `Color/text/text`. No button |
| Processing | No icon. Message "Uploading 60%" in `Color/text/text`. Bar `Color/bg/fill/fill-brand`. Button: Cancel |
| Incomplete | Warning Triangle in `Color/icon/icon-caution`. Message "Upload incomplete". Bar `Color/bg/fill/fill-caution`. Button: Try again |
| Complete | Simple check in `Color/icon/icon-success`. Message "Upload complete". Bar `Color/bg/fill/fill-success`, full width. Button: Browse files |

## Tokens

| Part | Token |
| --- | --- |
| Container · side padding | `Space/400` |
| Drop zone · radius | `Border/border-radius-card` |
| Drop zone · border weight | `Border/Width/050` |
| Drop zone · padding | `Space/400` |
| Drop zone · gap | `Space/200` |
| Drop zone · fill, all states but Hover | `Color/bg/fill/fill-secondary` |
| Drop zone · border, all states but Hover | `Color/border/border-secondary` |
| Drop zone · fill, Hover | `Color/bg/fill/fill-selected` |
| Drop zone · border, Hover | `Color/bg/fill/fill-brand` |
| Icon · Enabled | `Color/icon/icon-secondary` |
| Icon · Hover | `Color/icon/icon` |
| Icon · Incomplete | `Color/icon/icon-caution` |
| Icon · Complete | `Color/icon/icon-success` |
| Message | `Body/body-lg/default` · `Color/text/text-secondary` (Enabled) · `Color/text/text` (other states) |
| Button (not drawn on Hover) | `Color/bg/fill/fill-selected` · `Border/border-radius-button` · `Space/300` (side padding) |
| Button · label | `Body/body-lg/semibold` · `Color/text/text` |
| Progress track | `Color/bg/fill/fill-selected` · `Border/Radius/100` |
| Progress bar · Processing | `Color/bg/fill/fill-brand` · `Border/Radius/100` |
| Progress bar · Incomplete | `Color/bg/fill/fill-caution` · `Border/Radius/100` |
| Progress bar · Complete | `Color/bg/fill/fill-success` · `Border/Radius/100` |

## Notes from Figma

- Five states on a 136px dashed drop zone at `border-radius-card`.
- Hover takes the brand ring and a selected fill.
- Processing, Incomplete and Complete carry a determinate progress bar in brand, caution and success.
- The button uses `border-radius-button`, not a pill.
- The dash pattern is 2 on, 8 off, with the stroke inside the edge.
- The progress track is 4 high. The bar is drawn at 60% on Processing, 40% on Incomplete and 100% on Complete.
- The button is a frame built inside the set, not an instance of Button. No pressed or disabled look is drawn for it.
- The Hover ring is bound to the fill token `Color/bg/fill/fill-brand`.
- The set has no Disabled or Error state and no file name, size or type limit text.
