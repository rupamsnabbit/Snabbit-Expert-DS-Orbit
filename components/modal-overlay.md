# Modal overlay

Status: **Reconciled** · Source: Orbit · Figma `237:2622` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

The scrim placed behind modals to dim the page. Dark or Light, for Mobile (375 × 812) and Web (1440 × 1024).

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Modal overlay (`2010:309`) |
| Component set | `Modal overlay` (`237:2622`) · 4 variants |
| Expert examples | `2017:1971` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Platform | Variant | Mobile · Web | Mobile |
| Scrim | Variant | Dark · Light | Dark |

## Rules

- **Every blocking surface sits on the overlay.** `Shadow/high` surfaces (Modal sheet, Dialog, action sheet) are always paired with the `Color/bg/overlay` scrim. The overlay is never shown on its own.
- **Dark is the scrim.** Scrim=Dark is `Color/bg/overlay`, the token Orbit names for the scrim behind bottom sheets, modals and action sheets. Use it unless a design calls for the light one.
- **Light is a stand-in.** Scrim=Light uses `Color/bg/fill/fill-transparent-selected` because Orbit has no light-scrim token. If a light scrim needs its own value, raise it for review; do not create one.
- **The overlay covers the whole screen.** Platform=Mobile is 375 × 812 and Platform=Web is 1440 × 1024; the scrim is a single flat fill from edge to edge, with no radius, border or shadow.
- **Pick Platform by the surface on top.** Dialog goes on Platform=Web. Modal sheet goes on Platform=Mobile.

## States

| State | What changes |
| --- | --- |
| Scrim · Dark | Fill `Color/bg/overlay` |
| Scrim · Light | Fill `Color/bg/fill/fill-transparent-selected` |
| Platform · Mobile | Box 375 × 812 |
| Platform · Web | Box 1440 × 1024 |

## Sizes

| Platform | Box |
| --- | --- |
| Mobile | 375 × 812 |
| Web | 1440 × 1024 |

## Tokens

| Part | Token |
| --- | --- |
| Scrim · Dark | `Color/bg/overlay` |
| Scrim · Light | `Color/bg/fill/fill-transparent-selected` |

## Notes from Figma

- The scrim sits behind modals.
- Light uses `Color/bg/fill/fill-transparent-selected` because there is no dedicated light-scrim token.
