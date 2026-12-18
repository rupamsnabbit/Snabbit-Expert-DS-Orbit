# Bottom navigation

Status: **Reconciled** · Source: Orbit · Figma `262:64718` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

The primary app navigation bar at the bottom of the screen with 3 to 5 tabs. Narrow and Wide display, with any tab selected.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Bottom navigation (`2010:287`) |
| Component set | `Bottom navigation` (`262:64718`) · 10 variants |
| Sub-components | `Tab element / Nerrow / Selected` (`257:51195`) · 3 variants<br>`Tab element / Nerrow / Unselected` (`257:51274`) · 3 variants<br>`Tab element / Wide / Selected` (`257:51353`) · 3 variants<br>`Tab element / Wide / Unselected` (`257:51432`) · 3 variants |
| Expert examples | `2015:999` |

"Nerrow" is how Figma spells the two narrow tab sets.

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Display | Variant | Narrow · Wide | Narrow |
| Selected index | Variant | Tab 1 · Tab 2 · Tab 3 · Tab 4 · Tab 5 | Tab 1 |
| 3rd tab | Boolean | true · false | true |
| 4th tab | Boolean | true · false | true |
| 5th tab | Boolean | true · false | true |
| Tab 1 active to Tab 5 active | Instance swap | a `Tab element / Nerrow / Selected` variant | `Badge=none` (`257:51186`) |
| Wide tab 1 active to Wide tab 5 active | Instance swap | a `Tab element / Wide / Selected` variant | `Badge=none` (`257:51288`) |

### Tab element

The four tab element sets share the same properties.

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Badge | Variant | Circle · Dot · none | Circle (Nerrow sets) · none (Wide sets) |
| Icon | Instance swap | any Orbit icon | Heart, Solid (Selected sets) · Heart, Outline (Unselected sets) |
| Text | Text | any | Label |

## Rules

- **Use it for the primary destinations of the app, three to five of them.** Tab 1 and Tab 2 are always there. `3rd tab`, `4th tab` and `5th tab` switch the others on and off.
- **One tab is always selected.** `Selected index` names it. The ten variants are the five positions in each of the two displays.
- **Selected is a neutral pill, not a brand colour.** The selected tab takes a `Color/bg/fill/fill-secondary` fill, the Solid icon and a `Color/text/text` label. Every other tab has no fill, the Outline icon and a `Color/text/text-secondary` label.
- **Pick the display by width.** `Display=Narrow` is the 375 wide phone bar: icon above label, and the tabs share the width equally. `Display=Wide` is the 1024 wide bar: icon beside label, and the bar hugs its tabs and sits in the centre.
- **Every tab has an icon and a label.** The tab element has no icon only and no label only variant. Set both through its `Icon` and `Text` properties.
- **The bar floats above the content on `Shadow/low`.** That is the level Orbit gives to navigation that stays above scrolling content. Keep the `Color/bg/surface/surface` fill, the `Color/border/border` outline and `Border/Radius/full`; do not raise or remove the shadow.
- **Keep the outer padding.** `Space/400` on the sides, `Space/100` above and `Space/200` below hold the bar off the screen edges.
- **Badges come from the tab element.** `Badge=Dot` places a *Hint badge*; `Badge=Circle` places a small *Notification badge* with a number. Both sit on the top trailing corner of the icon and use `Color/bg/fill/fill-brand`. Swap the tab element through `Tab 1 active` to `Tab 5 active` (or the Wide equivalents) to badge the selected tab.

## States

| State | What changes |
| --- | --- |
| Selected | Tab fill `Color/bg/fill/fill-secondary` with `Border/Radius/full`; icon is the Solid variant, filled with `Color/icon/icon`; label `Color/text/text` |
| Unselected | No fill; icon is the Outline variant, stroked with `Color/icon/icon` at `Border/Width/040`; label `Color/text/text-secondary` |
| Badge=Dot | An 8 × 8 *Hint badge* in `Color/bg/fill/fill-brand` on the top trailing corner of the icon |
| Badge=Circle | A 16 high *Notification badge* in `Color/bg/fill/fill-brand`; number in `Body/body-xs/semibold`, `Color/text/text-inverse` |
| Badge=none | Icon and label only |

## Sizes

| Component | Variant | Box |
| --- | --- | --- |
| Bottom navigation | Display=Narrow | 375 × 74 |
| Bottom navigation | Display=Wide | 1024 × 56 |
| Tab element / Nerrow / Selected | all | 75 × 54 |
| Tab element / Nerrow / Unselected | all | 75 × 54 |
| Tab element / Wide / Selected | all | 95 × 36 |
| Tab element / Wide / Unselected | all | 72 × 62 in the set · 95 × 36 inside the bar |
| Tabs container | Display=Narrow | 343 × 62 |
| Tabs container | Display=Wide | hugs its tabs × 44 (515 wide with five tabs) |
| Icon | all | 20 × 20 |
| Badge | Dot | 8 × 8 |
| Badge | Circle | 16 × 16 |

## Tokens

| Part | Token |
| --- | --- |
| Bar · outer frame | padding `Space/100` · `Space/200` · `Space/400` · gap `Space/0` |
| Bar · tabs container | `Color/bg/surface/surface` · `Color/border/border` · `Border/Width/025` · `Border/Radius/full` · `Shadow/low` · padding `Space/100` |
| Bar · gap between tabs | Narrow `Space/050` · Wide `Space/200` |
| Tab · shape | `Border/Radius/full` |
| Tab · selected fill | `Color/bg/fill/fill-secondary` |
| Tab · Narrow spacing | padding `Space/100` · `Space/200` · gap `Space/050` |
| Tab · Wide spacing | padding `Space/200` · `Space/400` · gap `Space/300` |
| Tab · selected icon | Heart, Solid · `Color/icon/icon` (fill) |
| Tab · unselected icon | Heart, Outline · `Color/icon/icon` (stroke) · `Border/Width/040` |
| Tab · selected label | `Color/text/text` · `Body/body-sm/medium` |
| Tab · unselected label | `Color/text/text-secondary` · `Body/body-sm/medium` |
| Badge · Dot | *Hint badge*, `Style=Accent` · `Color/bg/fill/fill-brand` · `Border/Radius/full` |
| Badge · Circle | *Notification badge*, `Layout=Label only, Style=Accent, Size=Small` · `Color/bg/fill/fill-brand` · `Border/Radius/full` · padding `Space/050` |
| Badge · number | `Color/text/text-inverse` · `Body/body-xs/semibold` |

`Shadow/low` resolves through the `Elevation/shadow-low/*` variables.

## Notes from Figma

- All five sets carry the same note: Snabbit tokens, same variants and properties as the source component.
- The bar uses `Badge=none` tab elements by default, although the two Nerrow sets default to `Badge=Circle`.
- `Tab element / Wide / Unselected` is 72 × 62 in its own set with the icon and label off centre. Inside the bar the same element is resized to 95 × 36, which is what the Expert examples show.
- Selection is the only state drawn. There is no pressed, focused or disabled tab.
- The bar itself has no fill. Only the tabs container is filled.
