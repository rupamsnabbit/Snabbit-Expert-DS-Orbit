# Artwork

Status: **Reconciled** · Source: Orbit · Figma `46:33202` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A 48 × 48 container that holds leading artwork, such as a badge, in list rows when Artwork is set to Custom. Figma titles this page "Artwork container".

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Artwork (`2010:284`) |
| Component | `Artwork container` (`46:33202`) · single component, 48 × 48 |
| Sub-components | `badge` (`46:33200`) · single component, 48 × 48 |
| Expert examples | `2014:347` |

## Properties

Neither component has component properties. There are no variants.

## Rules

- **Use it for the leading artwork of a list row.** The container is for list rows whose Artwork is set to Custom. It is not a general image frame.
- **Keep it 48 × 48.** Both the container and the badge are drawn at 48 × 48 only. There is no other size.
- **Put one piece of artwork in it.** The container holds a single image container, and the badge fills it edge to edge.
- **The container adds nothing of its own.** It has no fill, radius, border or shadow, and it binds no token. Whatever is seen comes from the artwork placed inside.
- **Do not recolour the badge by hand.** Its five vectors are bound to `Color/bg/fill/fill-brand`, `Color/bg/fill/fill-inverse`, `Color/bg/surface/surface-brand` and `Color/bg/fill/fill`, so it follows the theme.
- **The badge is a supporting part.** It is placed inside Artwork container and in *List item: core* and *List item: control*. It is not used on its own.

`## States` is left out: the component has a single look.

## Tokens

| Part | Token |
| --- | --- |
| Badge artwork · vector fills | `Color/bg/fill/fill` · `Color/bg/fill/fill-brand` · `Color/bg/fill/fill-inverse` · `Color/bg/surface/surface-brand` |

The container itself binds no tokens. The four colours belong to the badge vectors placed inside it: the seal and its band take `fill-brand`, the ribbon `fill-inverse`, the ring `surface-brand` and the centre `fill`.

## Notes from Figma

- Layers are Artwork container, then Image container, then the badge instance, each 48 × 48.
- Neither component has a description in Figma. The page text is the only statement of purpose.
- The page header counts "2 components · 2 variants". There are no variants.
