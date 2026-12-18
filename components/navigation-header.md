# Navigation header

Status: **Reconciled** · Source: Orbit · Figma `262:66760` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

The top app bar for iOS and Android with a leading icon or text button, title and actions. Fixed or Floating, Collapsed or Expanded.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Navigation header (`2010:311`) |
| Component set | `Navigation header` (`262:66760`) · 15 variants |
| Expert examples | `2015:1512` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Behavior | Variant | Fixed · Floating | Fixed |
| Device | Variant | Android · iOS | Android |
| State | Variant | Collapsed · Expanded | Collapsed |
| Layout | Variant | Icon leading + actions · Icon leading + text button trailing · Text button leading + trailing | Icon leading + actions |
| Action left | Boolean | true · false | true |
| Action primary | Boolean | true · false | false |
| Action secondary | Boolean | true · false | false |

`Layout=Text button leading + trailing` is drawn for iOS only. `State=Expanded` is drawn for `Behavior=Fixed` only. `Action primary` and `Action secondary` exist in `Layout=Icon leading + actions` only; `Action left` exists wherever the leading action is an icon.

The title and the text button label are text layers, not properties.

## Rules

- **Fixed carries the title, Floating carries only actions.** `Behavior=Fixed` is the bar at the top of a screen with its title. `Behavior=Floating` has no title: it is the same row of actions laid over the content.
- **Pick the device, not a look.** On `Device=Android` the title starts after the leading action, 64 from the edge. On `Device=iOS` the title is centred in the bar. Android is 360 wide, iOS 375.
- **Expanded is a second row for a large title.** `State=Expanded` keeps the 48 high action row and adds a 48 high row with the title in `Heading/heading-3xl`, inset by `Space/400` and leading aligned on both devices. Collapsed shows the title in `Heading/heading-lg` inside the bar. Expanded is drawn for Fixed only.
- **Choose one of three layouts.** `Icon leading + actions` has an icon on the leading side and up to two icons on the trailing side. `Icon leading + text button trailing` swaps the trailing icons for one text button. `Text button leading + trailing` has a text button on each side and is drawn for iOS only.
- **One leading action, two trailing icons at most.** `Action left`, `Action primary` and `Action secondary` switch the three icon buttons. Trailing icons sit `Space/200` apart, with `Action primary` nearest the edge.
- **Actions are Orbit Buttons.** Icon actions are the Circle, Secondary, Medium, Icon only Button: a 48 × 48 box around a 20 icon. Text actions are the Pill, Secondary, Medium, Label Button with a `Heading/heading-md` label. Do not draw a bare icon or a text link in their place.
- **The bar has no surface of its own.** No fill and no shadow are bound, so the header shows the background of the screen behind it.
- **Keep the bar 48 high.** Collapsed is 48 and Expanded is 96 on both devices; the 48 high buttons fill the row.

## States

| Value | What changes |
| --- | --- |
| State=Collapsed | One 48 high row. Title in `Heading/heading-lg`, `Color/text/text`, inside the row |
| State=Expanded | The row holds only the actions. A second 48 high row, padded `Space/400`, holds the title in `Heading/heading-3xl`, `Color/text/text` |
| Behavior=Fixed | Title shown. Buttons have no fill |
| Behavior=Floating | No title. Text buttons get a white fill; bar padding is `Space/200` on both sides |
| Device=Android | 360 wide. Collapsed title leading aligned, 64 from the edge |
| Device=iOS | 375 wide. Collapsed title centred |

## Sizes

| Device | Collapsed | Expanded |
| --- | --- | --- |
| Android | 360 × 48 | 360 × 96 |
| iOS | 375 × 48 | 375 × 96 |

| Part | Box |
| --- | --- |
| Icon button | 48 × 48, icon 20 × 20 |
| Text button | hugs its label × 48 (85 wide with "Action") |
| Expanded title row | full width × 48 |

## Tokens

| Part | Token |
| --- | --- |
| Bar · padding and gap | `Space/0` · `Space/200` · `Space/400` |
| Title · Collapsed | `Heading/heading-lg` · `Color/text/text` |
| Title · Expanded | `Heading/heading-3xl` · `Color/text/text` |
| Title frame · Expanded | `Space/400` |
| Bar · fill and shadow | none |
| Icon button | *Button*, `shape=Circle, appearance=Secondary, size=Medium, Layout=Icon only` · `Border/border-radius-button-full` · `Space/350` · `Color/bg/fill/fill-secondary` is bound but the fill is hidden |
| Icon | `Color/icon/icon` · `Border/Width/040` |
| Text button | *Button*, `shape=Pill, appearance=Secondary, size=Medium, Layout=Label` · `Border/border-radius-button-full` · `Space/350` · `Space/400` · no fill when Fixed |
| Text button · label | `Heading/heading-md` · `Color/text/text` |
| Trailing actions · gap | `Space/200` |

## Notes from Figma

- Uses Snabbit tokens and keeps the same variants and properties as the source component.
- The icon button is a Secondary Button, but its `Color/bg/fill/fill-secondary` fill is switched off in every variant, so only the icon shows.
- In the Floating variants the text button has a plain white fill that is not bound to a token. The icon button beside it stays without a fill.
- The Floating variants have no Title layer.
- The Fixed, Collapsed variants hold a hidden *Divider* (`Class=Section`) on the bottom edge. No property shows it.
- The token description of `Shadow/low` names the navigation header, but no variant binds a shadow or a fill on the bar.
- Padding differs between layouts: `Space/200` on both sides with icon actions, `Space/200` on the leading side only with a trailing text button, and `Space/0` with text buttons on both sides. In the Expanded text button variants the bar row has no padding at all, so the leading icon button sits on the edge.
