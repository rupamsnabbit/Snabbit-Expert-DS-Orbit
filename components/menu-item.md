# Menu item

Status: **Reconciled** · Source: Orbit · Figma `261:65153` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A single row inside a Menu: an option, header, search, paragraph or divider, with optional checkbox, switch, leading and trailing icons and a trailing label. Four sizes.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Menu item (`2010:305`) |
| Component set | `Menu item` (`261:65153`) · 76 variants |
| Sub-components | `Item / Large / Controls / Group` (`257:50634`) · 2 variants<br>`Item / Medium / Controls / Expanded` (`257:50664`) · 2 variants<br>`Menu item control / …` · 25 components (`257:50674` to `257:51097`): Checkbox (Unchecked · Indeterminate · Checked), Switch (On · Off), Group and Drag, across XSmall, Small, Medium and Large |
| Expert examples | `2017:1323` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Class | Variant | Option · Header · Search · Paragraph · Divider | Option |
| Size | Variant | Large · Medium · Small · XSmall | Large |
| Layout | Variant | Standard · Chevron · Grabber · None | Standard |
| State | Variant | Enabled · Disabled · Active · Focus · Hover | Enabled |
| Checkbox | Boolean | true · false | false |
| Switch | Boolean | true · false | false |
| Icon leading | Boolean | true · false | false |
| Icon trailing | Boolean | true · false | false |
| Label trailing | Boolean | true · false | false |
| Check behavior large | Instance swap | a Menu item control | Large / Checkbox / Unchecked (`257:51032`) |
| Check behavior medium | Instance swap | a Menu item control | Medium / Checkbox/Unchecked (`257:50943`) |
| Check behavior small | Instance swap | a Menu item control | Small / Checkbox / Unchecked (`257:50788`) |
| Checkbox behavior xsmall | Instance swap | a Menu item control | XSmall / Checkbox / Unchecked (`257:50674`) |
| Switch behavior | Instance swap | a Menu item control | Large / Switch/On (`257:51081`) |
| Switch behavior medium | Instance swap | a Menu item control | Medium / Switch / On (`257:50911`) |
| Switch behavior small | Instance swap | a Menu item control | Small / Switch / On (`257:50839`) |
| Switch behavior xsmall | Instance swap | a Menu item control | XSmall / Switch / Off (`257:50736`) |

Option is drawn in Standard, Chevron and Grabber layouts with all five states at every size. Header, Search, Paragraph and Divider are drawn with `Layout=None` and `State=Enabled` only.

### Item / Large / Controls / Group and Item / Medium / Controls / Expanded

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Expanded | Variant | False · True | False |

## Rules

- **A menu item lives inside a Menu.** It is the row a Menu is built from. A row in a screen list is *List item: core* or *List item: control*.
- **Pick the class by the row's job.** Option is the only class that can be chosen. Header titles a group, Search filters the list, Paragraph explains, Divider separates.
- **Only an Option has states.** Option is drawn Enabled, Disabled, Active, Focus and Hover. Header, Search, Paragraph and Divider are drawn Enabled with `Layout=None` only.
- **Use one size across a menu.** Large, Medium, Small or XSmall sets the row height, the text style and the icon size together (24, 20, 16, 12).
- **The checkbox leads, the switch trails.** Checkbox is a layer of the Standard and Chevron layouts, at the leading edge. Switch is a layer of the Grabber layout, at the trailing edge.
- **Controls are Menu item controls.** The checkbox, switch, group chevron and drag handle are the *Menu item control* parts for the row's size, swapped through the behavior properties. Do not place a full size Check or Switch in a menu row.
- **Chevron means the option opens a group.** The trailing chevron is the Group control. At Large and Medium it has `Expanded=False` (chevron right) and `Expanded=True` (chevron down).
- **Hover is a fill, Focus and Active are outlines.** Hover fills the row with `Color/bg/fill/fill-secondary`. Focus draws a `Border/border-width-focus` inside outline in `Color/border/border-focus`, and Active the same outline in `Color/border/border-inverse`.
- **Disabled changes the label only.** The label takes `Color/text/text-disabled`. The chevron and grabber keep `Color/icon/icon`.
- **Header and Paragraph are secondary text.** Both use `Color/text/text-secondary` and have no fill, so they read as part of the menu surface and not as options.

## States

| State | What changes |
| --- | --- |
| Enabled | Row `Color/bg/surface/surface`, label `Color/text/text` |
| Hover | Row `Color/bg/fill/fill-secondary` |
| Focus | No row fill. Inside outline `Border/border-width-focus` in `Color/border/border-focus` |
| Active | No row fill. Inside outline `Border/border-width-focus` in `Color/border/border-inverse` |
| Disabled | No row fill. Label `Color/text/text-disabled` |
| Checkbox Unchecked | Box `Color/bg/surface/surface` with a `Border/Width/050` outline in `Color/border/border-selected` |
| Checkbox Checked | Box `Color/bg/fill/fill-brand`, check `Color/icon/icon-inverse` |
| Checkbox Indeterminate | Box `Color/bg/fill/fill-brand`, minus `Color/icon/icon-brand-on-bg-fill` |
| Switch On | Bar `Color/bg/surface/surface-brand`, knob `Color/bg/fill/fill-brand` at the trailing end |
| Switch Off | Bar `Color/bg/fill/fill-secondary` with an outline in `Color/border/border-selected`, knob `Color/bg/surface/surface` at the leading end |
| Expanded False · True | Group chevron points right · down |

## Sizes

Every variant is 420 wide. Height depends on Class, Layout and Size.

| Class · Layout | Large | Medium | Small | XSmall |
| --- | --- | --- | --- | --- |
| Option · Standard | 46 | 42 | 32 | 24 |
| Option · Chevron or Grabber | 56 | 48 | 36 | 28 |
| Header | 46 | 42 | 34 | 32 |
| Search | 88 | 80 | 68 | 60 |
| Paragraph | 52 | 44 | 26 | 26 |
| Divider | 32 | 24 | 20 | 20 |

Menu item controls are 56 high for Large, 48 for Medium, 36 for Small and 28 for XSmall.

## Tokens

| Part | Token |
| --- | --- |
| Row · fill, Enabled | `Color/bg/surface/surface` |
| Row · fill, Hover | `Color/bg/fill/fill-secondary` |
| Row · outline, Focus | `Color/border/border-focus` · `Border/border-width-focus` |
| Row · outline, Active | `Color/border/border-inverse` · `Border/border-width-focus` |
| Row · padding and gap | `Space/0` · `Space/250` · `Space/300` · `Space/400` |
| Option label | `Color/text/text` · `Color/text/text-disabled` (Disabled) |
| Option label, by size | `Body/body-xl/default` (Large, Medium) · `Body/body-lg/default` (Small) · `Body/body-sm/default` (XSmall) |
| Header label | `Color/text/text-secondary` · `Body/body-xl/medium` (Large, Medium, Small) · `Body/body-sm/medium` (XSmall) |
| Paragraph text | `Color/text/text-secondary` · `Body/body-xl/default` (Large) · `Body/body-lg/default` (Medium) · `Body/body-sm/default` (Small, XSmall) |
| Text frame · padding | `Space/100` · `Space/200` · `Space/300` · `Space/350` · `Space/600` |
| Search · field | `Color/bg/fill/fill-secondary` · `Border/border-radius-card` (`Border/Radius/200` at XSmall) · `Space/200` |
| Search · value | `Color/text/text-secondary` · `Body/body-xl/medium` (Large, Medium) · `Body/body-lg/default` (Small) · `Body/body-sm/default` (XSmall) |
| Search · icon | `Color/icon/icon` |
| Divider line | `Border/Width/025` |
| Chevron | `Color/icon/icon` · `Border/Width/040` |
| Grabber bars | `Color/icon/icon` · `Border/Radius/full` · `Space/100` |
| Controls · spacing | `Space/0` · `Space/200` · `Space/250` · `Space/350` · `Space/400` |
| Menu item controls (checkbox, switch) | `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-secondary` · `Color/bg/surface/surface` · `Color/bg/surface/surface-brand` · `Color/border/border-selected` · `Color/icon/icon` · `Color/icon/icon-brand-on-bg-fill` · `Color/icon/icon-inverse` · `Border/Radius/100` · `Border/Radius/full` · `Border/Width/025` · `Border/Width/040` · `Border/Width/050` · `Space/050` · `Shadow/lowest` |

## Notes from Figma

- Menu item, both Controls sets and every Menu item control use Snabbit tokens and keep the same variants and properties as the source component.
- Checkbox and its behavior properties are bound in the Standard and Chevron layouts only. Switch and its behavior properties are bound in the Grabber layout only.
- Icon leading and Icon trailing show a Heart, Outline, at 24, 20, 16 or 12. Label trailing shows a text in `Body/body-lg/default` at every size.
- XSmall has only the Unchecked checkbox and the Off switch as Menu item controls. The Expanded sets exist for Large and Medium only.
- The switch in a menu row is the Android + web Switch, scaled: 42 wide at Large, 36 at Medium, 27 at Small and XSmall.
- In the Medium, Small and XSmall checkbox controls the nested Check is resized to 20, 16 and 12 but its inner box stays 20 × 20, so the box overflows its frame.
- The Divider class nests the Cell divider with its stroke colour overridden by a raw colour. No colour token is bound.
- Disabled, Active and Focus rows have no fill at all, where Enabled has `Color/bg/surface/surface`.
- In the Small and XSmall Grabber layouts the drag control layer is named `_Control / Small / Drag`.
- Each Option also holds a hidden second text line (`Body/body-lg/default`) that no property shows.
