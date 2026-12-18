# Radio

Status: **Reconciled** · Source: Orbit · Figma `197:6757` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Selects exactly one option from a set. Selected or unselected, Enabled or Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Radio (`2010:322`) |
| Component set | `Radio` (`197:6757`) · 4 variants |
| Expert examples | `2015:4256` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Selected | Variant | True · False | True |
| State | Variant | Enabled · Disabled | Enabled |

## Rules

- **Use Radio to select exactly one option from a set.** Selecting one radio clears the others in its set. Where more than one option can be chosen, use Check.
- **A radio never stands alone.** It is always one of a set of options, and one of them is selected.
- **Selected is the brand fill with a dot.** The 20 circle takes `Color/bg/fill/fill-brand` and an 8 dot in `Color/icon/icon-brand-on-bg-fill`. Unselected is `Color/bg/surface/surface` with a `Border/Width/050` outline in `Color/border/border-selected`.
- **Keep the 24 box.** The visible circle is 20 inside a 24 frame with `Space/050` padding. Do not crop the frame to the circle.
- **Disabled keeps its value.** A disabled radio still shows whether it is selected; only the colours change to the disabled tokens.
- **Do not recolour it.** A radio is brand or neutral. It does not show success, warning or error.

## States

| State | What changes |
| --- | --- |
| Selected=True · Enabled | Circle `Color/bg/fill/fill-brand`, dot `Color/icon/icon-brand-on-bg-fill`. No outline |
| Selected=True · Disabled | Circle `Color/bg/fill/fill-brand-disabled`, dot `Color/icon/icon-brand-on-bg-fill-disabled` |
| Selected=False · Enabled | Circle `Color/bg/surface/surface` with a `Border/Width/050` inside outline in `Color/border/border-selected`. No dot |
| Selected=False · Disabled | Circle `Color/bg/surface/surface-disabled`, outline `Color/border/border-disabled` |

## Tokens

| Part | Token |
| --- | --- |
| Container · padding | `Space/050` |
| Outer · shape | `Border/Radius/full` · `Border/Width/050` |
| Outer · fill | `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-brand-disabled` · `Color/bg/surface/surface` · `Color/bg/surface/surface-disabled` |
| Outer · stroke | `Color/border/border-selected` · `Color/border/border-disabled` |
| Dot | `Color/icon/icon-brand-on-bg-fill` · `Color/icon/icon-brand-on-bg-fill-disabled` |

## Notes from Figma

- The set is Selected (True / False) × State.
- Every variant is 24 × 24: a 20 × 20 circle inside `Space/050` padding, with an 8 × 8 dot when selected.
