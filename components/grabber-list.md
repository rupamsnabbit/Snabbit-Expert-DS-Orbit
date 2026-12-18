# Grabber - List

Status: **Reconciled** · Source: Orbit · Figma `197:6764` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A drag handle shown on reorderable list rows. Enabled and Disabled.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Grabber - List (`2010:299`) |
| Component set | `Grabber - List` (`197:6764`) · 2 variants |
| Expert examples | `2014:2656` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| State | Variant | Enabled · Disabled | Enabled |

## Rules

- **A grabber means the row can be dragged.** It is the drag handle of a reorderable list row. Do not use it as a menu icon or as decoration.
- **It sits in the trailing slot of a row.** *List item: control* nests it as `Control=Grabber`. *Menu item* nests it at the leading edge as `Layout=Grabber`. It is not placed on its own.
- **Disabled is shown by colour only.** The two bars go from `Color/icon/icon` to `Color/icon/icon-disabled`. The handle stays in place and keeps its size.
- **Keep the 24 box.** Both states are 24 × 24 with two 16 × 2 bars, `Space/100` apart. Do not resize the bars or add a third.

## States

| State | What changes |
| --- | --- |
| Enabled | Bars `Color/icon/icon` |
| Disabled | Bars `Color/icon/icon-disabled` |

## Sizes

| Part | Size |
| --- | --- |
| Box | 24 × 24 |
| Each bar | 16 × 2 |

## Tokens

| Part | Token |
| --- | --- |
| Bars · radius | `Border/Radius/full` |
| Bars · gap | `Space/100` |
| Bars · Enabled | `Color/icon/icon` |
| Bars · Disabled | `Color/icon/icon-disabled` |

## Notes from Figma

- The list grabber is a drag handle. Both states are 24 × 24.
