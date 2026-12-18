# Hint badge

Status: **Reconciled** · Source: Orbit · Figma `212:13977` · Theme: Snabbit Expert · Orbit status: Stable (17 Dec 2026)

An 8px status dot that flags new or unread content, in Brand (Accent), Success (Positive), Warning or Critical (Negative).

---

## Figma

| | |
| --- | --- |
| File | *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`) |
| Page | ❖ Hint badge (`2010:300`) |
| Component set | `Hint badge` (`212:13977`) · 4 variants |
| Sub-components | `Hint badge` component (`46:15123`) |
| Expert examples | `2014:2730` |

## Properties

| Property | Type | Values | Default |
| --- | --- | --- | --- |
| Style | Variant | Accent · Positive · Warning · Negative | Accent |

## Rules

- **Use it to flag, not to count.** The hint badge is an 8 dot that says something is new or unread. When a number or an icon is needed, use the Notification badge.
- **Choose the style by meaning.** Accent is Brand, Positive is Success, Warning is Warning and Negative is Critical. Each style is one fill token and nothing else.
- **Keep it at 8 by 8.** The dot has one size and a `Border/Radius/full` shape. Do not scale it or give it a border, a shadow or a label.
- **Use the set, not the standalone dot.** The single `Hint badge` component is the earlier master and is kept only so that the instances nested in List item: core stay linked. New work uses the `Hint badge` set and its Style property.

## States

| Style | What changes |
| --- | --- |
| Accent | Fill `Color/bg/fill/fill-brand` |
| Positive | Fill `Color/bg/fill/fill-success` |
| Warning | Fill `Color/bg/fill/fill-warning` |
| Negative | Fill `Color/bg/fill/fill-critical` |

## Sizes

| Part | Box |
| --- | --- |
| Hint badge, every style | 8 × 8 |

## Tokens

| Part | Token |
| --- | --- |
| Shape | `Border/Radius/full` |
| Accent · fill | `Color/bg/fill/fill-brand` |
| Positive · fill | `Color/bg/fill/fill-success` |
| Warning · fill | `Color/bg/fill/fill-warning` |
| Negative · fill | `Color/bg/fill/fill-critical` |
| Single `Hint badge` component · fill | `Color/bg/fill/fill-brand` |

## Notes from Figma

- The set is an 8px status dot. Accent maps to Brand, Negative to Critical, Positive to Success and Warning to Warning.
- The single `Hint badge` component (`46:15123`) is described as the primary badge, hint, dot. It is 8 × 8 and has no properties.
- The page calls the single component the earlier 8px dot master, still nested in List item: core, and kept unchanged so those instances stay linked.
- The page header counts 5 variants: the 4 of the set and the standalone component.
