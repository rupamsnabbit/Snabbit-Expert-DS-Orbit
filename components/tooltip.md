# Tooltip

Status: **Reconciled** · Source: Orbit · Figma `223:22584` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A short dark label that explains an element, with the pointer on any side and an optional dismiss button.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Tooltip (`2010:341`) |
| Component set | `Tooltip` (`223:22584`) · 8 variants |
| Expert examples | `2016:3753` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Simple · Icon button | Simple |
| Sub layout | Variant | Bottom pointer · Top pointer · Left pointer · Right pointer | Bottom pointer |

## Rules

- **Use a tooltip for a short label that explains one element.** It holds a single line of `Body/body-lg/medium`. It has no heading, artwork or action other than the dismiss.
- **Sub layout names the side the pointer is on.** Bottom pointer puts the pointer under the tooltip, so the tooltip sits above the element. Top pointer sits below it, Left pointer to its right and Right pointer to its left.
- **The pointer is centred on its side.** It is 16 × 8 above and below and 8 × 16 at the sides, in the same `Color/bg/surface/surface-inverse` as the container. Do not move it along the edge.
- **Add the icon button when the person has to dismiss it.** Layout Icon button adds a Cross in a 48 × 48 Button (Circle, Tertiary, Medium, Icon only) after the label. Layout Simple has no control.
- **It is always dark.** Container `Color/bg/surface/surface-inverse`, label `Color/text/text-inverse`, Cross `Color/icon/icon-inverse`. There is no light or status variant.
- **It does not block the screen.** It carries `Shadow/mid`, the shadow for non-blocking surfaces. Do not put the `Color/bg/overlay` scrim behind it.
- **The container hugs the label.** It is 48 high with `Border/Radius/200` and `Space/400` padding, and grows only in width.

## States

The tooltip has no interaction states of its own. Colours are the same in all eight variants.

| Value | What changes |
| --- | --- |
| Layout Simple | Container has `Space/400` left and right |
| Layout Icon button | Container has `Space/400` left and none on the right. The 48 × 48 Cross button follows the label and adds 32 to the width |
| Sub layout Bottom pointer · Top pointer | Pointer 16 × 8 below or above the container, centred. Height 56 |
| Sub layout Left pointer · Right pointer | Pointer 8 × 16 before or after the container, centred. Height 48 |

## Sizes

Measured with the default label, "Label". The width follows the label.

| Layout | Sub layout | Box |
| --- | --- | --- |
| Simple | Bottom pointer · Top pointer | 68 × 56 |
| Simple | Left pointer · Right pointer | 76 × 48 |
| Icon button | Bottom pointer · Top pointer | 100 × 56 |
| Icon button | Left pointer · Right pointer | 108 × 48 |

## Tokens

| Part | Token |
| --- | --- |
| Container | `Color/bg/surface/surface-inverse` · `Border/Radius/200` · `Space/400` |
| Pointer | `Color/bg/surface/surface-inverse` |
| Label | `Color/text/text-inverse` · `Body/body-lg/medium` |
| Shadow | `Shadow/mid` |
| Shadow variables | `Elevation/shadow-mid/key-color` · `Elevation/shadow-mid/key-blur` · `Elevation/shadow-mid/key-y` · `Elevation/shadow-mid/ambient-color` · `Elevation/shadow-mid/ambient-blur` · `Elevation/shadow-ambient-y` · `Elevation/shadow-offset-x` · `Elevation/shadow-spread` |
| Dismiss button | `Color/icon/icon-inverse` · `Border/border-radius-button-full` · `Space/350` |

## Notes from Figma

- A dark popover on `surface-inverse` with a `text-inverse` label.
- The description gives the elevation as "Elevations/04dp". The effect style bound on every variant is `Shadow/mid`, applied to the whole tooltip, pointer included.
- `Color/bg/surface/surface` is bound only as the fill of the component set's own frame in Figma. It is not part of the tooltip.
- The label, "Label", is not a component property. Change it by overriding the layer.
- Layout is Simple or Icon button. Icon button adds a Cross dismiss, which is an icon-only Snabbit Button.
- Sub layout sets the pointer side.
