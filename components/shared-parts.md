# Shared parts

Status: **Reconciled** · Source: Orbit · Figma `120:22452` · Theme: Snabbit Expert · Orbit status: Utility (private parts) (17 Dec 2026)

Private building blocks shared by several components. Input / Label, Input / Hint and Input / Field are nested in every form component (Text field, Select, Search field, Password field, Text area, PIN code, Stepper field, Field group, Country field, Date picker / Web, Time picker / Web / Select). Typography is a documentation helper.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Shared parts (`2010:343`) |
| Component set | `Input / Field` (`120:22452`) · 48 variants |
| Sub-components | `Input / Label` (`119:21507`) · 4 variants<br>`Input / Hint` (`119:21524`) · 2 variants<br>`Typography` (`46:33765`) · 3 variants |

The page has no Expert example frame.

## Properties

### Input / Field

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| State | Variant | Enabled · Focus · Active · Active - Typing · Error · Success · Incomplete · Complete · Pressed · Read only · Disabled · Loading | Enabled |
| Leading artwork | Boolean | true · false | false |
| Leading label | Boolean | true · false | false |
| Trailing label | Boolean | true · false | false |
| Trailing artwork | Boolean | true · false | false |
| Artwork leading | Instance swap | any Orbit icon | `20:34813` |
| Artwork trailing | Instance swap | any Orbit icon | `20:34813` |
| Value | Text | any text | Placeholder |
| Label leading | Text | any text | Label |
| Label trailing | Text | any text | Label |
| Clear | Boolean | true · false | true |
| Status | Boolean | true · false | true |
| Loader | Boolean | true · false | true |

### Input / Label

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| Label | Text | any text | Label |
| Character count | Boolean | true · false | false |

### Input / Hint

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Default · XSmall [Web] | Default |
| Hint | Text | any text | Hint |
| Sublayout | Boolean | true · false | false |
| Icon | Instance swap | any Orbit icon | `20:34813` |

### Typography

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Class | Variant | label · Paragraph · Support paragraph | label |
| Label | Text | any text | Label |
| Spacer | Boolean | true · false | false |

## Rules

- **Do not place these parts on their own.** They are private. Designs use the form components (Text field, Select, Search field and the rest); the page has no ready-made examples for that reason.
- **Edit a part here, never inside a field.** Input / Label, Input / Hint and Input / Field are nested in every form component, so a change on this page updates every field at once.
- **A field is a label row, a field shell and a hint row.** Input / Label sits above, Input / Hint below, each with `Space/200` between. Do not build a label or helper line from loose text.
- **Pick the size by the field height.** Input / Field is 28 (XSmall [Web]), 36 (Small), 48 (Medium) or 56 (Large) high, and Input / Label has a matching variant for each. XSmall [Web] is for web only.
- **Use the hint size that matches the platform.** Input / Hint is `Size=Default` for mobile and `Size=XSmall [Web]` for web. It does not grow with the field.
- **The value is the only slot that is always there.** Leading artwork, leading label, trailing label and trailing artwork are off by default and switched on with their booleans. Do not add a sixth slot.
- **Let the state bring its own trailing icon.** Clear shows on Active - Typing and Error, the status icon on Success, Incomplete and Complete, the loader on Loading. Switch one off with its boolean only when a wrapper owns the trailing control, as Select does with its chevron.
- **State is shown by fill and ring, never by a new colour.** Rest states sit on `Color/bg/fill/fill-secondary`; editing, error, success and read only move to `Color/bg/surface/surface` with a `Border/Width/050` ring. Take the ring colour from the state.
- **Keep the radius.** The shell uses `Border/border-radius-card`, and `Border/Radius/200` at XSmall [Web].
- **The character count belongs to the label row.** Switch on `Character count` in Input / Label; it sits at the trailing end in `Body/body-sm/default`.

## States

States of Input / Field. Input / Label and Input / Hint have one look per size.

| State | What changes |
| --- | --- |
| Enabled | Fill `Color/bg/fill/fill-secondary`, no ring. Placeholder in `Color/text/text-secondary` |
| Focus | Fill stays `Color/bg/fill/fill-secondary`; a `Border/Width/050` inside ring in `Color/bg/fill/fill-brand`. Placeholder unchanged |
| Active | Fill `Color/bg/surface/surface`; `Border/Width/050` ring in `Color/border/border-inverse`. Still the placeholder |
| Active - Typing | As Active, with the value in `Color/text/text` and the Clear cross in `Color/icon/icon-secondary` |
| Error | Fill `Color/bg/surface/surface`; ring `Color/bg/fill/fill-critical`. Value in `Color/text/text`; the Clear cross stays |
| Success | Fill `Color/bg/surface/surface`; ring `Color/bg/fill/fill-success`. Simple check in `Color/icon/icon-success` |
| Incomplete | Fill `Color/bg/fill/fill-secondary`, no ring. Value in `Color/text/text`; Warning Triangle in `Color/icon/icon-caution` |
| Complete | Fill `Color/bg/fill/fill-secondary`, no ring. Value in `Color/text/text`; Simple check in `Color/icon/icon-success` |
| Pressed | Fill `Color/bg/fill/fill-selected`, no ring. Placeholder unchanged |
| Read only | Fill `Color/bg/surface/surface`; ring `Color/border/border-secondary`. Value in `Color/text/text`; no trailing icon |
| Disabled | Fill `Color/bg/surface/surface-disabled`, no ring. Placeholder in `Color/text/text-disabled` |
| Loading | Fill `Color/bg/fill/fill-secondary`, no ring. Placeholder in `Color/text/text-secondary`; Loader in `Color/icon/icon-secondary` |

## Sizes

| Set | Size | Box |
| --- | --- | --- |
| Input / Field | XSmall [Web] | 375 × 28 |
| Input / Field | Small | 375 × 36 |
| Input / Field | Medium | 375 × 48 |
| Input / Field | Large | 375 × 56 |
| Input / Label | XSmall [Web] · Small | 375 × 16 |
| Input / Label | Medium | 375 × 18 |
| Input / Label | Large | 375 × 20 |
| Input / Hint | Default · XSmall [Web] | 375 × 16 |
| Typography | label | 343 × 20 |
| Typography | Paragraph · Support paragraph | 343 × 16 |

## Tokens

| Part | Token |
| --- | --- |
| Field · radius | `Border/border-radius-card` · XSmall [Web] `Border/Radius/200` |
| Field · spacing | `Space/200` · `Space/0` |
| Field · Enabled, Incomplete, Complete, Loading | `Color/bg/fill/fill-secondary` |
| Field · Focus | `Color/bg/fill/fill-secondary` · ring `Color/bg/fill/fill-brand` · `Border/Width/050` |
| Field · Active, Active - Typing | `Color/bg/surface/surface` · ring `Color/border/border-inverse` · `Border/Width/050` |
| Field · Error | `Color/bg/surface/surface` · ring `Color/bg/fill/fill-critical` · `Border/Width/050` |
| Field · Success | `Color/bg/surface/surface` · ring `Color/bg/fill/fill-success` · `Border/Width/050` |
| Field · Pressed | `Color/bg/fill/fill-selected` |
| Field · Read only | `Color/bg/surface/surface` · ring `Color/border/border-secondary` · `Border/Width/050` |
| Field · Disabled | `Color/bg/surface/surface-disabled` |
| Field value · placeholder | `Color/text/text-secondary` |
| Field value · entered text | `Color/text/text` |
| Field value · Disabled | `Color/text/text-disabled` |
| Field value · text style by size | XSmall [Web] `Body/body-sm/default` · Small `Body/body-lg/default` · Medium and Large `Body/body-xl/medium` |
| Field · clear icon (Active - Typing, Error) | `Color/icon/icon-secondary` |
| Field · status icon (Success, Complete) | `Color/icon/icon-success` |
| Field · status icon (Incomplete) | `Color/icon/icon-caution` |
| Field · loader (Loading) | `Color/icon/icon-secondary` |
| Field · also bound in the set | `Body/body-lg/semibold` · `Body/body-xl/semibold` · `Heading/heading-md` |
| Label | `Color/text/text` · `Space/400` |
| Label · text style by size | XSmall [Web] `Body/body-sm/default` · Small `Body/body-lg/semibold` · Medium `Body/body-xl/semibold` · Large `Heading/heading-md` |
| Label · also bound in the set | `Color/text/text-secondary` · `Space/100` |
| Hint | `Color/text/text-secondary` · `Space/100` |
| Hint · text style by size | Default `Body/body-lg/default` · XSmall [Web] `Body/body-sm/default` |
| Hint · also bound in the set | `Space/0` · `Space/050` |
| Typography · label | `Color/text/text` · `Heading/heading-md` |
| Typography · Paragraph | `Color/text/text-secondary` · `Body/body-lg/default` |
| Typography · Support paragraph | `Color/text/text-secondary` · `Body/body-sm/default` |

## Notes from Figma

- Input / Label is the label row above a field, with one variant per size. Character count is off by default.
- Input / Hint is the helper row below a field. Size Default is for mobile and XSmall [Web] is for web. Sublayout reveals the leading icon, which can be swapped.
- Input / Field is the field shell: Size (XSmall [Web] 28, Small 36, Medium 48, Large 56) by State (12).
- The field has five slots: leading artwork, leading label, value, trailing label and trailing artwork. All but the value are hidden by default and switched on with the booleans.
- Clear, status and loader icons appear on the states that need them. Each has a boolean so a wrapper can switch it off. Select uses that to drop the clear button, since its chevron is the only trailing control.
- The field ring is `Border/Width/050`. The radius is `border-radius-card`, except XSmall, which uses `Radius/200`.
- Field artwork renders at 8, 11, 14 or 17px inside a 28, 32, 36 or 40px slot, because most Snabbit icons are drawn edge to edge in their box.
- Input / Field is nested by Text field, Search field and Password field.
- These parts are shared by every form component. Edit them here, not inside the components that nest them.
- Typography has no description in Figma.
- The three ring colours for Focus, Error and Success are bound to fill tokens (`Color/bg/fill/fill-brand`, `Color/bg/fill/fill-critical`, `Color/bg/fill/fill-success`), not to border tokens.
- The field heights 28, 36, 48 and 56 are plain numbers. They are not bound to the control size tokens (`Size/control-lg` and the rest).
- The default artwork (Heart) in the leading and trailing slots and the Input / Hint icon carry no colour variable. Wrappers that swap the artwork (Search, Visible, Chevron down) bind it to `Color/icon/icon`.
- Leading and trailing labels are `Color/text/text`, and `Color/text/text-disabled` in Disabled. They use the label text style of the size.
- The ring is drawn inside and takes layout space, so the content sits 2 further in on Focus, Active, Active - Typing, Error, Success and Read only.
- The character count reads 0/100 in Figma. It is a fixed text, not a property.
