# Tag

Status: **Reconciled** · Source: Orbit · Figma `211:15135` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Labels, categorises or filters content. Display or Selection behaviour, Primary, Secondary or Tertiary hierarchy, eight colour styles and four sizes, with optional leading and trailing icons.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Tag (`2010:336`) |
| Component set | `Tag` (`211:15135`) · 832 variants |
| Expert examples | `2016:4224` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Behavior | Variant | Display · Selection | Display |
| Hierarchy | Variant | Primary · Secondary · Tertiary | Primary |
| Color style | Variant | Gray · Blue · Purple · Magenta · Green · Yellow · Red · Orange | Gray |
| Size | Variant | XSmall · Small · Medium · Large | XSmall |
| State | Variant | Enabled · Disabled · Hover · Pressed | Enabled |
| Selected | Variant | False · True | False |
| Text | Text | any text | Label |
| Icon leading | Boolean | true · false | true |
| Icon trailing | Boolean | true · false | false |
| Leading icon | Instance swap | any Orbit icon | `21:44946` |
| Trailing icon | Instance swap | any Orbit icon | `21:44946` |

Not every combination is drawn. Each drawn combination below has all 8 colour styles and all 4 sizes (32 variants).

| Behavior | Hierarchy | States | Selected |
| --- | --- | --- | --- |
| Display | Primary · Secondary · Tertiary | Enabled · Disabled · Hover · Pressed | False |
| Selection | Primary · Secondary | Enabled · Disabled · Hover · Pressed | False |
| Selection | Primary · Secondary | Enabled · Hover · Pressed | True |

## Rules

- **Pick the behaviour first.** `Behavior=Display` labels or categorises content and never holds a selection. `Behavior=Selection` filters content and can be turned on and off.
- **Hierarchy sets the weight, not the meaning.** Primary is a solid fill, Secondary is a tinted surface, Tertiary has no fill at all. Use one hierarchy for one group of tags.
- **Tertiary is for Display only.** Figma draws no Tertiary tag with `Behavior=Selection`, so a filter is always Primary or Secondary.
- **Colour style carries the semantic role.** Gray is Neutral, Blue is Info, Purple is Emphasis, Magenta is Brand, Green is Success, Yellow is Warning, Red is Critical and Orange is Caution. Choose the style by what the tag means, not by how it looks.
- **Use the tokens of the hierarchy.** Primary pairs a `fill-*` token with the matching `-on-bg-fill` text and icon tokens. Secondary pairs a `surface-*` token with the plain role text and icon tokens. Do not mix the two sets.
- **Selected is a ring, not a new fill.** A selected tag keeps its fill and gains a `Border/Width/050` inside ring. The ring is `border-selected` on Primary and the role's own border token on Secondary.
- **Hover and Pressed are a state layer.** Both lay `fill-transparent-selected` over the tag's own fill. Do not swap the fill for a darker colour.
- **Disabled drops the colour style.** Every disabled tag uses the disabled fill, text and icon tokens, whatever its colour style. A disabled tag is never drawn selected.
- **Use one of the four sizes.** XSmall 20, Small 24, Medium 32 and Large 40. Height, padding, gap, radius, icon size and text style change together, so do not resize a tag by hand.
- **Icons are optional and follow the text.** The leading and trailing icons are 12 at XSmall and Small, 16 at Medium and 20 at Large, and take the tag's icon token.

## States

| State | What changes |
| --- | --- |
| Enabled | Primary: the role's fill (`Color/bg/fill/fill-inverse` for Gray) with `-on-bg-fill` text and icon. Secondary: the role's surface (`Color/bg/fill/fill-secondary` for Gray) with the role's text and icon. Tertiary: no fill, `Color/text/text`, the role's icon |
| Hover | One layer of `Color/bg/fill/fill-transparent-selected` over the Enabled fill. On Tertiary it is the only fill |
| Pressed | The Hover layer plus a second layer of the same strength |
| Disabled | Fill `Color/bg/fill/fill-disabled` (Primary), `Color/bg/surface/surface-disabled` (Secondary), none (Tertiary). Text `Color/text/text-disabled`, icon `Color/icon/icon-disabled` |
| Selected=True | Adds a `Border/Width/050` inside ring: `Color/border/border-selected` on Primary and on Secondary Gray, the role's border token (`Color/border/border-info`, `border-emphasis`, `border-brand`, `border-success`, `border-warning`, `border-critical`, `border-caution`) on Secondary. The ring is part of the layout, so the tag is 4 wider. Fill, text and icon stay as they were |

## Sizes

| Size | Height | Padding | Gap | Radius | Icon | Text style |
| --- | --- | --- | --- | --- | --- | --- |
| XSmall | 20 | `Space/100` | `Space/050` | `Border/Radius/100` | 12 | `Body/body-sm/medium` |
| Small | 24 | `Space/150` | `Space/050` | `Border/Radius/100` | 12 | `Body/body-lg/medium` |
| Medium | 32 | `Space/200` | `Space/100` | `Border/Radius/200` | 16 | `Body/body-xl/medium` |
| Large | 40 | `Space/250` | `Space/100` | `Border/Radius/200` | 20 | `Body/body-xl/semibold` |

Width hugs the content.

## Tokens

| Part | Token |
| --- | --- |
| Primary · Gray | `Color/bg/fill/fill-inverse` · `Color/icon/icon-inverse` · `Color/text/text-inverse` |
| Primary · Green | `Color/bg/fill/fill-success` · `Color/icon/icon-success-on-bg-fill` · `Color/text/text-success-on-bg-fill` |
| Primary · other colour fills | `Color/bg/fill/fill-info` · `Color/bg/fill/fill-emphasis` · `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-warning` · `Color/bg/fill/fill-critical` · `Color/bg/fill/fill-caution` |
| Primary · other colour icons | `Color/icon/icon-info-on-bg-fill` · `Color/icon/icon-emphasis-on-bg-fill` · `Color/icon/icon-brand-on-bg-fill` · `Color/icon/icon-critical-on-bg-fill` · `Color/icon/icon-caution-on-bg-fill` · `Color/icon/icon` (Yellow) |
| Primary · other colour text | `Color/text/text-info-on-bg-fill` · `Color/text/text-emphasis-on-bg-fill` · `Color/text/text-brand-on-bg-fill` · `Color/text/text-critical-on-bg-fill` · `Color/text/text-caution-on-bg-fill` · `Color/text/text` (Yellow) |
| Secondary · Gray | `Color/bg/fill/fill-secondary` · `Color/icon/icon` · `Color/text/text` |
| Secondary · Green | `Color/bg/surface/surface-success` · `Color/icon/icon-success` · `Color/text/text-success` |
| Secondary · other colour surfaces | `Color/bg/surface/surface-info` · `Color/bg/surface/surface-emphasis` · `Color/bg/surface/surface-brand` · `Color/bg/surface/surface-warning` · `Color/bg/surface/surface-critical` · `Color/bg/surface/surface-caution` |
| Secondary · other colour icons | `Color/icon/icon-info` · `Color/icon/icon-emphasis` · `Color/icon/icon-brand` · `Color/icon/icon-warning` · `Color/icon/icon-critical` · `Color/icon/icon-caution` |
| Secondary · other colour text | `Color/text/text-info` · `Color/text/text-emphasis` · `Color/text/text-brand` · `Color/text/text-critical` · `Color/text/text-caution` · `Color/text/text` (Yellow) |
| Tertiary (no fill) · Gray | `Color/icon/icon` · `Color/text/text` |
| Tertiary (no fill) · Green | `Color/icon/icon-success` · `Color/text/text` |
| Tertiary (no fill) · other colours | The Secondary icon token of the role · `Color/text/text` |
| Disabled · Primary | `Color/bg/fill/fill-disabled` · `Color/icon/icon-disabled` · `Color/text/text-disabled` |
| Disabled · Secondary | `Color/bg/surface/surface-disabled` · `Color/icon/icon-disabled` · `Color/text/text-disabled` |
| Disabled · Tertiary | no fill · `Color/icon/icon-disabled` · `Color/text/text-disabled` |
| Hover · Pressed state layer | `Color/bg/fill/fill-transparent-selected` |
| Selected ring · Primary and Secondary Gray | `Color/border/border-selected` · `Border/Width/050` |
| Selected ring · Secondary, other colours | `Color/border/border-info` · `Color/border/border-emphasis` · `Color/border/border-brand` · `Color/border/border-success` · `Color/border/border-warning` · `Color/border/border-critical` · `Color/border/border-caution` · `Border/Width/050` |

Size tokens are in the Sizes table.

## Notes from Figma

- Primary is solid and Secondary is tinted.
- The eight colour styles map to Snabbit semantic tokens: Gray to Neutral, Red to Critical, Orange to Caution, Yellow to Warning, Green to Success, Blue to Info, Purple to Emphasis, Magenta to Brand.
- Four sizes: XSmall 20, Small 24, Medium 32, Large 40.
- Hover and Pressed use the `fill-transparent-selected` state layer.
- In the Pressed variants the second state layer is a plain 8% black fill with no token bound. It has the same value as `fill-transparent-selected`.
- Display and Selection variants with `Selected=False` are bound to the same tokens in every state. They differ only in that Selection has the `Selected=True` variants.
- Yellow uses `Color/text/text` in every hierarchy, and `Color/icon/icon` on Primary. No `-on-bg-fill` warning token is bound.
- The default leading and trailing icon is Heart (Solid).
