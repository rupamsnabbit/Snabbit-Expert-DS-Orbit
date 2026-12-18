# Tile

Status: **Reconciled** · Source: Orbit · Figma `69:13935` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A tappable card for an action or a selection, with optional leading artwork or label and a trailing label, badge, chevron, check, radio or switch. Enabled, Disabled, Loading and Focus states.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Tile (`2010:339`) |
| Component set | `Tile` (`69:13935`) · 380 variants |
| Expert examples | `2016:4533` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Behavior | Variant | Action · Selection | Action |
| Leading content | Variant | None · Artwork medium · Artwork large · Artwork custom · Label | None |
| Trailing content | Variant | None · Label · Badge · Chevron · Chevron + Label · Check · Radio · Switch | None |
| Platform / Device | Variant | All · iOS · Android + web | All |
| State | Variant | Enabled · Disabled · Loading · Focus | Enabled |
| Selected | Variant | Off · On | Off |
| Line 2 | Boolean | true · false | true |
| Line 3 | Boolean | true · false | false |
| Leading artwork | Instance swap | any Orbit icon | `20:34813` |
| Label | Text | any text | Label |
| Paragraph | Text | any text | Paragraph |
| Paragraph line 3 | Text | any text | Paragraph |
| Leading label | Text | any text | Label |
| Trailing label | Text | any text | Label |
| Trailing paragraph | Text | any text | Paragraph |

`Selected=On` is drawn for `Behavior=Selection` only. `Platform / Device` is `All` except where the trailing content is a switch.

## Rules

- **Pick the behaviour first.** `Behavior=Action` navigates or triggers and sits on `Color/bg/fill/fill-secondary`. `Behavior=Selection` holds a choice and sits on `Color/bg/surface/surface` with an outline.
- **Chevron is for Action only. Check, Radio and Switch are for Selection only.** These are the only trailing contents not drawn for both behaviours. None, Label and Badge work with either.
- **Selected is shown on the tile, not only on the control.** A selected tile takes a 3 ring in `Color/border/border-inverse` in place of the `Border/Width/050` outline in `Color/border/border-secondary`. `Selected=On` exists for Selection only.
- **The whole tile is the target.** The check, radio or switch inside a Selection tile is a drawn indicator, 24 or smaller; pressing anywhere on the tile changes the selection.
- **The label is always at the bottom.** Label is required; Line 2 and Line 3 add up to two paragraph rows under it. Leading and trailing content sit in a row above, `Space/card-gap` away.
- **Leading artwork has three sizes.** Artwork medium is a 24 icon, Artwork large a 36 icon, Artwork custom a 48 square for an image. A leading Label can take the place of artwork.
- **Switch follows the platform.** `Platform / Device` is iOS (52 × 32) or Android + web (37 × 20) when the trailing content is a switch, and All for everything else.
- **Tiles are 164 wide by default and hug their height.** Set the tile to fill or resize it inside a grid; do not fix its height.
- **Loading keeps the shape of the tile.** Text, artwork and trailing content are replaced by `Color/bg/fill/fill-selected` blocks; the container, its outline and its selected ring stay.
- **Disabled greys the content, not the container.** Text takes `Color/text/text-disabled` and icons `Color/icon/icon-disabled`; the fill, outline and selected ring are unchanged.

## States

| State | What changes |
| --- | --- |
| Enabled · Action | Container `Color/bg/fill/fill-secondary`, no outline. Label `Color/text/text`, paragraph `Color/text/text-secondary`, artwork and chevron `Color/icon/icon`, badge `Color/bg/fill/fill-brand` |
| Enabled · Selection, Off | Container `Color/bg/surface/surface` with a `Border/Width/050` outline in `Color/border/border-secondary`. Check and radio are a `Border/Width/050` outline in `Color/border/border-inverse`. Switch track `Color/bg/fill/fill-selected`, knob `Color/bg/surface/surface` with a `Color/border/border-secondary` outline |
| Enabled · Selection, On | Outline becomes a 3 ring in `Color/border/border-inverse`. Check box `Color/bg/fill/fill-brand` with a tick in `Color/icon/icon-inverse`. Radio ring and dot `Color/bg/fill/fill-brand`. iOS switch track `Color/bg/fill/fill-brand`; Android + web switch track `Color/bg/surface/surface-brand` with a `Color/bg/fill/fill-brand` knob. Knob at the trailing end |
| Focus | A 3 ring bound to `Color/bg/fill/fill-brand` on either behaviour. On a selected tile it takes the place of the `Color/border/border-inverse` ring; the control still shows On |
| Disabled | Label and paragraphs `Color/text/text-disabled`; artwork and chevron `Color/icon/icon-disabled`; badge `Color/bg/fill/fill-secondary-selected`; custom artwork `Color/bg/fill/fill-selected`. Check and radio become an empty `Color/border/border-secondary` outline, On or Off. Switch track `Color/bg/fill/fill-selected`, knob `Color/bg/fill/fill-secondary-selected`, knob position kept |
| Loading | Label an 80 × 16 block, each paragraph a 100 × 16 block, leading content a 24, 36 or 48 square, trailing control a 24 square, all `Color/bg/fill/fill-selected` with `Border/Radius/100`. Container, outline and ring as Enabled |

## Tokens

| Part | Token |
| --- | --- |
| Container · shape and spacing | `Border/border-radius-card` · `Space/400` · `Space/card-gap` |
| Container · Action | `Color/bg/fill/fill-secondary` |
| Container · Selection, off | `Color/bg/surface/surface` · `Color/border/border-secondary` · `Border/Width/050` |
| Container · Selection, on | `Color/bg/surface/surface` · ring `Color/border/border-inverse` |
| Container · Focus ring | `Color/bg/fill/fill-brand` |
| Content rows · spacing | `Space/200` · `Space/100` · `Space/0` |
| Label (bottom, leading, trailing) | `Color/text/text` · `Body/body-xl/semibold` |
| Paragraph (bottom, trailing) | `Color/text/text-secondary` · `Body/body-lg/default` |
| Leading artwork | `Color/icon/icon` |
| Chevron | `Color/icon/icon` · `Border/Width/040` |
| Badge | `Color/bg/fill/fill-brand` |
| Check · on | `Color/bg/fill/fill-brand` · `Color/icon/icon-inverse` · `Border/Radius/100` |
| Check · off | `Color/border/border-inverse` · `Border/Width/050` · `Border/Radius/100` |
| Radio · on | `Color/bg/fill/fill-brand` · `Border/Width/050` |
| Switch · off | track `Color/bg/fill/fill-selected` |
| Switch · on | track `Color/bg/fill/fill-brand` · `Border/Radius/full` · knob `Color/bg/surface/surface` · `Color/border/border-secondary` · `Border/Width/050` |
| Disabled · text and artwork | `Color/text/text-disabled` · `Color/icon/icon-disabled` |
| Loading · skeletons | `Color/bg/fill/fill-selected` · `Border/Radius/100` |
| Also bound in the set | `Color/bg/fill/fill-secondary-selected` · `Color/bg/surface/surface-brand` |

## Notes from Figma

- Action navigates or triggers. Selection carries a check, radio or switch and takes a dark ring when selected.
- Leading content is none, artwork at 24, 36 or 48, or a label.
- Trailing content is none, label, badge, chevron, chevron + label, check, radio or switch.
- Chevron is for Action only.
- The switch follows Platform / Device: iOS 52x32, Android + web 37x20.
- States are enabled, disabled, focus (3px brand ring) and loading (skeletons).
- Line 2 and Line 3 show the extra text rows. Leading artwork swaps the icon.
- Label, Paragraph, Paragraph line 3, Leading label, Trailing label and Trailing paragraph set the copy.
- The tile is 164 wide and hugs its height. Set it to fill or resize it inside a grid.
- Colour, type, spacing and radius are bound to Snabbit Foundation.
- The focus and selected rings use a literal 3px because Foundation has no 3px width token.
- The outline and both rings are inside strokes that count in the layout, so a Selection tile is 4 taller than the same Action tile and a selected or focused tile 6 taller.
- The focus ring is bound to a fill token, `Color/bg/fill/fill-brand`, not to `Color/border/border-focus`.
- A disabled Check or Radio draws the same empty outline for On and Off; only the tile's ring shows that it is selected.
- The switch drawn inside the tile is not the Switch component: its Off track is `Color/bg/fill/fill-selected` and its knob has a `Color/border/border-secondary` outline and no shadow.
- Custom artwork is a 48 square in `Color/bg/fill/fill-secondary-selected` with a plain 8 radius; disabled it is `Color/bg/fill/fill-selected` with a 4 radius.
- Most Loading variants with a Badge are named `Platform / Device=Android + web`, though a badge has no platform.
- Loading with a leading Label draws a 24 square, the same as Artwork medium. Loading with a trailing Label draws blocks wider than the space beside leading artwork.
- No Pressed state is drawn.
