# Orbit coverage of the current app

Read on **2026-12-19**. The question, from the design lead: Orbit's components are text-heavy and the expert app is
visual-heavy, so will Orbit work? This measures it on every current screen.

| | |
| --- | --- |
| Source | *Expert App (Master)* `crIpLr3EAN0l6U9s7HerTj`, page *All flows*: all 29 rows, 201 screens (`references/master/README.md`) |
| Unit | a **region** of a screen: header, hero, card, list, sheet, dock, scene, map. 980 regions. Status bar, home indicator, keyboard and dimmed pages behind sheets not counted |
| Per region | **Medium**, the first of P1's order that carries the meaning: picture → shape → icon → number → word. **Orbit**, the nearest component. **Bucket**: **A** Orbit draws it as it is · **B** an Orbit frame fits only if its slot is filled with a picture, number or shape, or the visual is bigger than the slot · **C** no Orbit component, an expert component is needed |
| Method | Four readers, one brief, one table per row: `orbit-coverage/group-1.md` … `group-4.md`. Matched by eye from Figma screenshots, not from the layers the frames are built with. Spot-checked against the screens |

## The answer

**Orbit covers the words, not the pictures.** The overall number looks fine and is misleading: 58 % of regions are
Orbit as it is. Split by what carries the meaning, it is two different systems.

| Medium | Regions | A, Orbit as is | B, Orbit with a visual fill | C, no Orbit component |
| --- | ---: | ---: | ---: | ---: |
| word | 373 | **350 (94 %)** | 9 | 14 |
| icon | 141 | 105 (74 %) | 21 | 15 |
| number | 154 | 68 (44 %) | 53 | 33 |
| shape | 83 | 31 (37 %) | 9 | 43 |
| picture | 224 | **11 (5 %)** | 110 | 103 |
| **All** (5 with no medium: a scrim, a divider) | **980** | **567 (58 %)** | **203 (21 %)** | **210 (21 %)** |

- **Words:** headers, titles, fields, list rows, tabs, buttons, the bottom bar. Orbit does these almost entirely.
- **Pictures:** 224 regions, nearly a quarter of the app. Orbit draws 11 of them as they are. The rest either push a
  picture into a slot built for a 24–64 px icon (B) or have no component at all (C).
- **Numbers:** only 44 % as is. Amounts, counts and times are set large on the current screens; Orbit puts them in a
  trailing label or a heading.
- **Shapes:** rings, maps, calendars, ladders and timers are mostly C.

So the lead's worry is right in kind: **a screen assembled from Orbit components alone becomes the 94 % column**,
words in rows. The frame of the screen is Orbit; the part she looks at first is not.

**Text risk.** 187 regions are a picture, shape or number in bucket B or C whose nearest Orbit component is built on
heading + paragraph (Empty state, Banner, Message card, Card, Modal sheet, Tile, List item, Dialog, Navigation header,
Snackbar). These are the places where reaching for the nearest component would turn a picture into a sentence.

## Where it falls short, by row

Rows with the most B + C (out of their regions): **05 Shift: no show** 23 of 33 · **09 Tiers** 29 of 55 · **09 Coins
and streak** 18 of 35 · **02 Training by videos** 22 of 45 · **04 Login** 9 of 16 · **02 App education** 10 of 14 ·
**08 Early payout** 21 of 43. The closest to Orbit as is: **14 Seva and store** 23 of 27 A · **12 Attendance from
Profile** 20 of 25 A · **06 Job** 44 of 66 A.

## What Orbit is missing: expert components

C regions, with the readers' names merged where they describe the same thing.

| Candidate | Regions | Where it appears |
| --- | ---: | --- |
| **Guide character** (the floating Saathi figure, sometimes with a voice bubble) | 44 | Signup, training, Go live, earnings, attendance, hood change: almost every task screen |
| **Ring with a number inside** (timer pill, countdown, timer ring, eligibility ring) | 15 | Training confirmed, lunch break, no show, job in progress, early payout, red card check |
| **Reward 3D** (medals, coins, streak flame, red cards, podium) | 15 | Tiers, coins, streak, Shakti, red cards, emergency logout, referral contest |
| **Voice player and voice input** (play strip under the header; speak-to-answer) | 15 | Go live, referral, hood change, red card challenge |
| **Hero scene** (full-bleed photo or illustration, celebration, confetti) | 11 | App opens, language, mobile, OTP, passed training, congratulations |
| **Story rings** (photo circles of tips and guides) | 11 | Tiers, benefits, coins, Notification Centre |
| **Picture choice** (document guide, picture checklist, do / don't photos, picture grid, camera frame) | 14 | Aadhaar, PAN, licence, requirements, selfie, tasks done |
| **Map with pin** and the job search status on it | 11 | Waiting for a job, lunch, end shift, Seva, hood |
| **Tier ladder** and **milestone bar** | 12 | Tiers, early payout, Shakti, after logout |
| **Labelled icon button** (SOS, Saathi, coins on the Home header) | 8 C + ~10 B | Every Home |
| **Stat tile** (3D icon + count + label) | 7 | Earnings, early payout, assessment |
| **Amount hero** | 5 | New job, rating, confirm payout |
| **Statement card**, **period switcher**, **rate table** | 11 | Earnings, red cards, rate card |
| Smaller: accordion 4, face rating 3, calendar strip 3, reaction bar 3, rich option card 3, code display 2, video player 2, tour spotlight 2, mobile alert dialog 2, Kavach live 2, others 1 each | ~29 | |

Recurring **B** fills that become components if Orbit's slots are not widened: a full-bleed scene in Empty state's
64 px artwork (7) · a photo in Message card's icon-circle artwork (13) · illustrations larger than Tile's 48 px (4) ·
a large numeral in a Tile or List item leading slot (3) · red and green Absent / Present buttons, which Orbit Button
has no status appearance for (2+).

## What this means

1. **Orbit stays: it is the frame.** 94 % of word regions and three quarters of icon regions need nothing new.
   Replacing it would rebuild the part that works.
2. **The visual layer is a set of expert components on Orbit tokens**, the Composition tier of
   `principles/EXTENDING.md`. The top six (guide character, ring with a number, reward 3D, voice player, hero scene,
   story rings) cover about 110 regions, half of all C. Each passes the rule of three many times over.
3. **Some are asks of core, not new components.** A ring with a number inside is Progress circle with a larger size and
   the value inside; Absent / Present is a status appearance on Button; Empty state and Message card need a
   full-bleed artwork option. These go to Orbit as asks, per `EXTENDING.md` → *Changing core*.
4. **The *Reuse first* ladder needs a guard.** Read literally, step 2 (use an Orbit component wherever one does the
   job) sends 187 picture, shape and number regions to a heading + paragraph component. P1 should outrank it: when the
   nearest Orbit component would make a visual region text-led, the region is built as an expert component instead.

## Limits of this read

- Matched from screenshots. Whether a frame is already built from Orbit instances was not checked (`get_metadata` not
  used).
- Text risk was recomputed here with one definition across all four tables; the readers' own counts differ.
- One call differs between readers: a screen-wide colour on a Button (black, green, red) is A with a note in rows 02–05
  and B in the other rows. It moves at most a handful of regions.
- Rows 04–06 may hold older versions than the working files (`references/master/README.md` § *Known gaps*).
- Pictures, not frames: *Mark leave days*, *Select leave days*, *A benefit: accident insurance* and three *Snabbit
  Store* screens were read from the image. Placeholders on the board (Lorem ipsum, empty story circles, a grey tier
  disc) were counted as drawn.
