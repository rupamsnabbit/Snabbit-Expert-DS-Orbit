# Divider

Status: **Reconciled** · Source: Orbit · Figma `46:13728` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

A horizontal rule that separates content. Three weights: Cell (between rows), Section and Module.

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Divider (`2010:295`) |
| Component set | `Divider` (`46:13728`) · 3 variants |
| Expert examples | `2014:1791` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Class | Variant | Cell · Section · Module | Cell |

## Rules

- **Pick the class by what is being separated.** Cell goes between rows of one list, Section between groups of content, Module between whole blocks of a screen. The three are steps of one scale and are not swapped for looks.
- **Cell and Section are lines, Module is a band.** Cell is a `Border/Width/025` line and Section a `Border/Width/050` line, both in `Color/border/border`. Module is an 8 high band filled with `Color/bg/bg`.
- **A Module divider needs a surface on both sides.** It is the page background showing between two `Color/bg/surface/surface` blocks, so it disappears on a screen that is already `Color/bg/bg`.
- **Use the component, do not draw a line.** List item: core, List item: control and Menu item all nest `Class=Cell`. A hand drawn stroke will not follow the token when the system changes.
- **In a list row the Cell divider is inset.** List item: core and List item: control start it `Space/400` from the leading edge and run it to the trailing edge. On its own the divider is the full 375 width.
- **A divider has no height of its own in layout.** Cell and Section are 0 high and sit on the edge between two rows, so they add no space. Only Module takes room.

## States

| Class | What it draws |
| --- | --- |
| Cell | A line, `Border/Width/025`, `Color/border/border` |
| Section | A line, `Border/Width/050`, `Color/border/border` |
| Module | A band 8 high, `Color/bg/bg`, no stroke |

## Sizes

| Class | Box | Drawn as |
| --- | --- | --- |
| Cell | 375 × 0 | A stroked line |
| Section | 375 × 0 | A stroked line |
| Module | 375 × 8 | A filled band |

## Tokens

| Part | Token |
| --- | --- |
| Cell · line colour | `Color/border/border` |
| Cell · line weight | `Border/Width/025` |
| Section · line colour | `Color/border/border` |
| Section · line weight | `Border/Width/050` |
| Module · fill | `Color/bg/bg` |

## Notes from Figma

- The set has no description in Figma. The page header reads: a horizontal rule that separates content, in three weights.
- In all three variants the inner layer of Cell and Section is named `Cell divider`.
- The Module height, 8, is a plain number with no token.
