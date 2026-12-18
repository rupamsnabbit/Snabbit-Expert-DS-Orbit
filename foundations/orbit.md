# Orbit foundations

The Orbit foundation library is the source of truth for colour, typography, spacing, sizing, borders, elevation and layout in the Snabbit Expert app. This page explains what it contains and how to use it.

---

## What foundations are

Foundations are the core visual rules and design decisions that establish consistency across Snabbit products. They sit underneath every component: when a component binds a colour, a spacing value or a text style, it binds to something defined here, so a change in the foundation file reaches every product screen.

| Building block | What it is |
| --- | --- |
| Tokens | Variables that store a single decision: a colour, a size, a font. |
| Styles | Text, effect, grid and paint styles that combine tokens into ready-to-use presets. |
| Modes | One design, more than one resolved look. This repository documents the Snabbit Expert mode. Orbit also has a Snabbit Consumer mode; it is not in this repository. |

## Rules

- **Use existing foundation tokens and styles.** Every colour, space, size, radius, shadow and text setting should come from this library.
- **Prefer semantic tokens when defining UI properties.** `Color/bg/surface/surface`, `Color/text/text`, `Space/card-padding` and `Border/border-radius-card` describe intent and survive future changes.
- **Follow the existing modes.** Set explicit modes on a frame to preview Expert. Never fork a design per mode.
- **Avoid hardcoding values when an existing token is available.** A raw colour code or pixel value will not update when the system changes.
- **Do not introduce duplicate tokens.** If two names would hold the same decision, use the one that exists.
- **Use existing typography and elevation styles.** Apply the text styles and the `Shadow/*` effect styles instead of local font or shadow settings.
- **If a required foundation is missing, raise it for review.** Do not create a new token or style yourself. Document the need and the components affected, and raise it with the design system team.

## Choosing a token

Work down the list and stop at the first match.

| Step | Question | What to do |
| --- | --- | --- |
| 1 | Is there a semantic token for this purpose? | Use it. Example: `Color/bg/fill/fill-brand` for a primary button. |
| 2 | Is there a style for it? | Use the text, effect or grid style. |
| 3 | Is it spacing, sizing or a radius with no semantic token? | Bind the published primitive: `Space/*`, `Width/*`, `Height/*`, `Border/Radius/*`, `Border/Width/*`. |
| 4 | Still nothing fits? | Raise it for review. Colour, typography and layout primitives are hidden from publishing and must not be bound directly. |

## How the layers connect

Values flow from left to right. Designers work with the last three layers.

| Layer | What it holds |
| --- | --- |
| 1. Private primitives | Raw numbers, sizes and font names. One mode. Hidden. |
| 2. Primitive tokens | Colour ramps, typography, space, width, height, border, layout. A value per mode. |
| 3. Semantic tokens | Purpose-named colour, space, radius, width and size. A value per mode. |
| 4. Styles | Text, effect, grid and paint styles. Built from tokens. |
| 5. Components | The component library. Components bind semantic tokens and styles only. |

| Collection | Modes | Published |
| --- | --- | --- |
| *Primitive tokens* | Snabbit Expert, Snabbit Consumer | Partly. Color, Typography and Layout are hidden. |
| *Semantic tokens* | Snabbit Expert, Snabbit Consumer | Yes |
| *Private primitives* | One mode | No |

## Foundation categories

Each category has its own page in Figma with the same layout: header, Examples on the left, Foundations on the right.

| Category | Covers | In this repository |
| --- | --- | --- |
| Color | Primitive ramps, semantic bg, surface, fill, text, icon, border, gradient | `foundations/color.md` |
| Typography | Typeface, text styles, typography primitives | `foundations/typography.md` |
| Spacing | Padding and gap scale, semantic spacing | `foundations/spacing.md` |
| Sizing | Width and height scale, control heights | `foundations/sizing.md` |
| Border & radius | Radius scale, border widths, component radius | `foundations/border-radius.md` |
| Elevation | The five shadow styles | `foundations/elevation.md` |
| Grid & layout | Breakpoint column grids and base grids | `foundations/grid-layout.md` |

Iconography has no dedicated foundation tokens. Icon colours are the semantic `Color/icon/*` tokens (see `foundations/color.md`) and the icon sets live on the Icons page of the component library (see `foundations/icons.md`).

The token values themselves are in `tokens/DESIGN_TOKENS.md`.

## Previewing Snabbit Expert

Select a frame, open the Appearance section and set the mode for both *Primitive tokens* and *Semantic tokens* to Snabbit Expert. Text styles switch to Outfit and neutrals become cooler greys.

## Reading the examples

Examples use instances from the component library wherever a matching component exists. Frames that only visualise a token (padding areas, spacing bars, radius squares) stay hand-built and bound to the token.

| Label on an example | Meaning |
| --- | --- |
| Components | Names the components and variants used in that example. |
| Review | Marks a place where a component binds a different token from the one the foundation defines. Nothing was changed; raise it with the design system team. |

Each foundation file in this repository carries those places in its own `## Review notes`.

## In Figma

| | |
| --- | --- |
| File | *Snabbit ODS Foundation* (`HqlaXmjuvpwWgwDczq7QnB`) |
| Page | 📘 Getting started (`92123:31`) |
| Collections | *Private primitives*, *Primitive tokens*, *Semantic tokens* |
| Modes | Snabbit Expert (documented here) and Snabbit Consumer |
| Other pages in the file | 🚧 Local components: documentation helpers (`.token`, `.frame-header`, `.change-type`, `.color-detail`), not for product use. 🗄 Archive: the previous foundation documentation frames, kept unchanged for reference. |
| Last updated, as the page states | 18 Dec 2026 |

Counts read from the file's variables and styles on 2026-12-18:

| | Count |
| --- | --- |
| *Primitive tokens* | 439 variables |
| *Semantic tokens* | 144 variables |
| *Private primitives* | 117 variables |
| Text styles | 31 |
| Effect styles | 5 |
| Grid styles | 9 |
| Paint styles | 2 |

## Review notes

Places where the Getting started page's text disagrees with the file's own variables and styles. Recorded as found, not fixed.

- **Effect styles.** The page says "9 effect" styles and describes Elevation as "Shadow styles from 01dp to 24dp". The file has five effect styles, `Shadow/lowest`, `Shadow/low`, `Shadow/mid`, `Shadow/high` and `Shadow/highest`. The Elevation page itself says five.
- **Effect style name.** Rule 6 on the page tells designers to apply "Elevations/*" effect styles. No style has that name. The effect styles are `Shadow/*`; `Elevation/*` is the name of the variables those styles read from.
- **Style total.** The page says 51 styles (31 text, 9 effect, 9 grid, 2 paint). With five effect styles the total is 47.
- **Variable totals.** The page says 658 variables: 425 in *Primitive tokens*, 116 in *Semantic tokens*, 117 in *Private primitives*. The file has 439, 144 and 117, a total of 700. The differences are the 14 `Shadow/Offset/*` and `Shadow/Blur/*` primitives and the 28 `Elevation/*` semantic variables that the Elevation page documents.
- **Library name.** The page calls the component library "Snabbit Components Final" in three places and "Snabbit ODS Components" in one. `tokens/DESIGN_TOKENS.md` records the file as *Snabbit ODS Components*.
- **Private primitives.** The page notes that 116 of the 117 private variables are hidden and one, a string variable named "inter", is visible. No text style uses it.
- **Number of icon sets.** The page says 320 icon sets live on the Icons page of the component library. This was not checked against that file here.
