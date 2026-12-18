# Tabs

Status: **Reconciled** · Source: Orbit · Figma `262:63283` · Theme: Snabbit Expert · Orbit status: Stable (18 Dec 2026)

Switches between related views at the same level. Two to seven tabs, Fixed or Intrinsic width, with optional icons and badges, and any tab selected.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Tabs (`2010:335`) |
| Component set | `Tabs` (`262:63283`) · 14 variants |
| Expert examples | `2016:2321` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Style | Variant | Underline · Segmented | Underline |
| Width | Variant | Fixed · Intrinsic | Fixed |
| Selected index | Variant | Tab 1 · Tab 2 · Tab 3 · Tab 4 · Tab 5 · Tab 6 · Tab 7 | Tab 1 |
| Tab 3 | Boolean | true · false | false |
| Tab 4 | Boolean | true · false | false |
| Tab 5 | Boolean | true · false | false |
| Tab 6 | Boolean | true · false | false |
| Tab 7 | Boolean | true · false | false |
| Icon | Boolean | true · false | true |
| Subtitle | Boolean | true · false | true |
| Tab1 badge | Boolean | true · false | false |
| Tab2 Badge | Boolean | true · false | false |
| Tab3 badge | Boolean | true · false | false |
| Tab4 badge | Boolean | true · false | false |
| Tab5 badge | Boolean | true · false | false |
| Tab6 badge | Boolean | true · false | false |
| Tab7 badge | Boolean | true · false | false |

The 14 variants are: Underline · Fixed with Tab 1 to Tab 4 selected, Underline · Intrinsic with Tab 1 to Tab 7 selected, and Segmented · Fixed with Tab 1 to Tab 3 selected.

Tab 1 and Tab 2 are always shown. Underline · Fixed has four tab layers, so `Tab 5` to `Tab 7` act on Underline · Intrinsic only. Segmented has three segments, so only `Tab 3` acts on it. `Icon` and the badge booleans act on Underline only. `Subtitle` acts on Segmented only. Labels and subtitles are text layers, not properties.

## Rules

- **Tabs switch between views at the same level.** Use them for two to seven sibling views of one screen. One tab is always selected, named by `Selected index`.
- **Underline is the tab bar, Segmented is the pill control.** `Style=Underline` marks the selected tab with a line. `Style=Segmented` is a grey track with a white selected segment, and holds two or three choices.
- **Fixed shares the width, Intrinsic hugs the label.** In `Width=Fixed` the tabs split 375 equally, for up to four tabs. In `Width=Intrinsic` each tab is as wide as its content plus `Space/400` on each side, for up to seven tabs, and the line runs on to the edge after the last tab.
- **Segmented is Fixed only.** It is drawn at 375 wide with Tab 1 to Tab 3 selected; there is no Intrinsic segmented control and no fourth segment.
- **In Underline only the line shows selection.** The selected tab's 4 high line is `Color/bg/fill/fill-brand`; every other tab's line is `Color/border/border`. Label and icon keep `Color/text/text` and `Color/icon/icon` whether selected or not.
- **In Segmented the segment shows selection.** The selected segment takes `Color/bg/surface/surface` and a `Border/Width/050` outline in `Color/border/border-inverse` on the `Color/bg/fill/fill-secondary` track. The other segments have no fill and no outline.
- **Icons are all or none.** One `Icon` boolean switches the leading icon on every Underline tab. Segments have no icon.
- **A badge belongs to one tab.** `Tab1 badge` to `Tab7 badge` each place a medium *Notification badge* after that tab's label. Segments have no badge.
- **Subtitle is all or none, and Segmented only.** It adds a second line in `Body/body-sm/default`, `Color/text/text-secondary` under every segment label and takes the control from 40 to 56 high.

## States

| State | What changes |
| --- | --- |
| Underline · selected | Highlight line `Color/bg/fill/fill-brand` |
| Underline · not selected | Highlight line `Color/border/border`. Tab background, label and icon do not change |
| Segmented · selected | Segment `Color/bg/surface/surface` with a `Border/Width/050` outline in `Color/border/border-inverse`, radius `Border/Radius/200` |
| Segmented · not selected | No fill, no outline. Label `Color/text/text` and subtitle `Color/text/text-secondary` do not change |

## Sizes

| Width | Box | Drawn for |
| --- | --- | --- |
| Fixed | 375 × 56 | Underline · Segmented |
| Intrinsic | 830 × 56 | Underline |

Segmented hugs its content: 56 high with `Subtitle` on, 40 high with it off.

| Part | Box |
| --- | --- |
| Underline · content | 52 high |
| Underline · highlight line | tab width × 4 |
| Underline · icon | 20 × 20 |
| Underline · badge | 20 × 20 |
| Segmented · segment | 48 high with subtitle, 32 without |

## Tokens

| Part | Token |
| --- | --- |
| Underline · tab background | `Color/bg/surface/surface` |
| Underline · tab content spacing | gap `Space/200` · padding `Space/400` top and bottom · `Space/400` on the sides when Intrinsic, `Space/0` when Fixed |
| Underline · label | `Color/text/text` · `Body/body-lg/medium` |
| Underline · icon | `Color/icon/icon` · `Border/Width/040` |
| Underline · highlight line, selected | `Color/bg/fill/fill-brand` |
| Underline · highlight line, not selected | `Color/border/border` |
| Underline · badge | *Notification badge*, `Layout=Label only, Style=Accent, Size=Medium` · `Color/bg/fill/fill-brand` · `Border/Radius/full` · `Space/100` · number `Body/body-sm/semibold`, `Color/text/text-inverse` |
| Segmented · track | `Color/bg/fill/fill-secondary` · `Border/Radius/300` · `Space/100` |
| Segmented · segment | `Border/Radius/200` · `Space/300` · `Space/200` |
| Segmented · selected segment | `Color/bg/surface/surface` · `Color/border/border-inverse` · `Border/Width/050` (inside) |
| Segmented · label | `Color/text/text` · `Body/body-lg/medium` |
| Segmented · subtitle | `Color/text/text-secondary` · `Body/body-sm/default` |

## Notes from Figma

- Style=Segmented is a pill segmented control: a grey track, with the selected segment white with a 2px border.
- The Subtitle boolean gives two-line segments.
- The Tab 3 boolean shows the third segment.
- Underline · Intrinsic ends with an Extension layer that carries the `Color/border/border` line on to the edge of the 830 wide frame.
- In `Style=Underline, Width=Intrinsic, Selected index=Tab 7` the highlight under Tab 5 is bound to `Color/bg/fill/fill-secondary-selected` instead of `Color/border/border`. No other variant uses that token.
- The Expert examples of Segmented use trip wording that belongs to the Consumer app. The component is the same in both themes.
- No pressed, focused or disabled tab is drawn.
