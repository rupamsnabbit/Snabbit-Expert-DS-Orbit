# System banner

Status: **Reconciled** · Source: Orbit · Figma `225:24010` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A full-width, high-priority status message on a Brand, Success, Warning or Critical fill, with optional icon and dismiss button. Android, iOS, iOS X and Web.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ System banner (`2010:334`) |
| Component set | `System banner` (`225:24010`) · 64 variants |
| Expert examples | `2016:2047` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Device | Variant | Android · iOS · iOS X · Web | Android |
| Layout | Variant | Simple · Icon button | Simple |
| Artwork | Variant | Artwork none · Artwork icon | Artwork none |
| Style | Variant | Accent · Positive · Warning · Negative | Accent |
| Text | Text | any text | Message here |

## Rules

- **Use it for a high-priority message about the whole app.** It runs the full width of the screen at the very top. A message that belongs to one part of a page is a Banner.
- **It is always a status fill.** There is no low hierarchy. Accent is `fill-brand`, Positive `fill-success`, Warning `fill-warning` and Negative `fill-critical`, with the matching on-bg-fill text and icons.
- **Warning keeps `Color/text/text` and `Color/icon/icon`.** There is no on-bg-fill pair for Warning.
- **The fill runs under the status bar.** On Android, iOS and iOS X the banner includes the status bar, and its time and indicators take the same text and icon tokens as the message.
- **Pick the Device for the platform.** Android is 360 wide with a 24 status bar, iOS 375 with 20, iOS X 375 with 44. Web is 1024 wide with no status bar.
- **The message is one line in `Body/body-lg/medium`.** The message row is 48 high on every device.
- **It is full bleed.** No radius, no margin, no border and no shadow on any variant.
- **The icon button means a different thing on each platform.** On mobile it is a chevron, which opens the matter the banner is about. On Web it is a Cross, which dismisses the banner. No mobile variant has a dismiss.
- **The artwork icon follows the Style.** Info for Accent, Booking confirmed check for Positive, Warning Triangle for Warning and Payment failed – Exclamation for Negative, 20 px on mobile and 24 px on Web.

## States

The banner has no interaction states of its own. Style sets every colour.

| Style | Fill | Message and time | Artwork icon, indicators, icon button |
| --- | --- | --- | --- |
| Accent | `Color/bg/fill/fill-brand` | `Color/text/text-brand-on-bg-fill` | `Color/icon/icon-brand-on-bg-fill` |
| Positive | `Color/bg/fill/fill-success` | `Color/text/text-success-on-bg-fill` | `Color/icon/icon-success-on-bg-fill` |
| Warning | `Color/bg/fill/fill-warning` | `Color/text/text` | `Color/icon/icon` |
| Negative | `Color/bg/fill/fill-critical` | `Color/text/text-critical-on-bg-fill` | `Color/icon/icon-critical-on-bg-fill` |

## Sizes

| Device | Box |
| --- | --- |
| Android | 360 × 72: status bar 24, message row 48 |
| iOS | 375 × 68: status bar 20, message row 48 |
| iOS X | 375 × 92: status bar 44, message row 48 |
| Web | 1024 × 48: message row only |

## Tokens

| Part | Token |
| --- | --- |
| Layout | `Space/100` · `Space/200` · `Space/400` · `Space/600` · `Space/1200` · `Space/1600` |
| Text | `Body/body-lg/medium` |
| Status bar time (Android, iOS, iOS X) | `Body/body-sm/semibold` |
| Status bar indicators (Android, iOS, iOS X) | `Border/Radius/050` · gap `Space/100` |
| Status bar padding | Android and iOS `Space/200` left and right · iOS X `Space/600` left and right, `Space/200` bottom |
| Message row · mobile | artwork frame and action frame 64 × 48 each · text `Space/400` top and bottom, and `Space/400` on a side with no artwork or button |
| Message row · Web | `Space/1600` left · `Space/1200` right when Layout is Simple · text `Space/400` from the artwork |
| Icon button | `Border/border-radius-button-full` · `Space/350` |
| Accent · fill | `Color/bg/fill/fill-brand` |
| Accent · text and icons | `Color/text/text-brand-on-bg-fill` · `Color/icon/icon-brand-on-bg-fill` |
| Positive · fill | `Color/bg/fill/fill-success` |
| Positive · text and icons | `Color/text/text-success-on-bg-fill` · `Color/icon/icon-success-on-bg-fill` |
| Warning · fill | `Color/bg/fill/fill-warning` |
| Warning · text and icons | `Color/text/text` · `Color/icon/icon` |
| Negative · fill | `Color/bg/fill/fill-critical` |
| Negative · text and icons | `Color/text/text-critical-on-bg-fill` · `Color/icon/icon-critical-on-bg-fill` |

## Notes from Figma

- A high-priority, full-bleed status message on the status fill, with the matching on-bg-fill text and icons.
- Warning uses text and icon (GAP-07).
- Device widths are Android 360, iOS 375, iOS X 375 and Web 1024. The description mentions a drawn status bar for iOS X only, but Android and iOS variants have one too (time and three indicator blocks; iOS adds a signal block and centres the time).
- Status bar times are placeholders: 12:30 on Android, 9:41 PM on iOS and 9:41 on iOS X.
- Layout Icon button shows a Chevron right on mobile and a Cross dismiss on Web. Both are 20 px icons in a Button (Circle, Tertiary, Medium, Icon only, 48 × 48).
- Style maps to the fill: Accent to Brand, Positive to Success, Warning to Warning, Negative to Critical.
