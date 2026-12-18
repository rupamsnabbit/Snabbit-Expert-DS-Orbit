# Color

Colour gives Snabbit products their identity, communicates status and builds hierarchy. Every colour comes from a 16-step primitive ramp and is applied through purpose-named semantic tokens.

---

## Rules

- **Design with semantic tokens.** Primitive tokens hold the raw palette; semantic tokens alias them, and components and screens bind to semantic tokens only.
- **Apply a semantic token to every UI property.** Each element names its purpose (`Color/bg/surface/surface`, `Color/text/text`, `Color/border/border`, `Color/bg/fill/fill-brand`), not its colour.
- **Do not bind to primitive ramps.** Ramps such as `Color/Primary/10` or `Color/Neutral/13` are hidden from publishing for this reason; they exist only to feed semantic tokens.
- **Do not hardcode colour values.** Do not create a new colour token either without raising it for review.
- **Use `Color/text/text` and `Color/text/text-secondary` for most content.** Inverse tokens are for content placed on `Color/bg/bg-inverse` or `Color/bg/fill/fill-inverse`.
- **Pair status tokens by emphasis.** Low emphasis sits on a `Color/bg/surface/surface-*` token with the matching `Color/text/text-*`; high emphasis sits on a `Color/bg/fill/fill-*` token with the matching `*-on-bg-fill` text and icon tokens.
- **On `Color/bg/fill/fill-warning` use dark text and icons.** Use `Color/text/text` and `Color/icon/icon`; `Color/text/text-warning-on-bg-fill` does not meet contrast on `Color/Status/Warning/6`.
- **Put `Color/bg/overlay` behind sheets and modals.** It is the scrim behind bottom sheets, modals and action sheets.
- **Check the design in each mode before handoff.** Semantic names never change between modes; set explicit modes on the frame to preview Expert (see `foundations/orbit.md`).

## Choosing a token

### By group

| Purpose | Token group | Count |
| --- | --- | --- |
| Page-level backgrounds and the modal scrim | `Color/bg/bg`, `Color/bg/bg-inverse`, `Color/bg/overlay` | 3 |
| Containers that hold content: cards, sheets, banners and selected rows | `Color/bg/surface/*` | 14 |
| Solid fills for interactive elements: buttons, tags, toggles and high-emphasis status | `Color/bg/fill/*` | 19 |
| Text colours, including links and `*-on-bg-fill` text for use on solid fills | `Color/text/*` and `Color/text/link/*` | 24 |
| Icon colours, including `*-on-bg-fill` icons for status fills and the rating star | `Color/icon/*` | 22 |
| Strokes and dividers. The `*-strong` tokens are visible outlines for input validation states | `Color/border/*` | 16 |
| Gradient stops used by the two brand gradient paint styles | `Color/gradient/*` | 4 |

### Text and icons

| Purpose | Token |
| --- | --- |
| Most content | `Color/text/text` |
| Supporting content | `Color/text/text-secondary` |
| Disabled text | `Color/text/text-disabled` |
| Inline link | `Color/text/link/link` |
| Text on `Color/bg/bg-inverse` or `Color/bg/fill/fill-inverse` | `Color/text/text-inverse` |
| Supporting text on an inverse background | `Color/text/text-inverse-secondary` |
| Link on an inverse background | `Color/text/link/link-inverse` |
| Icon on a brand fill (primary button, brand banners) | `Color/icon/icon-brand-on-bg-fill` |
| Icon on a disabled brand fill | `Color/icon/icon-brand-on-bg-fill-disabled` |
| Filled star in a rating | `Color/icon/icon-rating` |
| Icon on a status fill (high-emphasis banners, badges, tags) | `Color/icon/icon-<status>-on-bg-fill`, mirroring `Color/text/text-<status>-on-bg-fill` |

### Status

The seven statuses are info, success, caution, warning, critical, emphasis and bonus.

| Emphasis | Background | Text | Icon |
| --- | --- | --- | --- |
| Low | `Color/bg/surface/surface-<status>` | `Color/text/text-<status>` | `Color/icon/icon-<status>` |
| High | `Color/bg/fill/fill-<status>` | `Color/text/text-<status>-on-bg-fill` | `Color/icon/icon-<status>-on-bg-fill` |
| High, warning only | `Color/bg/fill/fill-warning` | `Color/text/text` | `Color/icon/icon` |

There is no `Color/icon/icon-warning-on-bg-fill` token.

### Interactive fills

| Purpose | Token |
| --- | --- |
| Primary button fill | `Color/bg/fill/fill-brand` |
| Pressed fill for destructive buttons | `Color/bg/fill/fill-critical-selected` |

### Borders on inputs

The foundation defines these border tokens for input states:

| Purpose | Token |
| --- | --- |
| Keyboard focus ring | `Color/border/border-focus`, with `Border/border-width-focus` |
| Visible outline for error or invalid inputs | `Color/border/border-critical-strong` |
| Visible outline for success or valid inputs | `Color/border/border-success-strong` |
| The remaining states | `Color/border/border-secondary`, `Color/border/border-selected`, `Color/border/border-disabled` |

The page does not say which of the last three belongs to which state, and the Text field component does not bind any of these today; see Review notes.

### Gradients

| Purpose | Style | Built from |
| --- | --- | --- |
| Brand gradient, horizontal | `Gradient/brand-horizontal` | `Color/gradient/brand-horizontal/step-1`, `Color/gradient/brand-horizontal/step-2` |
| Brand gradient, vertical | `Gradient/brand-vertical` | `Color/gradient/brand-vertical/step-1`, `Color/gradient/brand-vertical/step-2` |

Every token, what it points at and its Expert value are in `tokens/DESIGN_TOKENS.md`.

## How colour tokens are structured

Two variable collections, each with a value per mode. Semantic tokens alias primitives; components and screens bind to semantic tokens only.

| Step | Example | Note |
| --- | --- | --- |
| Primitive token | `Color/Primary/10` | Raw value. Hidden from publishing. |
| Semantic token | `Color/bg/fill/fill-brand` | Purpose. Aliases `Color/Primary/10`. |
| Applied in UI | Primary button fill | Components bind the semantic token. |

| Collection | Groups | Tokens | Published |
| --- | --- | --- | --- |
| *Primitive tokens*, Color | Primary, Neutral, Black (alpha), White (alpha), and Status: Info, Success, Caution, Warning, Critical, Emphasis, Bonus | 176, in 11 ramps of 16 steps | No, hidden |
| *Semantic tokens*, Color | bg, surface, fill, overlay, text, link, icon, border, gradient | 102 | Yes |

### What Expert resolves to

- Expert uses the cooler-grey Neutral ramp. Brand, status, Black and White ramps are the same in every mode.
- `Color/text/text` points at `Color/Neutral/14` and `Color/text/text-secondary` at `Color/Neutral/12` in Expert. These two are the only semantic aliases that differ by mode.
- The Expert typeface is Outfit (see `foundations/typography.md`).
- Orbit also has a Snabbit Consumer mode with its own neutral values; it is not in this repository.

## Examples

### Semantic colour in a product surface

A booking card built only from semantic tokens. The card frame binds `Color/bg/bg`, `Color/bg/surface/surface`, `Color/border/border`, `Color/text/text`, `Color/text/text-secondary`, `Color/text/link/link` and `Border/border-radius-card`.

Components: Button (Rect, Primary and Secondary, Medium) and Tag (Display, Secondary, Green). The tokens listed are the ones the card frame binds itself; the components carry their own brand fill, secondary fill and status tokens.

### Modes

The same booking card in two frames with explicit modes on both collections. The Button and Tag instances inherit the explicit mode set on each preview frame. Semantic names never change.

### Text and icon hierarchy

Two panels. On a surface: `Color/text/text`, `Color/text/text-secondary`, `Color/text/text-disabled` and `Color/text/link/link`. On an inverse background: `Color/text/text-inverse`, `Color/text/text-inverse-secondary` and `Color/text/link/link-inverse`.

### Status colours

One row per status, each with a low-emphasis and a high-emphasis Tag, then two Banners: a low-emphasis positive one ("Booking confirmed") and a high-emphasis negative one ("Payment failed"). The high-emphasis warning Tag carries dark text and icon. Bonus has no Tag colour, so its row stays a token sample: `Color/bg/surface/surface-bonus` with `Color/text/text-bonus`, and `Color/bg/fill/fill-bonus` with `Color/text/text-bonus-on-bg-fill`.

Components: Tag (Display, Secondary and Primary, Small) and Banner (Low Positive, High Negative).

### Input states

Text field (Medium; Label and Hint off) in each state, labelled with the colour tokens its field shell binds today.

| State | What the component binds |
| --- | --- |
| Enabled | Fill `Color/bg/fill/fill-secondary`, no stroke |
| Hover or pressed | Fill `Color/bg/fill/fill-selected`, no stroke |
| Focus | Stroke `Color/bg/fill/fill-brand` |
| Error | Stroke `Color/bg/fill/fill-critical` |
| Success | Stroke `Color/bg/fill/fill-success` |
| Disabled | Fill `Color/bg/surface/surface-disabled`, no stroke |

### Overlay and brand gradient

A Modal sheet (Artwork none) over a `Color/bg/overlay` scrim, and two swatches for `Gradient/brand-horizontal` and `Gradient/brand-vertical`.

### Do and don't

| | |
| --- | --- |
| Do | Apply semantic tokens (surface, text, border, brand fill and so on) to every UI property. |
| Do | Check designs in each mode before handoff. |
| Don't | Bind components to primitive ramps such as `Color/Primary/10` or `Color/Neutral/13`. They are hidden from publishing for this reason. |
| Don't | Hardcode colour values or create a new colour token without raising it for review. |

## In Figma

| | |
| --- | --- |
| Page | 🌈 Color (`2989:2`) |
| Collections | *Primitive tokens*, *Semantic tokens* |
| Tokens | 176 primitive, 102 semantic |
| Styles | 2 gradient paint styles: `Gradient/brand-horizontal`, `Gradient/brand-vertical` |
| Modes | Snabbit Expert (documented here) and Snabbit Consumer |
| Last updated, as the page states | 18 Dec 2026 |

## Review notes

- **Text field outlines (marked Review on the page).** The foundation defines `Color/border/border-secondary`, `Color/border/border-selected`, `Color/border/border-focus` (with `Border/border-width-focus`), `Color/border/border-critical-strong`, `Color/border/border-success-strong` and `Color/border/border-disabled` for input states. The Text field component outlines with `Color/bg/fill/fill-brand`, `Color/bg/fill/fill-critical` and `Color/bg/fill/fill-success` instead, and uses fills rather than borders for Enabled, Hover and Disabled.
- **Warning on a fill (GAP-07, pending a design decision).** `Color/text/text-warning-on-bg-fill` does not meet contrast on `Color/Status/Warning/6`, the value of `Color/bg/fill/fill-warning`.
- **Gradient stops.** The page's paint style table lists the stops of both styles as "gradient/brand-horizontal/step-2 → gradient/brand-horizontal/step-1", including for `Gradient/brand-vertical`. `tokens/DESIGN_TOKENS.md` records each style running from its own step-1 (`Color/Primary/6`) to step-2 (`Color/Primary/10`). All four steps resolve to the same two colours, so the result looks the same, but the page's stop names and order do not match.
- **Bonus has no Tag colour.** The status example cannot show a Bonus Tag; its row is a hand-built token sample.
- **Code syntax for Bonus.** Some bonus tokens carry a code syntax that still says "magic" (for example on `Color/bg/surface/surface-bonus`, `Color/bg/fill/fill-bonus`, `Color/text/text-bonus` and `Color/icon/icon-bonus`), while `Color/icon/icon-bonus-on-bg-fill` says "bonus". `Color/text/link/link-inverse` shows no code syntax, and `Color/bg/fill/fill-secondary-selected` reuses the code syntax of `Color/bg/fill/fill-secondary`.
- **Gap references.** Several token descriptions on the page end with a gap id (GAP-03, 04, 05, 10, 11, 13, 14, 16). `tokens/DESIGN_TOKENS.md` carries the same descriptions without the ids.
- **Ramp table.** The page's primitive ramp table shows Consumer values, with Expert shown only for Neutral. The Expert values for every ramp are in `tokens/DESIGN_TOKENS.md`.
