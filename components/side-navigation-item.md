# Side navigation item

Status: **Reconciled** · Source: Orbit · Figma `262:65887` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A row in a side navigation menu with an optional leading icon. Primary, Secondary and Tertiary hierarchy; Unselected, Hover and Selected; Enabled or Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Side navigation item (`2010:327`) |
| Component set | `Side navigation item` (`262:65887`) · 36 variants |
| Expert examples | `2015:6860` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Icon trailing · Label trailing · Simple · Icon only | Icon trailing |
| Behavior | Variant | Unselected · Hover · Selected | Unselected |
| Hierarchy | Variant | Primary · Secondary · Tertiary | Primary |
| State | Variant | Enabled · Disabled | Enabled |
| Icon leading | Boolean | true · false | true |
| Icon | Instance swap | any Orbit icon | Heart, Outline (`20:34811`) |

The 36 variants do not cover every combination. `State=Disabled` is drawn for `Behavior=Unselected` only. `Layout=Icon only` is drawn for `Hierarchy=Primary` only. `Layout=Icon trailing` is drawn for Primary and Secondary, not Tertiary. `Icon leading` and `Icon` act on Primary rows only, because Secondary and Tertiary rows have no icon layer. The label and the trailing label are text layers, not properties.

## Rules

- **Hierarchy is the indent.** A Primary row has its icon 20 from the edge and its label at 56. A Secondary row has no icon and its label at 56, under the Primary label. A Tertiary row has its label at 92.
- **Only Primary rows carry a leading icon.** `Icon leading` and `Icon` do nothing on Secondary and Tertiary rows. Turn `Icon leading` off on a Primary row and the label moves up to where the icon was.
- **Selected is shown three ways at once.** The row fill becomes `Color/bg/surface/surface-brand`, a 4 wide `Color/bg/fill/fill-brand` indicator appears on the leading edge, and the label moves from `Color/text/text-secondary` to `Color/text/text`. Do not show selection with one of the three alone.
- **Hover changes the fill only.** The row takes `Color/bg/fill/fill-secondary`. Text and icons stay as they are.
- **Layout sets the trailing slot.** `Icon trailing` ends with a chevron, which points down when Unselected or Hover and up when Selected. `Label trailing` ends with a short label such as a count. `Simple` ends with nothing. `Icon only` is the icon alone.
- **Icon only is for Primary rows.** It is drawn for Primary hierarchy only, and it has no label.
- **Icon trailing stops at Secondary.** A Tertiary row is drawn as `Label trailing` or `Simple` only.
- **Disabled exists for Unselected rows only.** The label and trailing label move to `Color/text/text-disabled`. A disabled row is never drawn hovered or selected.
- **Keep the row 224 × 48.** Every layout with a label is the same box; the label is one line of `Body/body-xl/medium` and takes the width left between the leading and trailing parts.

## States

| State | What changes |
| --- | --- |
| Unselected · Enabled | Row `Color/bg/surface/surface`; label and trailing label `Color/text/text-secondary`; icons `Color/icon/icon` at `Border/Width/040`; chevron points down |
| Hover | Row `Color/bg/fill/fill-secondary`. In `Layout=Icon only` the fill is on the 48 square behind the icon |
| Selected | Row `Color/bg/surface/surface-brand`; 4 wide indicator `Color/bg/fill/fill-brand` on the leading edge; label `Color/text/text`; chevron points up |
| Unselected · Disabled | Label and trailing label `Color/text/text-disabled`. Row fill and icons do not change |

## Sizes

| Layout | Box |
| --- | --- |
| Icon trailing · Label trailing · Simple | 224 × 48 |
| Icon only · Unselected | 50 × 48 |
| Icon only · Hover, Selected | 52 × 48 |

| Part | Box or position |
| --- | --- |
| Selected indicator | 4 × 48 on the leading edge |
| Leading icon | 20 × 20, starts 20 from the edge (Primary only) |
| Label · Primary, Secondary | starts 56 from the edge |
| Label · Tertiary | starts 92 from the edge |
| Trailing chevron | 24 × 24 |

## Tokens

| Part | Token |
| --- | --- |
| Row · fill, Unselected | `Color/bg/surface/surface` |
| Row · fill, Hover | `Color/bg/fill/fill-secondary` |
| Row · fill, Selected | `Color/bg/surface/surface-brand` |
| Row · spacing | `Space/0` · `Space/250` · `Space/300` · `Space/350` · `Space/400` |
| Selected indicator | `Color/bg/fill/fill-brand` |
| Label | `Body/body-xl/medium` |
| Label · colour, Unselected and Hover | `Color/text/text-secondary` |
| Label · colour, Selected | `Color/text/text` |
| Label · colour, Disabled | `Color/text/text-disabled` |
| Trailing label | `Body/body-xl/medium` · same colour as the label |
| Trailing icon | Chevron down, Outline (Unselected, Hover) · Chevron up, Outline (Selected) |
| Icons | `Color/icon/icon` · `Border/Width/040` |
| Icon only · artwork fill, Hover | `Color/bg/fill/fill-secondary` |

## Notes from Figma

- Built on Snabbit tokens, with the same variants and properties as the source component.
- Disabled changes only the text. The leading icon and the chevron stay on `Color/icon/icon`.
- In `Layout=Label trailing, Behavior=Selected, Hierarchy=Secondary` the trailing label stays on `Color/text/text-secondary`. In the Primary and Tertiary equivalents it moves to `Color/text/text` with the label.
- `Layout=Icon only` changes width between states: 50 when Unselected, 52 when Hover or Selected, where a 4 wide indicator sits in front of a 48 square.
- In `Layout=Icon only, Behavior=Hover` the `Color/bg/fill/fill-secondary` fill is on the 48 square only; the row stays on `Color/bg/surface/surface`.
- `Layout=Simple` rows of Secondary and Tertiary hierarchy end with `Space/300` when Unselected and `Space/400` when Hover or Selected.
