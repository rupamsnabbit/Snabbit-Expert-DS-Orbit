# Check

Status: **Reconciled** · Source: Orbit · Figma `197:6746` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A checkbox for selecting one or more options. Checked, Unchecked, Indeterminate and Preselected, each Enabled or Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Check (`2010:291`) |
| Component set | `Check` (`197:6746`) · 8 variants |
| Sub-components | `Minus` (`197:6701`) · icon component, 16 × 16 |
| Expert examples | `2014:1119` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Selected | Variant | Checked · Unchecked · Indeterminate · Preselected | Checked |
| State | Variant | Enabled · Disabled | Enabled |

Every variant is 24 × 24: a 20 × 20 box inside `Space/050` padding.

## Rules

- **Use Check to select one or more options.** Each check is independent of the others. Where exactly one option can be chosen, use Radio.
- **A check does not act on its own.** It records a choice. A setting that takes effect the moment it is pressed is a Switch.
- **Indeterminate is a third value, not an error.** It is the Minus mark on the brand fill, for a check whose value is neither fully Checked nor Unchecked.
- **Preselected has no box.** It is the tick alone in `Color/icon/icon-brand`. Do not draw a box or an outline behind it.
- **Keep the 24 box.** The visible box is 20 inside a 24 frame with `Space/050` padding. Do not crop the frame to the box.
- **Checked is brand, Unchecked is an outline.** Checked and Indeterminate take `Color/bg/fill/fill-brand`. Unchecked is `Color/bg/surface/surface` with a `Border/Width/050` outline in `Color/border/border-selected`. Do not recolour a check to show success or error.
- **Disabled keeps its value.** A disabled check still shows Checked, Unchecked, Indeterminate or Preselected; only the colours change to the disabled tokens.
- **It sits in a row.** In lists the check is the artwork or control of a list item, and the row's text is its label. Button dock's Accessory view is such a row.

## States

| State | What changes |
| --- | --- |
| Checked · Enabled | Box `Color/bg/fill/fill-brand`, tick `Color/icon/icon-inverse` |
| Checked · Disabled | Box `Color/bg/fill/fill-brand-disabled`, tick `Color/icon/icon-brand-on-bg-fill-disabled` |
| Unchecked · Enabled | Box `Color/bg/surface/surface` with a `Border/Width/050` inside outline in `Color/border/border-selected`. No mark |
| Unchecked · Disabled | Box `Color/bg/surface/surface-disabled`, outline `Color/border/border-disabled` |
| Indeterminate · Enabled | Box `Color/bg/fill/fill-brand`, Minus `Color/icon/icon-inverse` |
| Indeterminate · Disabled | Box `Color/bg/fill/fill-brand-disabled`, Minus `Color/icon/icon-brand-on-bg-fill-disabled` |
| Preselected · Enabled | No box. Tick `Color/icon/icon-brand` |
| Preselected · Disabled | No box. Tick `Color/icon/icon-disabled` |

## Tokens

| Part | Token |
| --- | --- |
| Outer frame | padding `Space/050` |
| Box · shape | `Border/Radius/100` |
| Checked and Indeterminate · Enabled | box `Color/bg/fill/fill-brand` · mark `Color/icon/icon-inverse` |
| Checked and Indeterminate · Disabled | box `Color/bg/fill/fill-brand-disabled` · mark `Color/icon/icon-brand-on-bg-fill-disabled` |
| Unchecked · Enabled | box `Color/bg/surface/surface` · `Color/border/border-selected` · `Border/Width/050` |
| Unchecked · Disabled | box `Color/bg/surface/surface-disabled` · `Color/border/border-disabled` · `Border/Width/050` |
| Preselected · Enabled | mark `Color/icon/icon-brand` |
| Preselected · Disabled | mark `Color/icon/icon-disabled` |
| Minus icon (the component on its own) | `Color/icon/icon` |
| Tick | `Simple check`, Solid, Small (20 × 20) |

## Notes from Figma

- Check is the checkbox. The set is Selected by State.
- The set's description says "Selected Checked/Unchecked × State". It leaves out Indeterminate and Preselected, which are both drawn.
- Figma does not say when Preselected is used.
- Minus is a 16 px (X Small) icon. Its description says it is used by Stepper; the page says it is the Indeterminate mark. It is used for both.
