# Notification badge

Status: **Reconciled** · Source: Orbit · Figma `212:13972` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Shows a count or an icon on top of another element, in Brand (Accent), Success (Positive), Warning or Critical (Negative). Small and Medium sizes.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Notification badge (`2010:312`) |
| Component set | `Notification badge` (`212:13972`) · 16 variants |
| Expert examples | `2015:1292` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Label only · Icon only | Label only |
| Style | Variant | Accent · Positive · Warning · Negative | Accent |
| Size | Variant | Medium · Small | Medium |
| Number | Text | any | 2 |
| Icon | Instance swap | any Orbit icon | `21:44946` |

## Rules

- **It sits on top of another element.** The badge shows a count or an icon over the thing it reports on. For a plain new or unread mark with no content, use the Hint badge.
- **Label only carries a count.** Set the count with the Number property. The box is a minimum, so a longer count widens the badge and the height stays fixed.
- **Icon only carries one icon.** Swap it through the Icon property. The icon is 12 at Medium and 10 at Small.
- **Choose the style by meaning.** Accent is Brand, Positive is Success, Warning is Warning and Negative is Critical.
- **Text and icon follow the fill.** The badge is a filled surface, so its content uses the on-fill tokens bound in each style. Warning is the exception: its light fill takes `Color/text/text` and `Color/icon/icon`.
- **Two sizes only.** Medium is 20 with `Body/body-sm/semibold`, Small is 16 with `Body/body-xs/semibold`. Do not scale the badge to other sizes.
- **Always fully round.** Every variant uses `Border/Radius/full`, with no border and no shadow.

## States

| Style | What changes |
| --- | --- |
| Accent | Fill `Color/bg/fill/fill-brand`, number `Color/text/text-inverse`, icon `Color/icon/icon-inverse` |
| Positive | Fill `Color/bg/fill/fill-success`, number `Color/text/text-success-on-bg-fill`, icon `Color/icon/icon-inverse` |
| Warning | Fill `Color/bg/fill/fill-warning`, number `Color/text/text`, icon `Color/icon/icon` |
| Negative | Fill `Color/bg/fill/fill-critical`, number `Color/text/text-critical-on-bg-fill`, icon `Color/icon/icon-inverse` |

## Sizes

| Size | Box | Icon | Side padding, Label only |
| --- | --- | --- | --- |
| Medium | 20 × 20 | 12 | `Space/100` |
| Small | 16 × 16 | 10 | `Space/050` |

The width is a minimum in Label only: 20 at Medium and 16 at Small. A longer count makes the badge wider. Icon only has no padding.

## Tokens

| Part | Token |
| --- | --- |
| Shape | `Border/Radius/full` |
| Padding · Label only | `Space/100` (Medium) · `Space/050` (Small) |
| Accent · fill | `Color/bg/fill/fill-brand` |
| Accent · number | `Color/text/text-inverse` |
| Positive · fill | `Color/bg/fill/fill-success` |
| Positive · number | `Color/text/text-success-on-bg-fill` |
| Warning · fill | `Color/bg/fill/fill-warning` |
| Warning · number | `Color/text/text` |
| Negative · fill | `Color/bg/fill/fill-critical` |
| Negative · number | `Color/text/text-critical-on-bg-fill` |
| Icon | `Color/icon/icon-inverse` (Accent, Positive, Negative) · `Color/icon/icon` (Warning) |
| Number, by size | `Body/body-sm/semibold` (Medium) · `Body/body-xs/semibold` (Small) |

## Notes from Figma

- Style names map to Snabbit roles: Accent is Brand, Negative is Critical, Positive is Success, Warning is Warning.
- Label only shows a count, set with the Number property.
- Icon only takes any Snabbit icon through the Icon swap. The default icon is Heart (Solid).
- Accent, Positive and Negative icons are bound to `Color/icon/icon-inverse`, not to the `-on-bg-fill` icon token of each role. The numbers of Positive and Negative do use the role's `-on-bg-fill` text token.
