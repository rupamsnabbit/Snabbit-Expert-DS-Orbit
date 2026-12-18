# Star rating

Status: **Reconciled** · Source: Orbit · Figma `213:14854` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Displays a rating out of five stars, with optional leading rating and trailing count labels. Small, Medium and Large.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Star rating (`2010:330`) |
| Component set | `Star rating` (`213:14854`) · 18 variants |
| Expert examples | `2016:844` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | Small · Medium · Large | Small |
| Layout | Variant | Label leading + trailing · Label leading · 5 Stars · 4 Stars · 3 Stars · 2 Stars · 1 Star · 0 Stars | Label leading + trailing |
| Rating | Text | any text | 4.8 |
| Count | Text | any text | (2,345) |

## Rules

- **A rating is out of five.** The star layouts always draw five stars: the filled ones show the rating and the rest are outlined. Do not add or remove stars.
- **Whole stars only.** The layouts run from 0 Stars to 5 Stars in steps of one. No half star is drawn, so show a decimal rating with a label layout.
- **Use a label layout for a summary.** Label leading shows the rating number and one filled star. Label leading + trailing adds the count after it. Both are drawn at Small only.
- **Filled is `icon-rating`, empty is an outline.** A filled star is the solid star in `Color/icon/icon-rating`. An empty star is the outline star stroked in `Color/icon/icon`. Do not show an empty star as a grey solid.
- **Pick the size by the job.** Small is 16, Medium is 24 and Large is 48 per star. The gap grows with the star: `Space/050`, `Space/100` and `Space/200`.
- **0 Stars is the empty input.** It is drawn at Large only, the size with a 48 star to press. Small and Medium start at 1 Star.
- **Labels keep their text styles.** The rating is `Body/body-sm/semibold` in `Color/text/text`. The count is `Body/body-sm/default` in `Color/text/text-secondary`.

## States

| Layout | What changes |
| --- | --- |
| 5 Stars to 1 Star | That many stars, from the leading side, are the solid star in `Color/icon/icon-rating`. The rest are the outline star with a `Color/icon/icon` stroke |
| 0 Stars | All five are outline stars. Drawn at Large only |
| Label leading | The Rating text, then one solid star in `Color/icon/icon-rating`. Small only |
| Label leading + trailing | Label leading, then the Count text in `Color/text/text-secondary`. Small only |

## Sizes

| Size | Layout | Box | Star | Gap | Outline |
| --- | --- | --- | --- | --- | --- |
| Small | Label leading + trailing | 77 × 16 | 16 | `Space/050` | none |
| Small | Label leading | 36 × 16 | 16 | `Space/050` | none |
| Small | Stars | 88 × 16 | 16 | `Space/050` | 1 |
| Medium | Stars | 136 × 24 | 24 | `Space/100` | 1.5 |
| Large | Stars | 272 × 48 | 48 | `Space/200` | 3 |

The label layouts are drawn at Small only. 0 Stars is drawn at Large only. 5 Stars to 1 Star are drawn at all three sizes.

## Tokens

| Part | Token |
| --- | --- |
| Layout | `Space/050` · `Space/100` · `Space/200` |
| Stars | `Color/icon/icon-rating` · `Color/icon/icon` · `Border/Width/025` |
| Rating label | `Color/text/text` · `Body/body-sm/semibold` |
| Count label | `Color/text/text-secondary` · `Body/body-sm/default` |

## Notes from Figma

- Filled stars use icon-rating.
- The set's description says empty stars use icon-disabled. The empty stars are in fact the outline star with its stroke bound to `Color/icon/icon`, and `icon-disabled` is bound nowhere in the set.
- The outline star's stroke is bound to `Border/Width/025`, but the star is a scaled icon, so the stroke draws at 1, 1.5 and 3 at Small, Medium and Large.
- The star is the Popular choice – Star icon.
- Star sizes are Small 16, Medium 24 and Large 48.
