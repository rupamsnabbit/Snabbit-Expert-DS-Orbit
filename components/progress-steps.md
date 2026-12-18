# Progress steps

Status: **Reconciled** · Source: Orbit · Figma `217:15195` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Shows where the user is in a multi-step flow. It is drawn as horizontal numbered steps or as a vertical list of bulleted or numbered steps, with up to eight steps.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Progress steps (`2010:321`) |
| Component set | `Progress steps` (`217:15195`) · 3 variants |
| Sub-components | `Progress steps element - horizontal` (`217:14873`) · 18 variants<br>`Progress steps element - vertical` (`216:15399`) · 46 variants |
| Expert examples | `2015:4019` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Horizontal · Vertical | Horizontal |
| Sublayout | Variant | Numbered · Bullets | Numbered |
| Step 3 | Boolean | true · false | true |
| Step 4 | Boolean | true · false | false |
| Step 5 | Boolean | true · false | false |
| Step 6 | Boolean | true · false | false |
| Step 7 | Boolean | true · false | false |
| Step 8 | Boolean | true · false | false |

Three combinations are drawn: Horizontal + Numbered, Vertical + Bullets and Vertical + Numbered.

### Progress steps element - horizontal

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Layout | Variant | Leading · Trailing | Leading |
| Progress | Variant | Not started · In progress · Completed | Not started |
| Active | Variant | False · True | False |
| Enabled | Variant | True · False | True |
| Label bottom | Boolean | true · false | true |
| Label | Text | any text | Name of step |
| Number | Text | any text | 2 |

### Progress steps element - vertical

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Standard · Compact | Standard |
| Artwork | Variant | Artwork small · Artwork x small · Artwork none · Artwork medium · Artwork large | Artwork small |
| Layout | Variant | Simple · Label trailing · Chevron · Icon buttons · Text button · Chevron + Label trailing | Simple |
| Line 3 | Boolean | true · false | false |
| Label | Text | any text | Label |
| Paragraph | Text | any text | Paragraph |
| Number | Text | any text | 2 |

## Rules

- **Use it to show where the user is in a flow with named steps.** Each step has a marker and a label. For a count of steps with no names, use *Progress bar - Stepped*.
- **Two to eight steps.** Step 1 and Step 2 are always present, and Step 3 to Step 8 are switched on to set the count.
- **Three compositions are drawn.** Horizontal + Numbered, Vertical + Bullets and Vertical + Numbered. There is no horizontal bulleted row.
- **Horizontal: the first step is Leading, every other step is Trailing.** A Trailing step carries the connector line that leads into its node, and the Trailing steps share the width equally. A step never has a line after it.
- **Horizontal: started is dark, not started is light.** In progress and Completed both take `Color/bg/fill/fill-inverse` for the node and its line; Not started takes `Color/bg/fill/fill-secondary`. A completed node swaps its number for the Simple check icon.
- **Horizontal: only one step is Active.** Active adds a `Border/Width/050` ring in `Color/icon/icon-brand` outside the node. It marks the step the user is on, so it goes on a single step.
- **Horizontal: a disabled step is never Active.** `Enabled=False` is drawn for each Progress value with `Active=False` only. Node and line take `Color/bg/fill/fill-disabled`, number and label `Color/text/text-disabled`.
- **Horizontal: the label is one short line.** It is `Body/body-sm/medium`, 120 wide and centred under the 36 node, so it overhangs the node on both sides. Leave that room at the two ends of the row, or switch `Label bottom` off.
- **Vertical: the marker says what kind of list it is.** Bullets uses the x small dot and Numbered uses the large numbered circle, both `Color/bg/fill/fill-inverse`. Use one marker size down the whole list.
- **Vertical: Standard has a paragraph, Compact has the label only.** A Standard row is 66 high with `Body/body-lg/semibold` over `Body/body-md/default`; a Compact row is 40 high. Trailing actions are Orbit Buttons, the Pill Secondary Small text button or Circle icon buttons, and need a Standard row.

## States

### Progress steps element - horizontal

| State | What changes |
| --- | --- |
| Progress=Not started | Node and line `Color/bg/fill/fill-secondary`; number and label `Color/text/text-secondary` |
| Progress=In progress | Node and line `Color/bg/fill/fill-inverse`; number `Color/text/text-inverse`; label `Color/text/text` |
| Progress=Completed | As In progress, with the number replaced by the Simple check icon in `Color/icon/icon-inverse` at `Border/Width/025` |
| Active=True | Adds a `Border/Width/050` outside stroke in `Color/icon/icon-brand` to the node. Fill, number and label stay as the Progress value sets them |
| Enabled=False | Node and line `Color/bg/fill/fill-disabled`; number and label `Color/text/text-disabled`; check icon `Color/icon/icon-disabled` |
| Label bottom=false | The label under the node is hidden |

### Progress steps element - vertical

The vertical element has no progress, active or disabled state. Rail and marker are `Color/bg/fill/fill-inverse` on every row.

| Value | What changes |
| --- | --- |
| Size=Standard | Row 66 high, text padded by `Space/400`, Label and Paragraph shown |
| Size=Compact | Row 40 high, text padded by `Space/300`, Label only |
| Artwork=Artwork none | Rail with no marker |
| Artwork=Artwork x small | A 6 dot in `Color/bg/fill/fill-inverse` |
| Artwork=Artwork small | A 10 ring: `Color/bg/surface/surface` with a `Border/Width/050` stroke in `Color/icon/icon` |
| Artwork=Artwork medium | A 16 icon in `Color/icon/icon` |
| Artwork=Artwork large | A 36 circle in `Color/bg/fill/fill-inverse` with the number in `Color/text/text-inverse`; the rail column widens from 24 to 48 |

## Sizes

| Component | Variant | Box |
| --- | --- | --- |
| Progress steps | Horizontal · Numbered | 796 × 56 |
| Progress steps | Vertical · Bullets | 375 × 146 |
| Progress steps | Vertical · Numbered | 375 × 198 |
| Element - horizontal | Layout=Leading | 36 × 56 |
| Element - horizontal | Layout=Trailing | 130 × 56 |
| Element - vertical | Size=Standard | 375 × 66 |
| Element - vertical | Size=Compact | 375 × 40 |

## Tokens

### Progress steps element - horizontal

| Part | Token |
| --- | --- |
| Container · gap | `Space/100` |
| Node · shape | `Border/Radius/full` · `Border/Width/050` |
| Node · fill | `Color/bg/fill/fill-inverse` · `Color/bg/fill/fill-secondary` · `Color/bg/fill/fill-disabled` |
| Node · stroke | `Color/icon/icon-brand` |
| Number | `Body/body-sm/semibold` · `Color/text/text-inverse` · `Color/text/text-secondary` · `Color/text/text-disabled` |
| Check icon | `Border/Width/025` · `Color/icon/icon-inverse` · `Color/icon/icon-disabled` |
| Line | `Color/bg/fill/fill-inverse` · `Color/bg/fill/fill-secondary` · `Color/bg/fill/fill-disabled` |
| Label | `Body/body-sm/medium` · `Color/text/text` · `Color/text/text-secondary` · `Color/text/text-disabled` |

### Progress steps element - vertical

| Part | Token |
| --- | --- |
| Content frame · spacing | `Space/300` |
| Top line · Bottom line · Line | `Color/bg/fill/fill-inverse` |
| Marker · shape | `Border/Radius/full` · `Border/Width/050` |
| Marker · fill | `Color/bg/fill/fill-inverse` · `Color/bg/surface/surface` |
| Marker · stroke | `Color/icon/icon` |
| Marker icon | `Color/icon/icon` |
| Number | `Body/body-sm/semibold` · `Color/text/text-inverse` |
| Text frame · spacing | `Space/050` · `Space/300` · `Space/400` |
| Label leading · Label trailing | `Body/body-lg/semibold` · `Color/text/text` |
| Paragraph leading · Paragraph trailing · Line 3 | `Body/body-md/default` · `Color/text/text-secondary` |
| Trailing text · gap | `Space/050` |
| Control frame · spacing | `Space/200` |
| Chevron | `Border/Width/025` · `Color/icon/icon-secondary` |
| Action · spacing | `Space/150` |
| Button | `Color/bg/fill/fill-secondary` · `Border/border-radius-button-full` · `Space/250` · `Space/400` |
| Button label | `Heading/heading-sm` · `Color/text/text` |
| Cell divider | `Border/Width/025` · `Color/border/border` |

### Progress steps

The set composes the two elements above and carries their tokens.

| Part | Token |
| --- | --- |
| Step 1 to Step 8 · spacing | `Space/100` |

## Notes from Figma

- Horizontal (Numbered) composes `Progress steps element - horizontal`. Vertical (Bullets or Numbered) composes `Progress steps element - vertical`.
- Toggle Step 3 to Step 8 to set the number of steps.
- Horizontal element: a 36 node that is `fill-inverse` when started or completed, `fill-secondary` when not started and `fill-disabled` when disabled. The Trailing layout adds a leading connector line.
- Horizontal element: Completed uses the Simple check icon (Outline, X Small).
- Horizontal element: the description says Active adds a "border-brand" ring. The ring is bound to `Color/icon/icon-brand`, an icon token used as a stroke, at `Border/Width/050` outside the node.
- Vertical element: a path rail in `fill-inverse` with a marker. The marker is none, an x small dot, a small ring, a medium icon or a large numbered circle.
- Vertical element: Standard shows Label and Paragraph. Compact shows Label only.
- Vertical element: trailing controls reuse the Button (Circle icon-only, Pill text) and the Divider / Cell component.
- Horizontal element: 18 of the 24 combinations are drawn. `Enabled=False` exists only with `Active=False`.
- Horizontal element: In progress and Completed share every colour and differ only by number or check.
- Vertical element: 46 variants. Compact is not drawn with Icon buttons or Text button, and Artwork large is drawn in Standard only.
- Vertical element: it has no state for a completed, current or upcoming step, so a vertical list cannot show how far the user has got. The rail also runs above the first marker and below the last one.
- In both vertical compositions Step 3 is the row with the Text button; the other steps are Simple. In Vertical + Bullets Step 3 is Standard and the other steps are Compact.
- The Vertical + Bullets example in the default set uses the labels "Create account", "Verify payment" and "Schedule appointment".
