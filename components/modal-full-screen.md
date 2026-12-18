# Modal full screen

Status: **Reconciled** · Source: Orbit · Figma `237:2791` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

The header of a full-screen mobile modal with a close button and title, as a stacked sheet or immersive layout, for iOS X, iOS and Android.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Modal full screen (`2010:308`) |
| Component set | `Modal full screen` (`237:2791`) · 5 variants |
| Expert examples | `2016:3946` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Platform | Variant | iOS X · iOS · Android | iOS X |
| Layout | Variant | Stacked sheet · Immersive | Stacked sheet |
| Title | Text | any | Title |

Android is drawn in the Immersive layout only.

## Rules

- **This is the header only.** The component is the status bar and the header of a full-screen mobile modal. The modal's content goes under it on `Color/bg/surface/surface`.
- **A full-screen modal has no scrim and no shadow.** It covers the screen, so nothing of the page is left to dim. Stacked sheet shows `Color/bg/bg-inverse` behind the sheet instead of `Color/bg/overlay`.
- **Close is always leading, and it is a Cross.** The header is a Button (Circle, Tertiary, icon only, Cross) followed by the title with gap `Space/200`. There is no back arrow and no trailing action.
- **The title is left-aligned.** It is `Heading/heading-lg` in `Color/text/text`, beside the Close button; it is not centred the way a Sheet header title is.
- **Pick Layout by how the modal arrives.** Stacked sheet draws the modal as a sheet over a dark screen: a background sheet at 60% and a foreground sheet with top corners `Border/Radius/200`. Immersive draws the header flat on `surface`, with no sheet edge.
- **Stacked sheet is iOS only.** It is drawn for iOS X and iOS. Android is drawn in Immersive only.
- **The status bar follows the layout.** On Immersive it is `surface` with `Color/text/text` and `Color/icon/icon`. On Stacked sheet it sits on `bg-inverse` with `Color/text/text-inverse` and `Color/icon/icon-inverse`.
- **Platform sets the status bar, not the header.** The header row is `Size/control-lg` high on every platform. The status bar is 44 on iOS X, 20 on iOS and 24 on Android, and the Android frame is 360 wide.

## States

| State | What changes |
| --- | --- |
| Layout · Stacked sheet | Background `Color/bg/bg-inverse`. Status bar has no fill; time `Color/text/text-inverse`, indicators `Color/icon/icon-inverse`. A 10 high background sheet, inset `Space/400` each side, `Color/bg/surface/surface` at 60%, top corners `Border/Radius/200`. Then the foreground sheet: `Color/bg/surface/surface`, top corners `Border/Radius/200`, top padding `Space/200`, holding the header |
| Layout · Immersive | Background and status bar `Color/bg/surface/surface`; time `Color/text/text`, indicators `Color/icon/icon`. The header follows the status bar directly |
| Platform · iOS X | Status bar 44 high, content at the bottom, padding `Space/600` sides and `Space/200` bottom; time 9:41 |
| Platform · iOS | Status bar 20 high, padding `Space/400` sides; time 9:41 |
| Platform · Android | Frame 360 wide. Status bar 24 high, padding `Space/400` sides; time 12:30. Immersive only |
| Button · Pressed | The Close button takes `Color/bg/fill/fill-selected` (state of Button) |

## Sizes

| Platform | Stacked sheet | Immersive |
| --- | --- | --- |
| iOS X | 375 × 110 | 375 × 92 |
| iOS | 375 × 86 | 375 × 68 |
| Android | not drawn | 360 × 72 |

## Tokens

| Part | Token |
| --- | --- |
| Background · Stacked sheet | `Color/bg/bg-inverse` |
| Background · Immersive | `Color/bg/surface/surface` |
| Status bar · Immersive | `Color/bg/surface/surface` · `Color/text/text` · `Color/icon/icon` |
| Status bar · Stacked sheet | `Color/text/text-inverse` · `Color/icon/icon-inverse` |
| Status bar · time | `Body/body-sm/semibold` |
| Status bar · indicators | `Border/Radius/050` · `Border/Radius/100` · `Space/100` |
| Status bar · padding | `Space/0` · `Space/200` · `Space/400` · `Space/600` |
| Sheets (Stacked sheet) | `Color/bg/surface/surface` · `Border/Radius/200` · `Space/200` · `Space/400` |
| Header | `Size/control-lg` · `Space/0` · `Space/200` |
| Close button | `Border/border-radius-button-full` · `Space/350` · `Color/icon/icon` |
| Title | `Heading/heading-lg` · `Color/text/text` |

## Notes from Figma

- The status bar is drawn as a named layer. Light is `surface`, Dark is `bg-inverse`.
- The header is a Snabbit Button Circle Tertiary Icon only (Cross) with a `heading-lg` title.
- Stacked sheet has a background sheet in `surface` at 60% and a foreground sheet with top radius `Border/Radius/200`.
- The Figma description says the dark status bar is `bg-inverse`. In Stacked sheet the status bar layer has no fill of its own; the component's background is `Color/bg/bg-inverse`.
- Platform=Android, Layout=Stacked sheet is not drawn.
