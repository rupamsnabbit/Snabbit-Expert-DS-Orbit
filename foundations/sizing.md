# Sizing

Sizing tokens set fixed widths and heights: control heights, avatars, thumbnails and icon containers. They share the same 4 px-based scale as spacing.

---

## Rules

- **Give every fixed dimension a token.** `Width` and `Height` primitives cover fixed dimensions; semantic `Size` tokens name the four control heights.
- **Bind control heights to `Size/control-*`.** Do not bind them to `Height` primitives; the semantic token keeps controls aligned across components.
- **Pick the control size for the context.** The label style stays the same across sizes.
- **Use the same `Width` and `Height` step for square elements.** Avatars, icon containers and thumbnails bind both dimensions to matching steps.
- **Do not use `Width` or `Height` tokens for padding or gaps.** Use `Space` tokens instead.
- **Do not bind to the private `size/*` values.** They feed the `Space`, `Width`, `Height` and `Border` tokens and are hidden from publishing.

## Choosing a token

### Control heights

| Purpose | Token | Points at | Value |
| --- | --- | --- | --- |
| Large controls: primary actions, buttons, inputs, search | `Size/control-lg` | `Height/1200` | 48 |
| Medium controls | `Size/control-md` | `Height/1000` | 40 |
| Small controls: compact buttons, chips | `Size/control-sm` | `Height/800` | 32 |
| Extra-small controls: small chips | `Size/control-xs` | `Height/600` | 24 |

### Fixed dimensions

| Purpose | Tokens | Value |
| --- | --- | --- |
| Icon container | `Width/600`, `Height/600` | 24 |
| Thumbnail | `Width/2000`, `Height/2000` | 80 |
| Service image | `Width/2400`, `Height/2400` | 96 |

Avatar sizes line up with the same steps: XSmall equals step 600 (24), Medium equals step 1200 (48) and Large equals step 1600 (64).

`Width/<step>` and `Height/<step>` share one scale of 18 steps, from 0 to 128. The full scale is in `tokens/DESIGN_TOKENS.md`.

## Examples

### Control heights

Four rows, one per `Size/control-*` token, each with a hand-built button ("Book now") and field ("Search services") whose height is bound to the token.

### Control heights in components

Text field and Button from the component library at each size, with their measured heights.

| Component | Measured height |
| --- | --- |
| Text field, Large | 56 |
| Text field, Medium | 48 |
| Text field, Small | 36 |
| Button, Medium | 48 |
| Button, Small | 36, inside a 48 frame |

Components: Text field (Large, Medium, Small) and Button (Rect, Primary, Medium and Small).

### Fixed dimensions

Icon containers, thumbnails and images bound to matching `Width` and `Height` tokens, next to three Avatars whose sizes land on the same steps. The icon container, thumbnail and service image are hand-built squares.

Components: Avatar (Expert; XSmall, Medium, Large).

### Aligning controls in a row

Controls of the same height line up without manual nudging. A Search field and a Button, both Medium, sit in one row; both are 48 high, the value of `Size/control-lg`.

Components: Search field (Medium; Label and Hint off) and Button (Rect, Primary, Medium).

### Do and don't

| | |
| --- | --- |
| Do | Bind control heights to `Size/control-*` rather than to `Height` primitives. |
| Do | Use the same `Width` and `Height` step for square elements such as avatars. |
| Don't | Use `Width` or `Height` tokens for padding or gaps. Use `Space` tokens instead. |

## In Figma

| | |
| --- | --- |
| Page | 📏 Sizing (`92123:32`) |
| Collections | *Primitive tokens* (`Width/*`, `Height/*`), *Semantic tokens* (`Size/*`) |
| Tokens | 18 width, 18 height, 4 semantic |
| Control heights | 48, 40, 32, 24 |
| Range | 0 to 128 px |
| Modes | Same values in every mode |
| Last updated, as the page states | 18 Dec 2026 |

`Width/*` and `Height/*` alias the *Private primitives* `size/*` values (one mode, hidden from publishing), which also feed the `Space` and `Border` tokens. The private scale has 27 values, including steps with no `Width` or `Height` token (1.4, 1.7, 10, 11, 13, 14, 28, 30 and 36).

## Review notes

- **Component heights do not match the Size tokens (marked Review on the page).** The `Size` tokens are 48, 40, 32 and 24. Measured on the page: Text field Large 56, Medium 48, Small 36; Button Medium 48, Small 36 inside a 48 frame. Only the 48 sizes match a `Size` token. Raise with the design system team if these components should bind `Size/control-*`.
- **Component size names and token names do not line up.** A Medium Search field and a Medium Button are 48 high, which is the value of `Size/control-lg`, not `Size/control-md`.
- **Malformed code syntax.** The code syntax of `Height/2000` reads "Height/2000var(--p-height-200)". Observed in the file and left unchanged.
- **Missing steps.** `Width` and `Height` have no 250 or 350 step, unlike `Space`.
- **Gap reference.** The four `Size/control-*` descriptions on the page end with "GAP-08". `tokens/DESIGN_TOKENS.md` carries the same descriptions without the id.

No disagreement was found between this page's values and `tokens/DESIGN_TOKENS.md`.
