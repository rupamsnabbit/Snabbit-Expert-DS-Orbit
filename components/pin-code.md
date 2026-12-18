# PIN code

Status: **Reconciled** · Source: Orbit · Figma `151:27672` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

Square slots for entering a one-time code or PIN. Four slots by default and up to eight, with an optional Secure mode that masks each digit. Four sizes.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ PIN code (`2010:315`) |
| Component set | `PIN code` (`151:27672`) · 88 variants |
| Expert examples | `2015:2888` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Size | Variant | XSmall [Web] · Small · Medium · Large | XSmall [Web] |
| State | Variant | Enabled · Focus · Active - Typing · Error · Success · Incomplete · Complete · Pressed · Read only · Disabled · Loading | Enabled |
| Secure | Variant | Off · On | Off |
| Label | Boolean | true · false | true |
| Hint | Boolean | true · false | true |
| Slot 5 | Boolean | true · false | false |
| Slot 6 | Boolean | true · false | false |
| Slot 7 | Boolean | true · false | false |
| Slot 8 | Boolean | true · false | false |

## Rules

- **Use it for a one-time code or a PIN.** One square slot per digit, entered left to right. For any other number, use Text field or Stepper field.
- **Four slots by default, eight at most.** Slot 5 to Slot 8 switch on for longer codes. Do not add a ninth.
- **Eight slots do not fit at Medium or Large.** They overrun a 375 frame. Widen the instance or step down a size.
- **Slots are squares of the field height.** 28, 36, 48 or 56 by size, `Space/200` apart, centred in the row. Do not stretch them to fill the width.
- **Secure masks every filled slot.** `Secure=On` shows a bullet in place of each digit. Use it for a PIN; a one-time code stays readable.
- **State is set on the whole row.** Error, Success, Read only, Pressed and Disabled change every slot together. Only Focus is drawn on a single slot, the first.
- **A partial entry is shown honestly.** Active - Typing and Incomplete keep the empty slots empty; do not pad them with placeholders.
- **Loading adds a loader after the last slot.** The slots keep their Enabled look and the loader takes `Color/icon/icon-secondary`.
- **Label and Hint are optional rows.** They are the shared `Input / Label` and `Input / Hint`; switch them off with the booleans.

## States

| State | What changes |
| --- | --- |
| Enabled | Slots `Color/bg/fill/fill-secondary`, no ring, empty |
| Focus | Slot 1 takes a `Border/Width/050` ring in `Color/bg/fill/fill-brand`. The other slots stay Enabled |
| Active - Typing | Every slot `Color/bg/surface/surface` with a ring in `Color/border/border-inverse`. Two slots filled, digits `Color/text/text` |
| Error | Every slot `Color/bg/surface/surface` with a ring in `Color/bg/fill/fill-critical`. All filled |
| Success | Every slot `Color/bg/surface/surface` with a ring in `Color/bg/fill/fill-success`. All filled |
| Incomplete | Slots `fill-secondary`, no ring. Two slots filled |
| Complete | Slots `fill-secondary`, no ring. All filled |
| Pressed | Every slot `Color/bg/fill/fill-selected` |
| Read only | Every slot `Color/bg/surface/surface` with a ring in `Color/border/border-secondary`. All filled |
| Disabled | Every slot `Color/bg/surface/surface-disabled`. Digits `Color/text/text-disabled` |
| Loading | Slots as Enabled. Loader, 20, in `Color/icon/icon-secondary` after the last slot |
| Secure=On | Each filled slot shows a bullet in place of its digit. Nothing else changes |

## Sizes

Boxes are drawn with Label and Hint on and four slots.

| Size | Box |
| --- | --- |
| XSmall [Web] | 375 × 76 |
| Small | 375 × 84 |
| Medium | 375 × 98 |
| Large | 375 × 108 |

## Tokens

| Part | Token |
| --- | --- |
| Container · spacing | `Space/0` · `Space/200` · `Space/400` |
| Label | `Color/text/text` · `Space/400` |
| Label, by size | `Body/body-sm/default` · `Body/body-lg/semibold` · `Body/body-xl/semibold` · `Heading/heading-md` |
| Slots row · spacing | `Space/0` · `Space/200` |
| Slot · shape | `Border/Radius/200` · `Border/border-radius-card` · `Border/Width/050` · `Space/0` |
| Slot · colours, by state | `Color/bg/surface/surface` · `Color/bg/surface/surface-disabled` · `Color/bg/fill/fill-secondary` · `Color/bg/fill/fill-selected` · `Color/bg/fill/fill-critical` · `Color/bg/fill/fill-success` · `Color/border/border-secondary` · `Color/border/border-inverse` |
| Slot 1 only | `Color/bg/fill/fill-brand` |
| Digit | `Color/text/text` · `Color/text/text-disabled` |
| Digit, by size | `Body/body-sm/default` · `Body/body-lg/semibold` · `Body/body-xl/semibold` |
| Hint | `Color/text/text-secondary` · `Space/100` |
| Hint, by size | `Body/body-sm/default` · `Body/body-lg/default` |
| Loader (Loading) | `Color/icon/icon-secondary` |

## Notes from Figma

- The set is Size (4) × State (11) × Secure (On / Off). There is no plain Active state.
- Four square slots by default. Slot 5 to Slot 8 switch on for longer codes.
- `Secure=On` masks every filled slot with a bullet.
- Active - Typing and Incomplete fill two of the slots to show a partial entry.
- Focus rings only the first slot.
- Eight slots at Medium or Large overrun a 375 frame. Widen the instance or step down a size.
- Incomplete and Complete have no status icon and no ring. On a `Color/bg/fill/fill-secondary` background the slots cannot be told from the page, as the Expert examples show.
- The Focus, Error and Success rings are bound to fill tokens (`fill-brand`, `fill-critical`, `fill-success`), not to `Color/border/border-focus`, `Color/border/border-critical-strong` and `Color/border/border-success-strong`.
- On Loading the loader joins the centred row, so the four slots sit 14 further left than on the other states.
- The digit is `Body/body-sm/default` at XSmall [Web], `Body/body-lg/semibold` at Small and `Body/body-xl/semibold` at Medium and Large.
