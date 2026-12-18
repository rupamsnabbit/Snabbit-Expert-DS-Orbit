# Avatar

Status: **Reconciled** · Source: Orbit · Figma `213:14585` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Represents a person with their initials, a generic person icon or a placeholder artwork. Six sizes from XSmall (24) to XXLarge (116).

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Avatar (`2010:285`) |
| Component set | `Avatar` (`213:14585`) · 18 variants |
| Expert examples | `2012:451` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Artwork | Variant | Expert · Generic letters · Generic person · Consumer | Generic letters |
| Size | Variant | XSmall · Small · Medium · Large · XLarge · XXLarge | XSmall |
| Icon | Instance swap | any Orbit icon | Profile |

`Artwork=Consumer` is the consumer brand's placeholder. The Expert app does not use it.

## Rules

- **Show the person's photo when there is one.** The Expert artwork is a tinted placeholder that Figma keeps only so the property has a value. It is not the look of a finished screen.
- **Use Generic letters when the name is known.** The initials sit on `Color/bg/fill/fill-brand` in `Color/text/text-brand-on-bg-fill`.
- **Use Generic person when nothing is known.** It is the Profile icon in `Color/icon/icon-secondary` on `Color/bg/fill/fill-secondary`. The icon can be swapped through the Icon property.
- **Pick one of the six sizes.** 24, 36, 48, 64, 80 and 116 are the only boxes. Do not scale an avatar to a size in between.
- **XLarge and XXLarge are drawn for Generic letters only.** Expert and Generic person stop at Large (64).
- **The size sets the text style of the initials.** Each size has its own style, from `Body/body-xs/semibold` at 24 to `Display/display-md` at 116. Do not set the initials by hand.
- **An avatar is always a full circle.** Every variant uses `Border/Radius/full`. No variant has a border or a shadow.

## States

The avatar has no interaction states. Artwork changes the fill and what sits inside the circle.

| Artwork | What changes |
| --- | --- |
| Generic letters | Fill `Color/bg/fill/fill-brand`. Initials in `Color/text/text-brand-on-bg-fill`, text style by size |
| Generic person | Fill `Color/bg/fill/fill-secondary`. Profile icon in `Color/icon/icon-secondary` |
| Expert | Fill `Color/bg/surface/surface-success`. Profile icon in `Color/icon/icon-success` |

## Sizes

| Size | Box | Drawn for |
| --- | --- | --- |
| XSmall | 24 × 24 · icon 14 · initials `Body/body-xs/semibold` | Expert · Generic letters · Generic person |
| Small | 36 × 36 · icon 22 · initials `Body/body-lg/semibold` | Expert · Generic letters · Generic person |
| Medium | 48 × 48 · icon 29 · initials `Heading/heading-lg` | Expert · Generic letters · Generic person |
| Large | 64 × 64 · icon 38 · initials `Heading/heading-xl` | Expert · Generic letters · Generic person |
| XLarge | 80 × 80 · initials `Heading/heading-2xl` | Generic letters |
| XXLarge | 116 × 116 · initials `Display/display-md` | Generic letters |

## Tokens

| Part | Token |
| --- | --- |
| Shape | `Border/Radius/full` |
| Generic letters · fill | `Color/bg/fill/fill-brand` |
| Generic letters · initials | `Color/text/text-brand-on-bg-fill` |
| Generic person · fill | `Color/bg/fill/fill-secondary` |
| Generic person · icon | `Color/icon/icon-secondary` |
| Expert artwork · fill | `Color/bg/surface/surface-success` |
| Expert artwork · icon | `Color/icon/icon-success` |
| Initials, by size | `Body/body-xs/semibold` · `Body/body-lg/semibold` · `Heading/heading-lg` · `Heading/heading-xl` · `Heading/heading-2xl` · `Display/display-md` |

## Notes from Figma

- Generic letters are initials on `fill-brand`.
- Generic person is the Profile icon on `fill-secondary`; the icon can be swapped.
- The Expert artwork is the Profile icon on a tinted circle, a placeholder kept for API parity. Replace it with real photography.
- The page header still reads "22 variants" and lists the Artwork values as Woman19, Generic letters, Man18, Man19 and Generic person. The set has 18 variants and the values are Expert, Generic letters, Generic person and Consumer.
- The set's description still calls the placeholder values "Man/Woman artwork". They are now named Expert and Consumer.
- The initials are a text layer, not a text property. Change them by overriding the layer.
