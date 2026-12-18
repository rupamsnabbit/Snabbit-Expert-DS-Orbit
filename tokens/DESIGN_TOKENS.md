# Snabbit Expert — Design tokens (Orbit)

The Orbit design system in its **Snabbit Expert** theme: every colour, type style, space, radius, border, shadow and grid value the Expert app is drawn with. Names are the Figma variable and style names, unchanged.

---

## Source

| | |
| --- | --- |
| Foundations | Figma *Snabbit ODS Foundation* (`HqlaXmjuvpwWgwDczq7QnB`) |
| Components | Figma *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Theme | Snabbit Expert. Orbit also has a Snabbit Consumer theme; it is not in this repository |
| Read on | 2026-12-18 |
| Machine-readable copy | `tokens/tokens.json` |

Figma is the source. A value changes in Figma first, then in `tokens.json`, then this file and the site are rebuilt. Three collections in Figma: *Private primitives* (raw numbers), *Primitive tokens* (ramps and scales) and *Semantic tokens* (what a value is for). Draw with semantic tokens; reach for a primitive only where no semantic token exists.

## Semantic colour

### Text

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Color/text/text` | `Color/Neutral/14` | #1F2937 |  |
| `Color/text/text-secondary` | `Color/Neutral/12` | #374151 |  |
| `Color/text/text-disabled` | `Color/Neutral/7` | #838A97 |  |
| `Color/text/text-inverse` | `Color/White/16-white` | #FFFFFF |  |
| `Color/text/text-inverse-secondary` | `Color/Neutral/5` | #B6BCC5 |  |
| `Color/text/text-brand` | `Color/Primary/11` | #DF0E6D |  |
| `Color/text/text-brand-on-bg-fill` | `Color/Primary/2` | #FDE4EF |  |
| `Color/text/text-brand-on-bg-fill-disabled` | `Color/Primary/14` | #97094A |  |
| `Color/text/text-success` | `Color/Status/Success/14` | #048760 |  |
| `Color/text/text-success-on-bg-fill` | `Color/Status/Success/2` | #DEFCED |  |
| `Color/text/text-critical` | `Color/Status/Critical/12` | #E63636 |  |
| `Color/text/text-critical-on-bg-fill` | `Color/Status/Critical/2` | #FEEAEA |  |
| `Color/text/text-warning` | `Color/Status/Warning/12` | #E78A05 |  |
| `Color/text/text-warning-on-bg-fill` | `Color/Status/Warning/2` | #FFF7D9 |  |
| `Color/text/text-caution` | `Color/Status/Caution/14` | #D64C0D |  |
| `Color/text/text-caution-on-bg-fill` | `Color/Status/Caution/2` | #FFF2E1 |  |
| `Color/text/text-info` | `Color/Status/Info/14` | #2159E1 |  |
| `Color/text/text-info-on-bg-fill` | `Color/Status/Info/2` | #E5F0FF |  |
| `Color/text/text-emphasis` | `Color/Status/Emphasis/13` | #7C3AED |  |
| `Color/text/text-emphasis-on-bg-fill` | `Color/Status/Emphasis/2` | #F1EEFF |  |
| `Color/text/text-bonus` | `Color/Status/Bonus/14` | #0C82A1 |  |
| `Color/text/text-bonus-on-bg-fill` | `Color/Status/Bonus/2` | #DEFCFE |  |
| `Color/text/link/link` | `Color/Primary/13` | #AF0B55 |  |
| `Color/text/link/link-inverse` | `Color/Primary/4` | #FBC9DF |  |

### Icon

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Color/icon/icon` | `Color/Neutral/16` | #111827 |  |
| `Color/icon/icon-secondary` | `Color/Neutral/14` | #1F2937 |  |
| `Color/icon/icon-disabled` | `Color/Neutral/7` | #838A97 |  |
| `Color/icon/icon-inverse` | `Color/White/16-white` | #FFFFFF |  |
| `Color/icon/icon-inverse-secondary` | `Color/Neutral/2` | #F3F4F6 |  |
| `Color/icon/icon-brand` | `Color/Primary/10` | #F70F79 |  |
| `Color/icon/icon-brand-on-bg-fill` | `Color/Primary/2` | #FDE4EF | Icon colour on fill-brand surfaces (Primary button, brand banners). |
| `Color/icon/icon-brand-on-bg-fill-disabled` | `Color/Primary/14` | #97094A | Icon colour on fill-brand-disabled. |
| `Color/icon/icon-success` | `Color/Status/Success/13` | #059669 |  |
| `Color/icon/icon-success-on-bg-fill` | `Color/Status/Success/2` | #DEFCED | Icon colour on fill-success surfaces. |
| `Color/icon/icon-critical` | `Color/Status/Critical/13` | #DC2626 |  |
| `Color/icon/icon-critical-on-bg-fill` | `Color/Status/Critical/2` | #FEEAEA | Icon colour on fill-critical surfaces (high-emphasis banners, badges, tags). |
| `Color/icon/icon-warning` | `Color/Status/Warning/9` | #FBBF24 |  |
| `Color/icon/icon-caution` | `Color/Status/Caution/13` | #EA580C |  |
| `Color/icon/icon-caution-on-bg-fill` | `Color/Status/Caution/2` | #FFF2E1 | Icon colour on fill-caution surfaces. |
| `Color/icon/icon-info` | `Color/Status/Info/13` | #2563EB |  |
| `Color/icon/icon-info-on-bg-fill` | `Color/Status/Info/2` | #E5F0FF | Icon colour on fill-info surfaces. |
| `Color/icon/icon-emphasis` | `Color/Status/Emphasis/13` | #7C3AED |  |
| `Color/icon/icon-emphasis-on-bg-fill` | `Color/Status/Emphasis/2` | #F1EEFF | Icon colour on fill-emphasis surfaces. |
| `Color/icon/icon-bonus` | `Color/Status/Bonus/13` | #0891B2 |  |
| `Color/icon/icon-bonus-on-bg-fill` | `Color/Status/Bonus/2` | #DEFCFE | Icon colour on fill-bonus surfaces. |
| `Color/icon/icon-rating` | `Color/Status/Warning/9` | #FBBF24 | Filled star colour for ratings. |

### Border

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Color/border/border` | `Color/Neutral/2` | #F3F4F6 |  |
| `Color/border/border-secondary` | `Color/Neutral/3` | #E5E7EB |  |
| `Color/border/border-selected` | `Color/Neutral/4` | #D1D5DB |  |
| `Color/border/border-disabled` | `Color/Black/8` | rgba(0,0,0,0.11) |  |
| `Color/border/border-inverse` | `Color/Neutral/12` | #374151 |  |
| `Color/border/border-brand` | `Color/Primary/2` | #FDE4EF |  |
| `Color/border/border-focus` | `Color/Primary/10` | #F70F79 | Keyboard focus ring colour. |
| `Color/border/border-success` | `Color/Status/Success/2` | #DEFCED |  |
| `Color/border/border-success-strong` | `Color/Status/Success/13` | #059669 | Visible outline for success/valid inputs. |
| `Color/border/border-critical` | `Color/Status/Critical/2` | #FEEAEA |  |
| `Color/border/border-critical-strong` | `Color/Status/Critical/13` | #DC2626 | Visible outline for error/invalid inputs. |
| `Color/border/border-warning` | `Color/Status/Warning/2` | #FFF7D9 |  |
| `Color/border/border-caution` | `Color/Status/Caution/2` | #FFF2E1 |  |
| `Color/border/border-info` | `Color/Status/Info/2` | #E5F0FF |  |
| `Color/border/border-emphasis` | `Color/Status/Emphasis/2` | #F1EEFF |  |
| `Color/border/border-bonus` | `Color/Status/Bonus/2` | #DEFCFE |  |

### Background

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Color/bg/bg` | `Color/Neutral/1` | #F9FAFB |  |
| `Color/bg/bg-inverse` | `Color/Neutral/16` | #111827 |  |
| `Color/bg/overlay` | `Color/Black/12` | rgba(0,0,0,0.46) | Scrim behind bottom sheets, modals and action sheets. |

### Surface

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Color/bg/surface/surface` | `Color/White/16-white` | #FFFFFF |  |
| `Color/bg/surface/surface-selected` | `Color/Neutral/2` | #F3F4F6 |  |
| `Color/bg/surface/surface-disabled` | `Color/Black/5` | rgba(0,0,0,0.05) |  |
| `Color/bg/surface/surface-transparent` | `Color/Black/2` | rgba(0,0,0,0.01) |  |
| `Color/bg/surface/surface-inverse` | `Color/Neutral/16` | #111827 |  |
| `Color/bg/surface/surface-brand` | `Color/Primary/1` | #FEF1F7 |  |
| `Color/bg/surface/surface-brand-selected` | `Color/Primary/2` | #FDE4EF |  |
| `Color/bg/surface/surface-success` | `Color/Status/Success/2` | #DEFCED |  |
| `Color/bg/surface/surface-critical` | `Color/Status/Critical/2` | #FEEAEA |  |
| `Color/bg/surface/surface-warning` | `Color/Status/Warning/2` | #FFF7D9 |  |
| `Color/bg/surface/surface-caution` | `Color/Status/Caution/2` | #FFF2E1 |  |
| `Color/bg/surface/surface-info` | `Color/Status/Info/2` | #E5F0FF |  |
| `Color/bg/surface/surface-emphasis` | `Color/Status/Emphasis/1` | #F5F3FF |  |
| `Color/bg/surface/surface-bonus` | `Color/Status/Bonus/2` | #DEFCFE |  |

### Fill

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Color/bg/fill/fill` | `Color/Neutral/1` | #F9FAFB |  |
| `Color/bg/fill/fill-selected` | `Color/Neutral/3` | #E5E7EB |  |
| `Color/bg/fill/fill-secondary` | `Color/Neutral/2` | #F3F4F6 |  |
| `Color/bg/fill/fill-secondary-selected` | `Color/Neutral/4` | #D1D5DB |  |
| `Color/bg/fill/fill-disabled` | `Color/Black/9` | rgba(0,0,0,0.17) |  |
| `Color/bg/fill/fill-transparent` | `Color/Black/3` | rgba(0,0,0,0.02) |  |
| `Color/bg/fill/fill-transparent-selected` | `Color/Black/7` | rgba(0,0,0,0.08) |  |
| `Color/bg/fill/fill-inverse` | `Color/Neutral/16` | #111827 |  |
| `Color/bg/fill/fill-brand` | `Color/Primary/10` | #F70F79 |  |
| `Color/bg/fill/fill-brand-selected` | `Color/Primary/12` | #C70C61 |  |
| `Color/bg/fill/fill-brand-disabled` | `Color/Primary/5` | #FABCD7 |  |
| `Color/bg/fill/fill-success` | `Color/Status/Success/13` | #059669 |  |
| `Color/bg/fill/fill-critical` | `Color/Status/Critical/14` | #CA2121 |  |
| `Color/bg/fill/fill-critical-selected` | `Color/Status/Critical/15` | #B91C1C | Pressed fill for destructive buttons. |
| `Color/bg/fill/fill-warning` | `Color/Status/Warning/6` | #FCDD6E |  |
| `Color/bg/fill/fill-caution` | `Color/Status/Caution/13` | #EA580C |  |
| `Color/bg/fill/fill-info` | `Color/Status/Info/13` | #2563EB |  |
| `Color/bg/fill/fill-emphasis` | `Color/Status/Emphasis/13` | #7C3AED |  |
| `Color/bg/fill/fill-bonus` | `Color/Status/Bonus/13` | #0891B2 |  |

### Gradient steps

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Color/gradient/brand-horizontal/step-1` | `Color/Primary/6` | #F9AECF |  |
| `Color/gradient/brand-horizontal/step-2` | `Color/Primary/10` | #F70F79 |  |
| `Color/gradient/brand-vertical/step-1` | `Color/Primary/6` | #F9AECF |  |
| `Color/gradient/brand-vertical/step-2` | `Color/Primary/10` | #F70F79 |  |

## Primitive colour

Sixteen steps per ramp, 1 lightest to 16 darkest. Black and White are alpha ramps.

| Ramp | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Color/Primary` | #FEF1F7 | #FDE4EF | #FCD7E7 | #FBC9DF | #FABCD7 | #F9AECF | #F988B9 | #F65CA1 | #F4368D | #F70F79 | #DF0E6D | #C70C61 | #AF0B55 | #97094A | #7F083E | #670632 |
| `Color/Neutral` | #F9FAFB | #F3F4F6 | #E5E7EB | #D1D5DB | #B6BCC5 | #9CA3AF | #838A97 | #6B7280 | #5B6371 | #4B5563 | #414B5A | #374151 | #2B3544 | #1F2937 | #18202F | #111827 |
| `Color/Status/Info` | #EFF6FF | #E5F0FF | #DBEAFE | #CDE2FE | #BFDBFE | #A9D0FE | #93C5FD | #79B5FC | #60A5FA | #4C94F8 | #3B82F6 | #2F73F1 | #2563EB | #2159E1 | #1D4ED8 | #1E40AF |
| `Color/Status/Success` | #ECFDF5 | #DEFCED | #D1FAE5 | #BDF7DA | #A7F3D0 | #8CEDC3 | #6EE7B7 | #54DDA8 | #34D399 | #25C68D | #10B981 | #0AA775 | #059669 | #048760 | #047857 | #065F46 |
| `Color/Status/Warning` | #FFFBEB | #FFF7D9 | #FEF3C7 | #FEEDAA | #FDE68A | #FCDD6E | #FCD34D | #FCC93B | #FBBF24 | #F9AE14 | #F59E0B | #E78A05 | #D97706 | #C76507 | #B45309 | #92400E |
| `Color/Status/Critical` | #FEF2F2 | #FEEAEA | #FEE2E2 | #FED6D6 | #FECACA | #FDB8B8 | #FCA5A5 | #FB8C8B | #F87171 | #F45C5C | #EF4444 | #E63636 | #DC2626 | #CA2121 | #B91C1C | #991B1B |
| `Color/Status/Caution` | #FFF7ED | #FFF2E1 | #FFEDD5 | #FEE2BF | #FED7AA | #FDC98F | #FDBA74 | #FCA758 | #FB923C | #FA832A | #F97316 | #F26610 | #EA580C | #D64C0D | #C2410C | #9A3412 |
| `Color/Status/Emphasis` | #F5F3FF | #F1EEFF | #EDE9FE | #E5DFFE | #DDD6FE | #D0C6FE | #C4B5FD | #B5A0FC | #A78BFA | #9975F8 | #8B5CF6 | #834CF2 | #7C3AED | #7431E3 | #6D28D9 | #5B21B6 |
| `Color/Status/Bonus` | #ECFEFF | #DEFCFE | #CFFAFE | #BBF7FD | #A5F3FC | #89EEFA | #67E8F9 | #4BDEF3 | #22D3EE | #16C4E1 | #06B6D4 | #07A3C3 | #0891B2 | #0C82A1 | #0E7490 | #155E75 |
| `Color/Black` | 0 | 0.01 | 0.02 | 0.03 | 0.05 | 0.06 | 0.08 | 0.11 | 0.17 | 0.2 | 0.28 | 0.46 | 0.62 | 0.71 | 0.81 | #000000 |
| `Color/White` | 0 | 0.01 | 0.02 | 0.03 | 0.05 | 0.06 | 0.08 | 0.11 | 0.17 | 0.2 | 0.28 | 0.46 | 0.62 | 0.71 | 0.81 | #FFFFFF |

Black and White cells are the alpha of black or white; the last step of each is named `16-black` and `16-white`.

## Typography

One family, **Outfit**. Sizes and line heights in px. 31 text styles. Each style's family, weight, size, line height and letter spacing are Figma variables under Typography/<group>/<size>/…; the variable for line height is spelled line-hight in Figma.

| Style | Size | Line height | Weight | Letter spacing | |
| --- | --- | --- | --- | --- | --- |
| `Display/display-lg` | 64 | 80 | Bold (700) | 0.4 |  |
| `Display/display-md` | 48 | 64 | Bold (700) | 0.4 |  |
| `Display/display-sm` | 34 | 40 | Bold (700) | 0.4 |  |
| `Display/display-xs` | 28 | 32 | Bold (700) | 0.4 | The Figma text style binds its line height to Typography/display/sm/line-hight (40), not to its own variable (32). Recorded here from its own variable. |
| `Display/display-xxs` | 24 | 28 | Bold (700) | 0.4 |  |
| `Heading/heading-3xl` | 36 | 48 | Bold (700) | 0.4 |  |
| `Heading/heading-2xl` | 30 | 40 | Bold (700) | 0.4 |  |
| `Heading/heading-xl` | 24 | 32 | Bold (700) | 0.4 |  |
| `Heading/heading-lg` | 20 | 24 | Bold (700) | 0.4 |  |
| `Heading/heading-md` | 16 | 20 | Bold (700) | 0.4 |  |
| `Heading/heading-sm` | 14 | 16 | Bold (700) | 0 |  |
| `Body/body-xl/default` | 16 | 18 | Regular (400) | 0 |  |
| `Body/body-xl/underline` | 16 | 18 | Regular (400) | 0 | Underlined.  |
| `Body/body-xl/medium` | 16 | 18 | Medium (500) | 0 |  |
| `Body/body-xl/semibold` | 16 | 18 | SemiBold (600) | 0 |  |
| `Body/body-lg/default` | 14 | 16 | Regular (400) | 0 |  |
| `Body/body-lg/underline` | 14 | 16 | Regular (400) | 0 | Underlined.  |
| `Body/body-lg/medium` | 14 | 16 | Medium (500) | 0 |  |
| `Body/body-lg/semibold` | 14 | 16 | SemiBold (600) | 0 |  |
| `Body/body-md/default` | 13 | 16 | Regular (400) | 0 |  |
| `Body/body-md/underline` | 13 | 16 | Regular (400) | 0 | Underlined.  |
| `Body/body-md/medium` | 13 | 16 | Medium (500) | 0 |  |
| `Body/body-md/semibold` | 13 | 16 | SemiBold (600) | 0 |  |
| `Body/body-sm/default` | 12 | 16 | Regular (400) | 0 |  |
| `Body/body-sm/underline` | 12 | 16 | Regular (400) | 0 | Underlined.  |
| `Body/body-sm/medium` | 12 | 16 | Medium (500) | 0 |  |
| `Body/body-sm/semibold` | 12 | 16 | SemiBold (600) | 0 |  |
| `Body/body-xs/default` | 11 | 12 | Regular (400) | 0 |  |
| `Body/body-xs/semibold` | 11 | 12 | SemiBold (600) | 0 |  |
| `Body/body-xxs/default` | 10 | 11 | Regular (400) | 0 |  |
| `Body/body-xxs/semibold` | 10 | 11 | SemiBold (600) | 0 |  |

## Space

| Token | Value |
| --- | --- |
| `Space/0` | 0 |
| `Space/025` | 1 |
| `Space/050` | 2 |
| `Space/100` | 4 |
| `Space/150` | 6 |
| `Space/200` | 8 |
| `Space/250` | 10 |
| `Space/300` | 12 |
| `Space/350` | 14 |
| `Space/400` | 16 |
| `Space/500` | 20 |
| `Space/600` | 24 |
| `Space/800` | 32 |
| `Space/1000` | 40 |
| `Space/1200` | 48 |
| `Space/1600` | 64 |
| `Space/2000` | 80 |
| `Space/2400` | 96 |
| `Space/3200` | 128 |

### Semantic space and size

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Space/card-padding` | `Space/400` | 16 |  |
| `Space/card-gap` | `Space/400` | 16 |  |
| `Space/button-group-gap` | `Space/200` | 8 |  |
| `Space/table-cell-padding` | `Space/150` | 6 |  |
| `Size/control-lg` | `Height/1200` | 48 | Height of large controls (48): buttons, inputs, search. |
| `Size/control-md` | `Height/1000` | 40 | Height of medium controls (40). |
| `Size/control-sm` | `Height/800` | 32 | Height of small controls (32): small buttons, chips. |
| `Size/control-xs` | `Height/600` | 24 | Height of extra-small controls (24): small chips. |

### Width and Height

`Width/<step>` and `Height/<step>` share one scale.

| Step | Value |
| --- | --- |
| `0` | 0 |
| `025` | 1 |
| `050` | 2 |
| `100` | 4 |
| `150` | 6 |
| `200` | 8 |
| `300` | 12 |
| `400` | 16 |
| `500` | 20 |
| `600` | 24 |
| `800` | 32 |
| `1000` | 40 |
| `1200` | 48 |
| `1600` | 64 |
| `2000` | 80 |
| `2400` | 96 |
| `2800` | 112 |
| `3200` | 128 |

## Radius and border

| Token | Value |
| --- | --- |
| `Border/Radius/0` | 0 |
| `Border/Radius/050` | 2 |
| `Border/Radius/100` | 4 |
| `Border/Radius/150` | 6 |
| `Border/Radius/200` | 8 |
| `Border/Radius/300` | 12 |
| `Border/Radius/400` | 16 |
| `Border/Radius/500` | 20 |
| `Border/Radius/750` | 30 |
| `Border/Radius/full` | full (99999) |
| `Border/Width/025` | 1 |
| `Border/Width/030` | 1 |
| `Border/Width/035` | 1.4 |
| `Border/Width/040` | 1.7 |
| `Border/Width/050` | 2 |
| `Border/Width/100` | 4 |

`Border/Width/030` and `Border/Width/040` are recorded as Figma has them: 030 points at the 1 px step and 040 at the 1.7 px step.

### Semantic radius and border

| Token | Points at | Value | Use |
| --- | --- | --- | --- |
| `Border/border-radius-card` | `Border/Radius/300` | 12 |  |
| `Border/border-radius-button` | `Border/Radius/300` | 12 |  |
| `Border/border-radius-button-full` | `Border/Radius/full` | full (99999) |  |
| `Border/border-radius-input` | `Border/Radius/300` | 12 | Corner radius for text inputs, text areas, dropdowns and pickers. |
| `Border/border-radius-popover` | `Border/Radius/300` | 12 |  |
| `Border/border-width-focus` | `Border/Width/050` | 2 | Stroke width for keyboard focus rings and focused input outlines. |

## Elevation

Two layers per level: a key shadow cast from above and an even ambient shadow. Offset x and spread are 0 on every level.

| Style | Key layer | Ambient layer | Use |
| --- | --- | --- | --- |
| `Shadow/lowest` | y 1 · blur 2 · `Color/Black/7` | y 0 · blur 2 · `Color/Black/5` | Visual distinction inside a layer (a raised chip, a selected tile). Use sparingly. |
| `Shadow/low` | y 2 · blur 6 · `Color/Black/8` | y 0 · blur 4 · `Color/Black/6` | Navigation that stays above scrolling content (navigation header, bottom navigation, button dock, map controls). |
| `Shadow/mid` | y 4 · blur 12 · `Color/Black/8` | y 0 · blur 8 · `Color/Black/6` | Layer 1, non-blocking surface. Floats above content that stays interactive (menu, popover, tooltip, snackbar, dropdown). |
| `Shadow/high` | y 8 · blur 24 · `Color/Black/9` | y 0 · blur 12 · `Color/Black/7` | Layer 2, blocking surface on mobile. Always paired with the bg/overlay scrim (modal sheet, dialog, action sheet). |
| `Shadow/highest` | y 16 · blur 40 · `Color/Black/9` | y 0 · blur 16 · `Color/Black/7` | Layer 2, blocking surface on desktop and web only (desktop dialog, modal). Always paired with the bg/overlay scrim. |

Each layer value is also a semantic variable: `Elevation/shadow-<level>/key-color`, `key-y`, `key-blur`, `ambient-color`, `ambient-blur`, with `Elevation/shadow-offset-x`, `Elevation/shadow-ambient-y` and `Elevation/shadow-spread` shared by every level (all 0). Shadow offsets and blurs come from `Shadow/Offset/<step>` and `Shadow/Blur/<step>`.

## Gradient

| Style | Direction | From | To |
| --- | --- | --- | --- |
| `Gradient/brand-horizontal` | left to right | `Color/Primary/6` | `Color/Primary/10` |
| `Gradient/brand-vertical` | top to bottom | `Color/Primary/6` | `Color/Primary/10` |

## Grid and layout

The Expert app is drawn on the mobile grid. The wider grids are Orbit's and are listed for completeness.

| Grid | Columns | Margin | Gutter |
| --- | --- | --- | --- |
| Mobile (below 599px) | 4 | 16 | 12 |
| ↔ 375 grid (Pixel perfect) | 4 | 16 | 13 |
| Tablet (↔ from 600px to 899px) | 8 | 24 | 16 |
| Small desktop (↔ from 900px to 1199px) | 8 | 40 | 16 |
| Medium desktop (↔ from 1200px to 1799px) | 12 | 80 | 24 |
| ↔ 1440 grid (Pixel perfect) | 12 | 78 | 24 |
| Large desktop (↔ above 1800px) | 12 | 160 | 32 |

Base grids: 4 px and 8 px.

## Not from Orbit

Orbit has no motion or timeout tokens yet. `motion.*` and `timeout.*` in `tokens.json` are carried over unchanged from the earlier token set, with the two `illustration.*` accents, because `foundations/motion.md`, `foundations/assets.md` and the patterns use them. They stay until Orbit defines its own.

## What Orbit replaced

The token set this repository held until 2026-12-18 (semantic names such as `textPrimary`, `bgBrand`, `spacing.5`, `radius.lg`, type roles such as `BodyLg`, the `SnabbitButton` sizes, the Phosphor icon sizes) is withdrawn. Nothing new is drawn or specified with those names. Files outside the design system that still cite them (patterns, briefs, project folders) are read against this file until each is brought across.

