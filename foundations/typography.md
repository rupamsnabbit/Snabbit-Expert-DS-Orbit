# Typography

Typography sets the voice and hierarchy of every Snabbit screen. A single scale of 31 text styles covers display, heading and body text, and Snabbit Expert renders it in Outfit.

---

## Rules

- **Text styles are the only way to set type.** Each style binds its family, weight, size, line height and letter spacing to typography primitives, so the typeface follows the active mode with no change to the design.
- **Apply a text style to every text layer.** The style carries the mode-aware font.
- **Do not override font family, size or line height locally.** Expert mode cannot switch an overridden layer to Outfit.
- **Set text colour with colour tokens.** Use `Color/text/text`, `Color/text/text-secondary` and `Color/text/link/link`; text styles do not set colour.
- **Step down one heading level per level of content.** Display styles are reserved for hero and marketing moments.
- **Pick the body weight by job.** Use default for reading, medium for emphasis inside a sentence, semibold for labels and underline only for inline links.
- **Do not use underline styles for anything other than links.**

## Choosing a style

### By group

| Purpose | Styles | Count |
| --- | --- | --- |
| Large, expressive type for hero and marketing moments | `Display/display-lg` to `Display/display-xxs` | 5 |
| Titles for screens, sections and cards | `Heading/heading-3xl` to `Heading/heading-sm` | 6 |
| Reading text, labels and captions | `Body/body-xl/*` to `Body/body-xxs/*` | 20 |

### Body weights

| Purpose | Weight | Example |
| --- | --- | --- |
| Reading | default | `Body/body-lg/default` |
| Emphasis inside a sentence | medium | `Body/body-lg/medium` |
| Labels | semibold | `Body/body-lg/semibold` |
| Inline links only | underline | `Body/body-md/underline` |

`Body/body-xl`, `Body/body-lg`, `Body/body-md` and `Body/body-sm` have all four. `Body/body-xs` and `Body/body-xxs` have default and semibold only.

### Suggested pairings

Combinations of existing styles that keep hierarchy clear. Use them as a starting point, not a rule.

| Context | Title | Supporting text |
| --- | --- | --- |
| Screen title | `Heading/heading-xl` | `Body/body-lg/default` |
| Card | `Heading/heading-lg` | `Body/body-md/default` |
| Section label | `Heading/heading-md` | `Body/body-md/default` |
| List item | `Body/body-lg/semibold` | `Body/body-md/default` |
| Banner or alert | `Body/body-lg/semibold` | `Body/body-md/default` |
| Hero or marketing | `Display/display-md` | `Body/body-xl/default` |
| Form label and hint | `Body/body-md/semibold` | `Body/body-sm/default` |

Sizes, line heights, weights and letter spacing for every style are in `tokens/DESIGN_TOKENS.md`.

## Typeface

| | |
| --- | --- |
| Family in Snabbit Expert | Outfit |
| Weights the text styles use | Regular, Medium, SemiBold and Bold only |
| Weights defined for Outfit | Thin, ExtraLight, Light, Regular, Medium, SemiBold, Bold, ExtraBold, Black |
| Where the family lives | Font family and weight are string variables in *Private primitives* (`font/outfit/outfit`). Typography primitives alias them per mode. |

Size, line height and spacing are shared by every mode; only the family changes. Orbit also has a Snabbit Consumer mode with its own typeface; it is not in this repository.

### Typography primitives

155 variables in *Primitive tokens*, hidden from publishing. Each of the 31 scales has five: `font`, `font-weight`, `font-size`, `line-hight` and `letter-spacing`, under `Typography/<group>/<size>/…`. Numbers alias the *Private primitives* `value/*`; family and weight alias `font/*` and change by mode. The variable name `line-hight` is spelled as it is in the file. Do not bind to these directly; apply the text style.

## Examples

### Heading hierarchy

One screen sample stepping down through `Display/display-xs` ("Good morning, Priya"), `Heading/heading-xl` ("Upcoming bookings"), `Heading/heading-lg` ("Deep home cleaning"), `Heading/heading-md` ("What's included") and `Heading/heading-sm` ("Add-ons").

### Body hierarchy

Five lines showing the body weights at work: `Body/body-xl/default` and `Body/body-lg/default` for reading, `Body/body-lg/medium` for emphasis, `Body/body-lg/semibold` for a label ("Booking ID SNB-48213") and `Body/body-md/underline` for a link ("Read cancellation policy").

### Labels and captions

Compact styles for list items, tags and metadata. The example lists the text styles the components apply: `Heading/heading-md`, `Body/body-lg/default` and `Body/body-sm/medium`.

Components: List item: core (Standard, Label trailing) and Tag (Display, Secondary, XSmall).

### Typeface by mode

The same text styles in two frames with explicit modes, one of them Snabbit Expert in Outfit. Size, line height and spacing are shared; only the family changes.

### Do and don't

| | |
| --- | --- |
| Do | Apply a text style to every text layer. The style carries the mode-aware font. |
| Do | Use colour tokens (`Color/text/text`, `Color/text/text-secondary`, `Color/text/link/link`) for text colour. Text styles do not set colour. |
| Don't | Override font family, size or line height locally. Expert mode cannot switch an overridden layer to Outfit. |
| Don't | Use underline styles for anything other than links. |

## In Figma

| | |
| --- | --- |
| Page | 🅰️ Typography (`5455:50`) |
| Text styles | 31: 5 display, 6 heading, 20 body |
| Tokens | 155 typography primitives in *Primitive tokens*, hidden from publishing |
| Typeface | Outfit in Snabbit Expert |
| Last updated, as the page states | 18 Dec 2026 |

## Review notes

- **Style counts in the page header.** The header says "31 (5 display · 7 heading · 19 body)". The page's own tables, the file's text styles and `tokens/DESIGN_TOKENS.md` all give 5 display, 6 heading and 20 body.
- **`Display/display-xs` line height.** The page's style table shows 28 / 40, and its primitives table shows 32 for `Typography/display/xs`. `tokens/DESIGN_TOKENS.md` explains why: the text style binds its line height to the `Typography/display/sm` variable (40), not to its own (32), and records 32 from the style's own variable.
- **"Four weights".** The page says body styles come in four weights. Underline is the Regular weight with an underline, and the two smallest sizes have only default and semibold.
- **Spelling in the file.** The line height variable is named `line-hight`.
- **Unused variable.** *Private primitives* defines a string variable named "inter" that no text style uses.
- **Older file in this folder.** `foundations/type.md` predates this page and was not changed here.
