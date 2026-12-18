# Button group

Status: **Reconciled** · Source: Orbit · Figma `213:15259` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A row of 2 to 6 Secondary buttons for choosing between related options, with one button shown as the active selection. Pill or Rect shape, Medium or Small size.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Button group (`2010:289`) |
| Component set | `Button group` (`213:15259`) · 4 variants |
| Expert examples | `2014:909` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Shape | Variant | Pill · Rect | Pill |
| Size | Variant | Medium · Small | Medium |
| Button 1 to Button 6 | Boolean | true · false | true |

## Rules

- **Use it to choose between related options.** The group is a row of Buttons where one is shown as the current selection. It is not a row of separate actions.
- **2 to 6 buttons.** Button 1 to Button 6 switch each button on or off. Do not show one button alone, and do not add a seventh.
- **One button is Active.** The selected option is the Button in its Active state, `Color/bg/fill/fill-brand` with `Color/text/text-inverse`. Figma draws Button 3 as the selected one; set the state on whichever button is selected.
- **Every button is a Secondary Button.** The group nests the Button component: same appearance, shape and size for all of them. Do not mix Pill and Rect, or Medium and Small, in one group.
- **Space the buttons with `Space/button-group-gap`.** The gap is its own token so every group moves together. Do not use a plain `Space` value in its place.
- **Each button hugs its label.** Pill and Rect are both intrinsic width inside a group, so the group's width follows its labels.
- **Small keeps the 48 box.** A Small group is still 48 high: each button is 36 high with `Space/150` above and below.

## States

| State | What changes |
| --- | --- |
| Default button | `Color/bg/fill/fill-secondary`, label `Color/text/text` |
| Active button (the selection) | `Color/bg/fill/fill-brand`, label `Color/text/text-inverse` |
| Pressed button | From Button: `Color/bg/fill/fill-secondary-selected` |

## Sizes

Drawn with all six buttons shown.

| Size | Box |
| --- | --- |
| Medium | 642 × 48 |
| Small | 577 × 48 |

## Tokens

| Part | Token |
| --- | --- |
| Gap between buttons | `Space/button-group-gap` |
| Button · shape | Pill `Border/border-radius-button-full` · Rect `Border/border-radius-button` |
| Button · fill | `Color/bg/fill/fill-secondary` · active button `Color/bg/fill/fill-brand` |
| Button · label colour | `Color/text/text` · active button `Color/text/text-inverse` |
| Button · label style | Medium `Heading/heading-md` · Small `Heading/heading-sm` |
| Button · padding | Medium `Space/350` · `Space/400` · Small `Space/250` · `Space/400` with `Space/150` on each button's outer frame |

## Notes from Figma

- The group is 2 to 6 Secondary Buttons, nested instances of the Button, spaced with `Space/button-group-gap`.
- Button 3 is shown in the Active state as the selected option. Swap any button's state per instance.
- The Rect group uses the Rect Button at intrinsic width. The Button set itself draws Rect at Fixed width only.
- The default labels are "Option 1" to "Option 6".
