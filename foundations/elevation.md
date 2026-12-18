# Elevation

Elevation shows where a surface sits in the stack. Snabbit follows the Uber Base layering system: 5 shadow tokens, from lowest for local emphasis to highest for blocking desktop overlays.

---

## Rules

- **Apply elevation only through the `Shadow/*` styles.** Their values come from `Elevation/*` variables, so changing a variable updates every style and layer.
- **Do not detach a style or edit its layers.** Each style is two drop shadows, a key shadow cast from above and a soft ambient shadow that defines the edge.
- **Do not add a stroke to an elevated surface.** The shadow already defines the edge.
- **Give elevation to interactive surfaces only.** Cards and tiles at rest take no shadow; use a border.
- **Pair blocking surfaces with the `Color/bg/overlay` scrim.** Blocking surfaces always sit on the overlay.
- **Do not stack overlays.**
- **Do not use shadow to separate items in a dense list.** Use a border token instead.
- **Pair a shadow with a surface colour token.** Elevation does not set colour.

## Choosing a token

### By behaviour

| Component behaviour | Shadow |
| --- | --- |
| Local emphasis inside a layer (selected tile, chip) | `Shadow/lowest` |
| Navigation over scrolling content (Navigation header, Bottom navigation, Button dock) | `Shadow/low` |
| Non-blocking float: Menu, Tooltip, Snackbar, Dropdown | `Shadow/mid` |
| Blocking, mobile: Modal sheet, Dialog, with `Color/bg/overlay` | `Shadow/high` |
| Blocking, desktop only: Dialog, Modal, with `Color/bg/overlay` | `Shadow/highest` |
| Cards and tiles at rest | None. Use a border. |
| Page background (`Color/bg/bg`) | None. Layer 0. |

### By layer

| Style | Layer |
| --- | --- |
| `Shadow/lowest` | Local, emphasis |
| `Shadow/low` | Local, navigation |
| `Shadow/mid` | Layer 1, non-blocking |
| `Shadow/high` | Layer 2, blocking (mobile) |
| `Shadow/highest` | Layer 2, blocking (desktop) |

The Expert app is a mobile app, so its blocking surfaces take `Shadow/high`; `Shadow/highest` is for desktop and web only.

### Surfaces used with elevation

| Purpose | Token |
| --- | --- |
| Page background | `Color/bg/bg` |
| Surface | `Color/bg/surface/surface` |
| Selected surface | `Color/bg/surface/surface-selected` |
| Brand surface | `Color/bg/surface/surface-brand` |
| Inverse surface | `Color/bg/surface/surface-inverse` |
| Scrim behind a blocking surface | `Color/bg/overlay` |
| Corner radius of a card | `Border/border-radius-card` |
| Corner radius of a popover | `Border/border-radius-popover` |

The key and ambient layer values of each style are in `tokens/DESIGN_TOKENS.md`.

## How a shadow is built

Each step up the ramp raises the key shadow and widens the ambient shadow. Every property of every style is bound to a variable.

| Layer | What it holds |
| --- | --- |
| Effect style | `Shadow/<level>`: two drop shadows, key and ambient |
| Semantic variables | `Elevation/shadow-<level>/key-color`, `key-y`, `key-blur`, `ambient-color`, `ambient-blur`, plus `Elevation/shadow-offset-x`, `Elevation/shadow-ambient-y` and `Elevation/shadow-spread`, shared by every level and all 0 |
| Primitive variables | `Shadow/Offset/<step>` and `Shadow/Blur/<step>`, which alias the private size scale. Shadow colours reuse the `Color/Black` alpha ramp. |

## Examples

### Shadow ramp

The five `Shadow/*` styles on the same surface, from lowest to highest.

### Elevation in a screen

A screen assembled from components plus two plain surfaces, each labelled with the shadow it should use.

| Surface | Shadow |
| --- | --- |
| Selected booking card (plain surface) | `Shadow/lowest` |
| Sticky summary bar (plain surface) | `Shadow/low` |
| Menu | `Shadow/mid` |
| Snackbar | `Shadow/mid` |

Components: Navigation header (Android, Fixed, Collapsed), Menu (List, XSmall), Snackbar (with button).

### Do and don't

| | |
| --- | --- |
| Do | Apply elevation only through the `Shadow/*` styles. Their values come from `Elevation/*` variables. |
| Do | Give elevation to interactive surfaces only, and pair blocking surfaces with the `Color/bg/overlay` scrim. |
| Don't | Detach a style, edit its layers, or add a stroke to an elevated surface. The shadow already defines the edge. |
| Don't | Stack overlays, or use shadow to separate items in a dense list. Use a border token instead. |

## In Figma

| | |
| --- | --- |
| Page | 🏔 Elevation (`4737:4`) |
| Effect styles | 5: `Shadow/lowest`, `Shadow/low`, `Shadow/mid`, `Shadow/high`, `Shadow/highest` |
| Layers per style | Key and ambient |
| Variables | 28 semantic (`Elevation/*`, in *Semantic tokens*), 14 primitive (`Shadow/Offset/*` and `Shadow/Blur/*`, in *Primitive tokens*) |
| Modes | Same value in every mode. Light only; dark is not defined. |
| Last updated, as the page states | 18 Dec 2026 |

## Review notes

The page lists these under "Decisions and follow-ups". Elevation was rebuilt on 18 Dec 2026 to follow the Uber Base 2.0 shadow ramp.

- **Light mode only.** Dark-mode elevation is not defined yet; each variable can take a dark value per mode later.
- **Renamed in place.** The old 01dp, 02dp, 04dp, 12dp and 24dp styles were renamed to `Shadow/lowest`, `Shadow/low`, `Shadow/mid`, `Shadow/high` and `Shadow/highest`, so existing layers keep their link.
- **Retired.** The 03dp, 06dp, 08dp and 16dp styles were retired. The page says every layer in the foundation and component files now uses `Shadow/*`.
- **Follow-up in the component file (marked Follow-up on the page).** Modal sheet should use `Shadow/high`; it inherits `Shadow/mid` from the old 04dp. Menu should use `Shadow/mid`; it uses "Deprecated/08dp". Navigation header should use `Shadow/low`; it uses "Shallow/Shallow below".
- **The page disagrees with itself.** The retirement note says every layer in the component file now uses `Shadow/*`, while the follow-up note names a Menu on "Deprecated/08dp" and a Navigation header on "Shallow/Shallow below".
- **The Getting started page is out of date on elevation.** It speaks of "9 effect styles", "Shadow styles from 01dp to 24dp" and "Elevations/*" effect styles. This page and the file have the five `Shadow/*` styles. See `foundations/orbit.md`.
- **Uses in `tokens/DESIGN_TOKENS.md` that this page does not name.** The token file's Use column adds map controls under `Shadow/low`, popover under `Shadow/mid` and action sheet under `Shadow/high`. The page's behaviour table does not list them.

No disagreement was found between this page's shadow values and `tokens/DESIGN_TOKENS.md`.
