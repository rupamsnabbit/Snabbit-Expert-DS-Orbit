# Button

Status: **Reconciled** · Source: Orbit · Figma `1:11939` · Theme: Snabbit Expert · Orbit status: Stable (18 Dec 2026)

Triggers an action. Pill, Rect, Square, Circle, Timer and Sliding shapes in Primary, Secondary and Tertiary appearances, Medium and Small sizes, with label, icon-only, loading and disabled states. Button dock pins the main action or actions to the bottom of a screen.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Button (`2010:288`) |
| Component set | `Button` (`1:11939`) · 146 variants |
| Sub-components | `Button dock` (`2056:2514`) · 16 variants<br>`Button/Label` (`2:13206`) · component<br>`Loader` (`15:3656`) · 2 variants<br>`Placeholder 1` (`1:11893`) · 4 variants<br>`Placeholder 2` (`17:3703`) · 2 variants<br>Icons · 2 components: `chevron_down_small` (`1:11919`), `arrow_right` (`2:14092`) |
| Expert examples | `2015:476` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| shape | Variant | Pill · Rect · Square · Circle · Timer · Sliding | Rect |
| appearance | Variant | Primary · Secondary · Tertiary | Primary |
| state | Variant | Default · Pressed · Disabled · Loading · Active · Complete · Drage · Enabled | Default |
| size | Variant | Medium · Small | Medium |
| Layout | Variant | Label · Icon only · Label only | Label |
| behavior | Variant | Fixed width · Intrinsic width | Fixed width |
| Label | Text | any | Label |
| Icon leading | Boolean | true · false | false |
| Icon ending | Boolean | true · false | false |
| Label bottom | Boolean | true · false | false |

`Drage` is how Figma spells the drag state of the Sliding shape.

Not every combination is drawn. Each shape comes in both sizes with these values:

| shape | appearance | state | Layout | behavior |
| --- | --- | --- | --- | --- |
| Rect | Primary · Secondary · Tertiary | Default · Pressed · Active · Disabled · Loading | Label | Fixed width |
| Pill | Secondary · Tertiary | Default · Pressed · Active · Disabled · Loading | Label | Intrinsic width |
| Square | Secondary · Tertiary | Default · Pressed · Active · Disabled · Loading | Icon only · Label only | Fixed width |
| Circle | Secondary · Tertiary | Default · Pressed · Active · Disabled · Loading | Icon only · Label only | Fixed width |
| Timer | Primary | Default · Pressed · Disabled · Loading | Label | Fixed width |
| Sliding | Secondary | Enabled · Drage · Complete · Disabled · Loading | Label | Fixed width |

### Button dock

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Display | Variant | Narrow · Wide | Narrow |
| Accessory view | Variant | False · True | False |
| Overflow | Variant | False · True | False |
| Home indicator | Variant | True · False | True |
| Button 2 | Boolean | true · false | false |
| Button 3 | Boolean | true · false | false |
| Button 4 | Boolean | true · false | false |

### Button/Label

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Label | Text | any | Label |
| Spacer | Boolean | true · false | true |

### Loader, Placeholder 1, Placeholder 2

| Component | Property | Type | Values | Default |
| --- | --- | --- | --- | --- |
| Loader | Size | Variant | Default · Small | Default |
| Placeholder 1 | Style | Variant | Fill · Outline | Fill |
| Placeholder 1 | Size | Variant | Default · Small | Default |
| Placeholder 2 | Size | Variant | Default · Small | Default |

## Rules

- **One Primary per screen region.** Primary is the brand fill, `Color/bg/fill/fill-brand`, and marks the main action. Button dock draws exactly one Primary, with the other actions as Secondary and Tertiary.
- **Pick the shape for the job.** Rect is the full width action, Pill is a compact intrinsic width action, Square and Circle hold one icon or a short label such as "01", Timer is a Rect whose label carries a countdown, Sliding is an action confirmed by dragging the handle across.
- **Primary is drawn for Rect and Timer only.** Pill, Square and Circle come in Secondary and Tertiary. Sliding comes in Secondary only. Do not build a Primary Pill or icon button.
- **Tertiary has no fill until it is touched.** A Tertiary Rect, Square or Circle is the label or icon alone and takes `fill-selected` when pressed. The Tertiary Pill is the exception: it keeps `fill-secondary` at rest.
- **Active means selected, not pressed.** Active turns a Secondary or Tertiary button to `fill-brand` with inverse text and icon, and stays on. Pressed is the momentary look on pointer down. Primary has no Active state.
- **Small is a shorter button in the same 48 box.** Every variant is 48 high. Small adds `Space/150` on the outer frame around a 36 high button, so the touch area does not shrink. Do not crop the frame to the 36 button.
- **Loading replaces the content, not the button.** The Loader takes the place of the label and icons, and the button keeps its fill, shape and width.
- **Disabled is one look for every appearance.** `fill-disabled` with `text-disabled` and `icon-disabled`. A disabled Tertiary Rect, Square or Circle has no fill, only the disabled label or icon.
- **Use the tokens for shape.** Rect, Square, Timer and Sliding take `Border/border-radius-button`. Pill and Circle take `Border/border-radius-button-full`. Do not set a radius by hand.
- **Pin the screen's main actions with Button dock.** Narrow stacks full width buttons for mobile, Wide splits them into a Leading and a Trailing group for tablet and web. The dock takes `Shadow/low` only when Overflow is True, which is when content scrolls underneath it.

## States

| State | What changes |
| --- | --- |
| Default | Primary `Color/bg/fill/fill-brand` with `Color/text/text-inverse` and `Color/icon/icon-inverse`. Secondary `Color/bg/fill/fill-secondary` with `Color/text/text` and `Color/icon/icon`. Tertiary no fill (Pill: `Color/bg/fill/fill-secondary`) with `Color/text/text` and `Color/icon/icon` |
| Pressed | Fill only. Primary `Color/bg/fill/fill-brand-selected`, Secondary `Color/bg/fill/fill-secondary-selected`, Tertiary `Color/bg/fill/fill-selected` |
| Active | Secondary and Tertiary only. Fill `Color/bg/fill/fill-brand`, label `Color/text/text-inverse`, icon `Color/icon/icon-inverse` |
| Disabled | Fill `Color/bg/fill/fill-disabled`, label `Color/text/text-disabled`, icon `Color/icon/icon-disabled`. Tertiary Rect, Square and Circle keep no fill |
| Loading | The label and icons are replaced by the Loader: track `Color/bg/surface/surface` (Tertiary: `Color/bg/fill/fill-secondary`), progress `Color/bg/fill/fill-inverse`. The fill stays as Default. A loading Pill is 72 wide |
| Sliding · Enabled | Track `Color/bg/fill/fill-secondary`, label `Color/text/text`. Handle 48 wide (Small 36) at the leading edge, `Color/bg/fill/fill-brand`, `Border/Radius/300`, arrow `Color/icon/icon-inverse` |
| Sliding · Drage | The handle stretches from the leading edge with the arrow at its trailing end. Drawn at 96 wide |
| Sliding · Complete | The handle covers the whole track. The label is centred on it in `Color/text/text-inverse` |
| Sliding · Disabled | The handle covers the whole track in `Color/bg/fill/fill-disabled` with the arrow at the leading end. Label `Color/text/text-disabled` |
| Sliding · Loading | The track and handle are replaced by a `Color/bg/fill/fill-brand` button with the Loader |

## Sizes

Every Button variant is 48 high in both sizes. Small variants add `Space/150` padding on the outer frame around a shorter button.

| shape | Medium | Small |
| --- | --- | --- |
| Rect · Timer · Sliding | 256 × 48 | 256 × 48 |
| Square · Circle | 48 × 48 | 48 × 48 |
| Pill (intrinsic width) | 72 to 76 × 48 | 69 to 72 × 48 |

| Button dock | Home indicator=True | Home indicator=False |
| --- | --- | --- |
| Narrow | 375 × 98 | 375 × 80 |
| Narrow · Accessory view | 375 × 138 | 375 × 120 |
| Wide | 1024 × 106 | 1024 × 96 |
| Wide · Accessory view | 1024 × 138 | 1024 × 128 |

Loader, Placeholder 1 and Placeholder 2 are 20 × 20 at Default and 16 × 16 at Small.

## Tokens

| Part | Token |
| --- | --- |
| Shape · Rect, Square, Timer, Sliding | `Border/border-radius-button` |
| Shape · Pill, Circle | `Border/border-radius-button-full` |
| Sliding · handle | `Border/Radius/300` |
| Padding · Medium | `Space/350` · `Space/400` |
| Padding · Small | `Space/250` · `Space/400` · outer frame `Space/150` · Square and Circle with Label only `Space/200` |
| Label · Rect, Pill | Medium `Heading/heading-md` · Small `Heading/heading-sm` |
| Label · Square, Circle (Label only) | Medium `Body/body-xl/semibold` · Small `Body/body-lg/semibold` |
| Label · Timer | label Medium `Body/body-xl/semibold` · Small `Body/body-lg/semibold` · time Medium `Heading/heading-md` · Small `Heading/heading-sm` |
| Label · Sliding | `Heading/heading-md` in both sizes |
| Primary · Default | `Color/bg/fill/fill-brand` · `Color/text/text-inverse` · `Color/icon/icon-inverse` |
| Primary · Pressed | `Color/bg/fill/fill-brand-selected` · `Color/text/text-inverse` |
| Primary · Disabled | `Color/bg/fill/fill-disabled` · `Color/text/text-disabled` |
| Primary · Loading | `Color/bg/fill/fill-brand` |
| Secondary · Default | `Color/bg/fill/fill-secondary` · `Color/text/text` · `Color/icon/icon` |
| Secondary · Pressed | `Color/bg/fill/fill-secondary-selected` · `Color/text/text` · `Color/icon/icon` |
| Secondary · Active | `Color/bg/fill/fill-brand` · `Color/text/text-inverse` · `Color/icon/icon-inverse` |
| Secondary · Disabled | `Color/bg/fill/fill-disabled` · `Color/text/text-disabled` · `Color/icon/icon-disabled` |
| Secondary · Loading | `Color/bg/fill/fill-secondary` |
| Tertiary · Default | no fill · Pill `Color/bg/fill/fill-secondary` · `Color/text/text` · `Color/icon/icon` |
| Tertiary · Pressed | `Color/bg/fill/fill-selected` · `Color/text/text` · `Color/icon/icon` |
| Tertiary · Active | `Color/bg/fill/fill-brand` · `Color/text/text-inverse` · `Color/icon/icon-inverse` |
| Tertiary · Disabled | no fill · Pill `Color/bg/fill/fill-disabled` · `Color/text/text-disabled` · `Color/icon/icon-disabled` |
| Tertiary · Loading | no fill · Pill `Color/bg/fill/fill-secondary` |
| Sliding · track | `Color/bg/fill/fill-secondary` · label `Color/text/text` |
| Sliding · handle | `Color/bg/fill/fill-brand` · `Color/icon/icon-inverse` · Disabled `Color/bg/fill/fill-disabled` |
| Sliding · Loading | `Color/bg/fill/fill-brand` |
| Sliding · Complete label | `Color/text/text-inverse` |
| Loader | progress `Color/bg/fill/fill-inverse` · track `Color/bg/surface/surface` · track on Tertiary `Color/bg/fill/fill-secondary` |
| Button/Label (Label bottom) | `Color/text/text` · `Body/body-xl/medium` · 96 wide, `Space/200` below the button |
| Placeholder 1 · Placeholder 2 · icons | `Color/icon/icon-inverse` |

### Button dock

| Part | Token |
| --- | --- |
| Surface | `Color/bg/surface/surface` · `Shadow/low` |
| Narrow · padding and gap | `Space/400` · buttons gap `Space/200` |
| Wide · padding and gap | `Space/600` · Leading and Trailing group gap `Space/400` |
| Home indicator | bar `Color/bg/fill/fill-inverse` · `Border/Radius/full` · padding `Space/200` |
| Accessory view | `Color/bg/surface/surface` |

`Shadow/low` resolves through the `Elevation/shadow-low/*` variables.

## Notes from Figma

- The `Button` set has no description in Figma. Every variant carries the same search keywords, "medium, secondary, button, action, bar, label, default", whatever its shape, appearance or state.
- A Tertiary Rect, Square or Circle has no fill at Default, Disabled and Loading. The Tertiary Pill is filled with `Color/bg/fill/fill-secondary`, so at rest it looks the same as the Secondary Pill.
- The Timer label is two text layers: the label, then the time as " (0:00)". The Timer variants draw no progress fill behind the label.
- Icon leading shows Placeholder 1 before the label. Icon ending shows `chevron_down_small`: pinned to the trailing edge on Rect, after the label on Pill. Timer also holds a hidden 24 px `arrow_right` at its trailing end.
- Label bottom shows `Button/Label` under a Square or Circle button.
- Square and Circle with Layout=Label only hold a short fixed text, drawn as "01".
- The Sliding label stays `Heading/heading-md` at size Small, where every other shape drops to `Heading/heading-sm`.
- Sliding at state Loading is drawn with `Color/bg/fill/fill-brand`, although its appearance is Secondary.
- Sliding at state Disabled keeps the arrow in `Color/icon/icon-inverse`, not `Color/icon/icon-disabled`.
- The loading Pill is 72 wide in both sizes, so a Small Pill gets wider when it loads.
- Button dock is a sticky footer that pins a screen's main action or actions to the bottom edge.
- Narrow (mobile, 375): buttons stack full width, `Space/400` sides, `Space/200` gap, in the order Button 4, Button 3, Primary, Button 2.
- Wide (tablet and web, 1024): a Leading group (Button 3, Button 4, Secondary) and a Trailing group (Button 2 Tertiary, then Primary), `Space/600` padding.
- Accessory view adds a List item control row (Check) above the buttons.
- Overflow means content scrolls underneath, so the dock takes `Shadow/low`. With Overflow=False the dock has no shadow.
- Home indicator adds the iOS bar (34 px).
- The Button 2 to Button 4 booleans show extra actions. All buttons and the accessory row are exposed instances.
