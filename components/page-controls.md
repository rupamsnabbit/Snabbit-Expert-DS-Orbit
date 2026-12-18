# Page controls

Status: **Reconciled** · Source: Orbit · Figma `258:55041` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Dots that show the current page in a carousel or onboarding flow, for 2 to 10 pages, with Enabled, Pressed and Disabled states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Page controls (`2010:313`) |
| Component set | `Page controls` (`258:55041`) · 162 variants |
| Sub-components | `_Page controls elements / Indicator` (`257:48156`) · 4 variants |
| Expert examples | `2016:4830` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | 2 · 3 · 4 · 5 · 6 · 7 · 8 · 9 · 10 | 7 |
| Selected index | Variant | Page 1 · Page 2 · Page 3 · Page 4 · Page 5 · Page 6 · Page 7 · Page 8 · Page 9 · Page 10 Active | Page 1 |
| State | Variant | Enabled · Pressed · Disabled | Enabled |

Layout is the number of pages. Selected index runs from Page 1 up to the Layout count, so each Layout has that many selected positions in each of the three states. The tenth value is spelt `Page 10 Active` in Figma.

Layouts 2 to 5 show one dot per page. Layouts 6 to 10 show five dots and slide the window as the selection moves:

| Selected page | Dots, leading to trailing | Selected dot |
| --- | --- | --- |
| 1, 2 or 3 | 8 · 8 · 8 · 6 · 4 | 1st, 2nd or 3rd |
| any page between | 6 · 8 · 8 · 8 · 6 | 3rd |
| third from last, second from last or last | 4 · 6 · 8 · 8 · 8 | 3rd, 4th or 5th |

### _Page controls elements / Indicator

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Behavior | Variant | On · Off · Overflow mid · Overflow end | On |

## Rules

- **Use it to show the current page of a carousel or an onboarding flow.** It is drawn for 2 to 10 pages. `Layout` is the number of pages and `Selected index` is the current one.
- **Never show more than five dots.** Up to five pages get one dot each. From six pages up the control still shows five dots and moves the window as the selection moves.
- **Smaller dots mean more pages that way.** At the start the row runs 8, 8, 8, 6, 4. In the middle it runs 6, 8, 8, 8, 6 with the selected dot in the centre. At the end it runs 4, 6, 8, 8, 8.
- **The selected dot is always full size and brand.** It is 8 × 8 in `Color/bg/fill/fill-brand`. Every other dot is `Color/border/border-selected`, whatever its size.
- **Pressed belongs to the whole row.** The indicator row takes a `Color/bg/fill/fill-secondary` fill with `Border/Radius/full`. The dots do not change.
- **Disabled keeps the position.** The selected dot moves to `Color/bg/fill/fill-disabled` and the others to `Color/bg/surface/surface-disabled`, so the current page still reads.
- **Keep the spacing.** Dots sit `Space/200` apart in a 24 high row padded `Space/300` on the sides, centred in a 375 × 72 `Color/bg/surface/surface` container with `Space/600` above and below.

## States

| State | What changes |
| --- | --- |
| Enabled | Selected dot `Color/bg/fill/fill-brand`; other dots `Color/border/border-selected`; row has no fill |
| Pressed | Row fill `Color/bg/fill/fill-secondary` with `Border/Radius/full`. Dots as Enabled |
| Disabled | Selected dot `Color/bg/fill/fill-disabled`; other dots `Color/bg/surface/surface-disabled`; row has no fill |

## Sizes

Every Page controls variant is 375 × 72.

| Indicator | Box |
| --- | --- |
| On · Off | 8 × 8 |
| Overflow mid | 6 × 6 |
| Overflow end | 4 × 4 |
| Indicator row | hugs its dots × 24 (90 wide with five dots) |

## Tokens

| Part | Token |
| --- | --- |
| Container | `Color/bg/surface/surface` · `Space/0` · `Space/600` |
| Indicator row · padding and gap | `Space/200` · `Space/300` |
| Indicator row · Pressed | `Color/bg/fill/fill-secondary` · `Border/Radius/full` |
| Indicator · shape | `Border/Radius/full` |
| Indicator · selected | `Color/bg/fill/fill-brand` |
| Indicator · not selected | `Color/border/border-selected` |
| Indicator · selected, Disabled | `Color/bg/fill/fill-disabled` |
| Indicator · not selected, Disabled | `Color/bg/surface/surface-disabled` |

`Color/bg/fill/fill-inverse` is also bound on the `Ellipse 1` layers in the `Layout=6, Selected index=Page 5` variants only. See the notes.

## Notes from Figma

- Page controls and the Indicator set use Snabbit tokens and keep the same variants and properties as the source component.
- The not selected dot is filled with a border token, `Color/border/border-selected`.
- The three `Layout=6, Selected index=Page 5` variants are not built from the Indicator. They hold five plain ellipses, all `Color/bg/fill/fill-inverse` when Enabled or Pressed, so no dot reads as selected; Disabled uses `Color/bg/fill/fill-secondary` with the fourth dot on `Color/bg/fill/fill-disabled`.
- In twelve variants the selected dot has a plain black fill with no token in place of `Color/bg/fill/fill-brand`: Layout 7, 8 and 9 · Page 1 · Enabled; Layout 7 and 8 · Page 1 · Pressed; Layout 5 · Page 5 · Enabled; Layout 4 · Page 1 · Pressed; Layout 3 · Page 2 · Pressed; Layout 9 · Page 2 · Pressed; Layout 10 · Page 4 · Pressed; Layout 8 · Page 8 · Pressed; Layout 9 · Page 9 · Enabled. The first three Expert examples show it.
- Inside the windowed layouts some slots use an Indicator variant resized to another variant's size (an `Off` at 6 × 6, an `Overflow mid` at 4 × 4). The drawn sizes are the ones in the table above.
- No focused state is drawn.
