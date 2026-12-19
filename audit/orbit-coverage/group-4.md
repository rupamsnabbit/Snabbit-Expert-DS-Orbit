# Group 4 — Master screens against Orbit (rows 09 to 14)

Read 2026-12-19 from *Expert App (Master)* `crIpLr3EAN0l6U9s7HerTj`, page *All flows*, one screenshot per screen node. Read-only.
Status bar, Android navigation bar and home indicator skipped. Region names are what the region does.

Conventions used throughout, so the buckets stay consistent:
- A map behind Home is `shape` → C *Map with pin*. The floating SOS / Saathi / tier buttons over it are one region → C *Labelled icon button* (Button Circle has no label under it, and the tier one carries a 3D medal).
- *Helpful tips and guide* photo circles with a pink unseen ring → C *Story rings* (Avatar holds the photo, but Avatar has no seen/unseen ring and no horizontal story row).
- A 3D medal, coin, red card or gift shown as the hero of a screen → `picture` → C *Reward 3D* (Empty state artwork is 64 and Orbit has no 3D slot). Where the 3D object is 64 or smaller and sits over a headline, it is B on Empty state Custom (artwork slot).
- The five-stop tier track (medals on a line, her face on the current one) → `shape` → C *Tier ladder*.
- A coins count over a fill bar to a target → `shape` → B on Card (Line item *Progress bar*; the coin icon and count fill the Heading line item).
- A dark full-width action is mapped to Button Primary and noted *dark fill*; Orbit Primary is brand.
- Red *Absent* / green *Present* (and red *Logout*) are B: the Button frame fits, but the fill colour carries the meaning and Orbit Button has no status appearance.
- A photo in a Card *Media item* (Photo, Video, Carousel) is A, because the slot is made for it. A photo or illustration in an *artwork* slot (Message card, Card Artwork trailing, Modal sheet Artwork on top, Tile, Empty state) is B, because that slot is drawn as a small icon tile.
- An amount shown at hero size in a Card is B on the *Currency* line item.
- The floating character in a ring (*Voice avatar*) and the play / scrub / volume bar (*Voice player*) are counted on every screen that shows them.

## 09 Tiers — `24:898`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Her tier on Home `45:47351` | Map with her pin and job pins | shape | none | C | | *Map with pin* |
| Her tier on Home `45:47351` | SOS, Saathi, Gold buttons on the map | icon | Button Circle (Tertiary) | C | | *Labelled icon button*; Gold carries a 3D medal |
| Her tier on Home `45:47351` | *Searching for jobs nearby* card with service icon | word | Card Isolated · Artwork trailing | A | | pink glow ring around card not in Card |
| Her tier on Home `45:47351` | Gold Tier card: medal, coins count, bar to 20 | shape | Card Isolated (Line item Heading + Progress bar) | B | | header band is a gold gradient with 3D coin; Progress bar fill is the tier colour |
| Her tier on Home `45:47351` | *Work 2 more days for Diamond Expert* nudge | word | List item: core Standard · Icon medium · Chevron | A | | sits in a blue outlined box, not a plain row |
| Her tier on Home `45:47351` | *More From Snabbit* photo carousel | picture | Message card - Carousel · Artwork trailing | B | | artwork slot filled with a full-bleed photo |
| Her tier on Home `45:47351` | Bottom navigation, Refer tab with ₹4000 badge | icon | Bottom navigation (5 tabs) + Notification badge | A | | badge carries an amount, not a count |
| No tier yet `43:43698` | Hero: dark brown gradient, rings, headline + line | word | Navigation header (Expanded) | C | yes | *Reward 3D* hero; here empty, so the hero is words |
| No tier yet `43:43698` | Coin balance chip top right (3D coin + 4) | number | Notification badge on Avatar | B | | coin 3D in the avatar slot, count as badge |
| No tier yet `43:43698` | Tier track, five medals, her face on the first | shape | none | C | | *Tier ladder*; locked medals carry a lock badge |
| No tier yet `43:43698` | Coins card, 4 of 15 | shape | Card Isolated (Line item Progress bar) | B | | |
| No tier yet `43:43698` | Helpful tips and guide | picture | Avatar (XLarge) | C | | *Story rings* |
| No tier yet `43:43698` | Payout Benefits list heading | word | List heading | A | | |
| No tier yet `43:43698` | Base Pay ₹110/hr, Min G ₹50/hr rows | number | List item: core Standard · Icon large · Label trailing | A | | each row in its own outlined card |
| No tier yet `43:43698` | Other Benefits list heading | word | List heading | A | | |
| No tier yet `43:43698` | Benefits grid, 3 across, locked ones greyed | icon | Tile Action · Artwork large · Disabled | A | | icon and label centred; Tile is left aligned, 164 wide |
| Gold tier `43:44942` | Hero: 3D gold medal, *Gold* | picture | none | C | yes | *Reward 3D*; nearest Orbit is Empty state (64 artwork + headline + paragraph) |
| Gold tier `43:44942` | Coin balance chip | number | Notification badge on Avatar | B | | |
| Gold tier `43:44942` | Tier track | shape | none | C | | *Tier ladder* |
| Gold tier `43:44942` | Coins earned card, 4 of 20, *Week 1* tab under it | shape | Card Isolated (Line item Progress bar) + Tag | B | | *Week 1* tag hangs off the card edge |
| Gold tier `43:44942` | Helpful tips and guide | picture | Avatar | C | | *Story rings* |
| Gold tier `43:44942` | Payout Benefits heading | word | List heading | A | | |
| Gold tier `43:44942` | Base Pay ₹110/hr + 15/hr *Extra* rows | number | List item: core Standard · Icon large · Label trailing + Tag | B | | trailing slot holds two amounts and a Tag; Label trailing is one string |
| Gold tier `43:44942` | Other Benefits heading | word | List heading | A | | |
| Gold tier `43:44942` | Benefits grid, unlocked in tier colour | icon | Tile Action · Artwork large | A | | centred; icon disc in tier colour |
| Pink Diamond tier `43:45648` | Hero: 3D pink diamond, *Pink Diamond Tier* | picture | none | C | yes | *Reward 3D* |
| Pink Diamond tier `43:45648` | Coin balance chip | number | Notification badge on Avatar | B | | |
| Pink Diamond tier `43:45648` | Tier track, last stop | shape | none | C | | *Tier ladder* |
| Pink Diamond tier `43:45648` | Coins card, 14 of 35 | shape | Card Isolated (Line item Progress bar) | B | | |
| Pink Diamond tier `43:45648` | Helpful tips and guide | picture | Avatar | C | | *Story rings* |
| Pink Diamond tier `43:45648` | Payout Benefits heading | word | List heading | A | | |
| Pink Diamond tier `43:45648` | Base Pay / Min G with + extra | number | List item: core Standard · Icon large · Label trailing | B | | two amounts in trailing slot |
| Pink Diamond tier `43:45648` | Other Benefits heading | word | List heading | A | | |
| Pink Diamond tier `43:45648` | Benefits grid, all 12 unlocked | icon | Tile Action · Artwork large | A | | centred |
| Moving up `45:47685` | Full-screen 3D gold medal with glow | picture | Empty state Success | C | yes | *Reward 3D*; medal ~130, Empty state artwork is 64 |
| Moving up `45:47685` | *You are a / Gold Expert* | word | Empty state headline | A | | the headline under the reward |
| Moving down `45:47708` | Hero: faded diamond, *You got demoted*, *Diamond Tier → Gold* | picture | Empty state Warning | C | yes | *Reward 3D* (greyed) |
| Moving down `45:47708` | Tier track, her face on Diamond | shape | none | C | | *Tier ladder* |
| A benefit: health insurance `45:48425` | Navigation header *Health Insurance* | word | Navigation header Fixed | A | | |
| A benefit: health insurance `45:48425` | Cover card: ₹5,00,000, icon disc, name/gender/policy grid | number | Card Isolated · Artwork trailing (Line item Currency + Compact lists) | B | | Currency line item at hero size; four fields as a 2 × 2 grid |
| A benefit: health insurance `45:48425` | *Share* (WhatsApp icon) | word | Button Rect Primary, icon leading | A | | dark fill |
| A benefit: health insurance `45:48425` | *Call insurance support* | word | Button Rect Secondary | A | | |
| A benefit: health insurance `45:48425` | Nominee details heading | word | List heading | A | | |
| A benefit: health insurance `45:48425` | *Add your family details* warning row | word | Banner Warning Low (icon artwork, chevron) | A | | one line, no heading |
| A benefit: health insurance `45:48425` | Helpful tips and guide | picture | Avatar | C | | *Story rings* |
| A benefit: health insurance `45:48425` | Cashless hospitals near you, *Explore* | word | List item: core Standard · Icon small · Button | A | | in an outlined card; button dark |
| A benefit: accident insurance `34:234623` (picture) | Header *Accident Insurance* + *Overtime* tag | word | Navigation header + Tag | A | | slot is a phone screenshot, read as a picture |
| A benefit: accident insurance `34:234623` (picture) | Cover card ₹2 Lakhs, shield disc | number | Card Isolated · Artwork trailing (Line item Currency) | B | | |
| A benefit: accident insurance `34:234623` (picture) | *Share*, *Call insurance support* | word | Button Rect Primary / Secondary | A | | dark fill |
| A benefit: accident insurance `34:234623` (picture) | Nominee details + warning row | word | List heading + Banner Warning Low | A | | |
| A benefit: accident insurance `34:234623` (picture) | Helpful tips, one shield story | picture | Avatar | C | | *Story rings* |
| A benefit: accident insurance `34:234623` (picture) | Cashless hospitals row | word | List item: core Standard · Button | A | | |
| A benefit: red card waiver `43:46673` | Header *Penalty waiver* + Pink Diamond tag | word | Navigation header + Tag (icon leading) | A | | |
| A benefit: red card waiver `43:46673` | Confetti, torn red card, *3 Red cards waived off*, *You saved ₹150* | picture | Empty state Custom (artwork slot) | B | | artwork slot = torn red card 3D (~60); confetti is outside Orbit |
| A benefit: red card waiver `43:46673` | *Go back* | word | Button dock, Secondary | A | | |

## 09 Coins and streak — `45:43841`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Snabbit Coins `45:46389` | Hero: night gradient, 3D coin pile, *Snabbit Coins 40* with coin | picture | Navigation header Expanded | C | yes | *Reward 3D*; balance number sits on the hero |
| Snabbit Coins `45:46389` | Three ways to earn: Early Login, Perfect Job, Daily Streak | icon | Tile Action · Artwork custom | B | | artwork slot = glossy 3D glyph (~48), centred over label |
| Snabbit Coins `45:46389` | *How to earn Gold coins*, collapsible, with story circles | picture | Avatar | C | | *Story rings*; the expand chevron is an accordion Orbit lacks |
| Coins for one day `45:48909` | Scrim over the coins page | — | Modal overlay Dark | A | | |
| Coins for one day `45:48909` | Floating day card with close disc above it | word | Modal sheet (nearest) | C | | *Floating sheet*: centred card, close button outside; Dialog is web 480 |
| Coins for one day `45:48909` | Day header *2 Mar, Tue* with coin total | number | List item: core Compact · Label trailing | B | | trailing slot = coin Tag with 3D coin |
| Coins for one day `45:48909` | Breakdown rows: Early Login 0, Perfect Job 6, Attendance Streak 2 | number | List item: core Compact · Label trailing | A | | coin icon before each number |
| Coins for one day `45:48909` | *You missed early login today* with coin | word | Banner Critical Low | A | | |
| Coins for one day `45:48909` | Day list behind (4 Mar, Thu … coin 2 ›) | number | List item: core Compact · Chevron + Label trailing | A | | |
| Early logins `62:55972` | Navigation header *Early logins* | word | Navigation header Fixed | A | | |
| Early logins `62:55972` | Stat band: *Early Logins done 6* + 3D arrow on blue gradient | number | Card Isolated · Artwork trailing (Line item Currency) | B | | number at display size; artwork slot = 3D arrow; gradient fill |
| Early logins `62:55972` | Week strip Mo–Su, done days filled blue | shape | none | C | | *Calendar strip* |
| Early logins `62:55972` | *Early Logins Tracker* heading | word | List heading | A | | |
| Early logins `62:55972` | Week groups (Week 1 · Silver … Week 5 · No Tier), tier icon, coin total, expand | number | List item: core Standard · Icon small · Chevron + Label trailing | B | | trailing slot = coin Tag; tier-tinted gradient fill; expand is an accordion Orbit lacks |
| Early logins `62:55972` | Day rows in the open week (1 Mar, Mon … coin 2) | number | List item: core Standard · Custom artwork · Label trailing | A | | each row is an outlined card; artwork is a grey placeholder disc |
| Early logins `62:55972` | Helpful tips and guide | picture | Avatar | C | | *Story rings* |
| Perfect jobs `62:56313` | Navigation header *Perfect Jobs* | word | Navigation header Fixed | A | | |
| Perfect jobs `62:56313` | Stat band: *Perfect jobs done 18* + 3D OK hand on green gradient, date range | number | Card Isolated · Artwork trailing (Line item Currency) | B | | as Early logins, no week strip |
| Perfect jobs `62:56313` | *Perfect Job Tracker* heading | word | List heading | A | | |
| Perfect jobs `62:56313` | Week groups | number | List item: core Standard · Chevron + Label trailing | B | | as Early logins |
| Perfect jobs `62:56313` | Day rows | number | List item: core Standard · Label trailing | A | | |
| Perfect jobs `62:56313` | Helpful tips and guide | picture | Avatar | C | | *Story rings* |
| Daily streak `62:56642` | Navigation header *Streak* | word | Navigation header Fixed | A | | |
| Daily streak `62:56642` | Stat band: *Your Current Streak 3* + 3D flame on pink gradient | number | Card Isolated · Artwork trailing (Line item Currency) | B | | |
| Daily streak `62:56642` | Streak strip Mo–Su, coins over days, pink pill run 1–7 | shape | none | C | | *Calendar strip* |
| Daily streak `62:56642` | *Streak Calendar* heading | word | List heading | A | | |
| Daily streak `62:56642` | Week groups | number | List item: core Standard · Chevron + Label trailing | B | | |
| Daily streak `62:56642` | Day rows | number | List item: core Standard · Label trailing | A | | |
| Daily streak `62:56642` | Helpful tips and guide | picture | Avatar | C | | *Story rings* |
| Streak earned `45:46571` | Back button only | icon | Navigation header Fixed (no title) | A | | |
| Streak earned `45:46571` | Big pink flame with *2* inside | picture | Empty state Custom | C | yes | *Reward 3D* (flat flame holding the count, ~150 tall; Empty state artwork 64) |
| Streak earned `45:46571` | *2 Earned* coin chip | number | Tag Display, icon leading | A | | yellow fill |
| Streak earned `45:46571` | *You are on a 2 day Streak* | word | Empty state headline | A | | |
| Streak earned `45:46571` | Week strip with streak pills and today dashed | shape | none | C | | *Calendar strip* |
| Streak earned `45:46571` | *Continue* | word | Button dock, Primary | A | | |

## 10 Referral — `24:945`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Invite on Home `47:48179` | SOS, Saathi, coins 30 buttons over pink band | icon | Button Circle (Tertiary) | C | | *Labelled icon button* |
| Invite on Home `47:48179` | Shift card header *Welcome to Snabbit!* + her photo | word | Card Isolated (Line item Heading) + Avatar | A | | pink gradient band |
| Invite on Home `47:48179` | Date tile 7 FEB, Tuesday, 7:00 AM – 12:00 PM | number | List item: core Standard · Custom artwork · Label trailing | B | | artwork slot = calendar date tile; clock icon before time |
| Invite on Home `47:48179` | Earning Potential ₹800 – ₹1000 | number | List item: core Compact · Icon small · Label trailing | A | | |
| Invite on Home `47:48179` | *LOGIN WITHIN 4:23* ring | shape | Progress circle | C | | *Timer ring*: stadium-shaped ring with the time inside; Progress circle is round, label outside |
| Invite on Home `47:48179` | *Login* | word | Button Rect Primary | A | | inside the card |
| Invite on Home `47:48179` | Saheli invite promo: character, reward path ₹500 → ₹2,000 → ₹6,500, *Invite Saheli*; gold-coin card peeking | picture | Message card - Carousel · Artwork top | B | | artwork slot = full illustration (~200 tall; Artwork top is 132); dark button |
| Invite on Home `47:48179` | Carousel position bar | shape | Page controls | A | | drawn as a bar, not dots |
| Invite on Home `47:48179` | Bottom navigation with ₹4000 badge | icon | Bottom navigation + Notification badge | A | | |
| Saheli referral page `47:49433` | Back, info, language select | icon | Navigation header (icon actions) + Select Small | A | | |
| Saheli referral page `47:49433` | Hero: *Saheli* logotype, character, reward path After 70 days ₹8,000 … | picture | none | C | yes | *Hero illustration*; nearest Orbit (Message card Artwork top, Card Media top) would push the amounts into heading text |
| Saheli referral page `47:49433` | *Bumper Contest* + *Saheli lao, rewards jeeto* | word | List heading (two lines) | A | | centred; emoji trophy in the line |
| Saheli referral page `47:49433` | Prize podium: cooler 2nd, 1 g gold coin 1st, phone 3rd | picture | none | C | | *Prize podium* |
| Saheli referral page `47:49433` | *Refer Saheli* | word | Button dock, Primary | A | | |
| Referral rules `47:49709` | Scrim, close disc above sheet | icon | Modal overlay + Button Circle | A | | close sits outside the sheet |
| Referral rules `47:49709` | Sheet title *Saheli Referral Rules* | word | Modal sheet + Sheet header | A | | |
| Referral rules `47:49709` | Four numbered rule cards, title + paragraph | word | Progress steps (vertical, numbered) | A | | each step in an outlined card |
| Choose saheli to refer `47:49906` | Header *Refer Saheli* + language select | word | Navigation header + Select Small | A | | |
| Choose saheli to refer `47:49906` | *Add manually* | word | Button Rect Secondary, icon leading | A | | |
| Choose saheli to refer `47:49906` | *Choose saheli to refer* + *Select all* | word | List heading with button | A | | leading contacts icon |
| Choose saheli to refer `47:49906` | Search contact | icon | Search field | A | | |
| Choose saheli to refer `47:49906` | Contact rows, name + number + check | word | List item: control · Check | A | | |
| Choose saheli to refer `47:49906` | *2 Selected* + *Invite via Whatsapp* | word | Button dock, Primary icon leading | A | | green fill; count label beside button |
| Her referrals `47:49951` | Header *Saheli Referrals* + *Raise a dispute* | word | Navigation header + Button Small Secondary | A | | |
| Her referrals `47:49951` | Voice player: play, scrubber, volume | icon | none | C | | *Voice player* |
| Her referrals `47:49951` | Status filters In Progress, Completed, Ready to claim, Claimed | word | Tag Selection (or Button group) | A | | |
| Her referrals `47:49951` | Ready-to-claim card: avatar, name, *Day 7 completed*, call, WhatsApp, *Claim Bonus ₹2,000* | word | List item: core Standard · Custom · Two buttons + Card Button item Full width | A | | green outline and button |
| Her referrals `47:49951` | Other referral cards: status in colour (Day 1 completed, Training pending, Training failed) | word | List item: core Standard · Custom · Two buttons | A | | each in an outlined card; failed card has red outline |
| One saheli's progress `47:49975` | Header *Saheli Referral Details* + *Raise a dispute* | word | Navigation header + Button Small Secondary | A | | |
| One saheli's progress `47:49975` | Voice player | icon | none | C | | *Voice player* |
| One saheli's progress `47:49975` | Saheli row: avatar, Lakshmi Devi, House help | word | List item: core Standard · Custom | A | | |
| One saheli's progress `47:49975` | *Claim Bonus ₹500* | word | Button Rect Primary | A | | green fill |
| One saheli's progress `47:49975` | Milestone timeline: green check discs, dates, unlocked ₹500 | shape | Progress steps (vertical, bulleted) | B | | step bullet = check disc; trailing slot holds lock icon + amount |
| One saheli's progress `47:49975` | Current step: *Present for 10 Days*, locked ₹2,000, bar with 4 knob to 10 days | shape | Progress bar - Determinate | B | | label slot = count bubble on the knob and lock at the end; paragraph above |
| One saheli's progress `47:49975` | *Call*, *WhatsApp* | word | Button Pill Secondary Small, icon leading | A | | |
| Bonus sent to her bank `47:50002` | Header *Saheli Referrals* | word | Navigation header Fixed | A | | |
| Bonus sent to her bank `47:50002` | Voice player | icon | none | C | | *Voice player* |
| Bonus sent to her bank `47:50002` | Confetti, green check disc, *₹ 1,800*, *Money has been sent…*, *₹200 deducted as Income tax* | number | Empty state Success | B | | headline slot = amount at display size; confetti outside Orbit |
| Bonus sent to her bank `47:50002` | Bank row: State Bank of India, A/C, *Primary bank* | word | List item: core Standard · Custom · Badge (as Tag) | A | | bank icon with verified tick |
| Bonus sent to her bank `47:50002` | UTR ID chip | number | Tag Display | A | | |
| Bonus sent to her bank `47:50002` | *Choose saheli to refer* card with two-women illustration | picture | Card Isolated · Artwork trailing | B | | artwork slot = illustration over a mint header band |
| Bonus sent to her bank `47:50002` | Search contact + contact rows with check | word | Search field + List item: control · Check | A | | |
| Bumper contest leaderboard `47:50197` | Header *Saheli Bumper Contest* + language select | word | Navigation header + Select Small | A | | |
| Bumper contest leaderboard `47:50197` | Prize podium on purple band | picture | none | C | | *Prize podium* |
| Bumper contest leaderboard `47:50197` | *View contest rules* + *Ends on 23 March 2026* | word | Button Pill Secondary + Tag Display icon leading | A | | |
| Bumper contest leaderboard `47:50197` | *Leaderboard* heading | word | List heading | A | | |
| Bumper contest leaderboard `47:50197` | Ranked rows: 3D medal or rank, photo, name, Earnings ₹20,000; her row highlighted | number | List item: core Standard · Custom artwork · Label trailing | B | | leading slot holds rank medal + photo (two items); each row an outlined card |
| Bumper contest leaderboard `47:50197` | Pinned *Maya Patel (You)* row | number | List item: core Standard · Custom · Label trailing | B | | sticky above dock |
| Bumper contest leaderboard `47:50197` | *Get 3 more sahelis to enter top 3* with up arrow | word | List item: core Compact · Icon small | A | | |
| Bumper contest leaderboard `47:50197` | *Refer Saheli* | word | Button dock, Primary | A | | |

## 10 Bonuses and notifications — `47:48132`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Shakti Bonus `48:49457` | Header, *Expert ID: 14586* as title | word | Navigation header Fixed | A | | |
| Shakti Bonus `48:49457` | *Shakti Bonus* title | word | List heading | A | | centred, blue |
| Shakti Bonus `48:49457` | Four levels: 3D badges G, C, S, P with name and ₹1,000 … ₹6,000 | picture | Tile (×4) | C | | *Reward 3D* (row of level badges with amounts) |
| Shakti Bonus `48:49457` | Job hours 24, Full Shifts 28, Ratings 4.65: icon, count, bar with badge markers at 22 / 24 / 28 | shape | Progress bar - Determinate | C | | *Milestone bar*: threshold markers carry 3D level badges; Orbit bar has a label only, indicator brand-only |
| Shakti Bonus `48:49457` | Sunday Full Shifts 4: four segments, badge at end | shape | Progress bar - Stepped | B | | end marker = level badge |
| Shakti Bonus `48:49457` | *🎉 Gold tier won!* footer | word | Banner Success Low | A | | emoji in the line |
| Notifications tab on Home `49:49533` | SOS, Saathi, coins 30 buttons | icon | Button Circle (Tertiary) | C | | *Labelled icon button* |
| Notifications tab on Home `49:49533` | Shift card: *Tuesday, 7 February*, *7:00 AM – 12:00 PM* | number | Card Isolated (Line item Eyebrow + Heading) | A | | |
| Notifications tab on Home `49:49533` | You can earn ₹800 – ₹1000 | number | List item: core Compact · Icon small · Label trailing | A | | |
| Notifications tab on Home `49:49533` | *Mark attendance for tomorrow* + red *Absent* / green *Present* | word | List item: core Compact · Icon small + Button Rect ×2, icon leading | B | | the fill colour is the meaning; Orbit Button has no status appearance |
| Notifications tab on Home `49:49533` | More From Snabbit: *Refer and earn upto ₹4000* with photo | picture | Message card - Carousel · Artwork trailing | B | | artwork slot = full-bleed photo; amount at display size in the heading |
| Notifications tab on Home `49:49533` | *UPI ID/ Bank details missing* + *Add* | word | Banner Critical Low with button | A | | pinned above the nav |
| Notifications tab on Home `49:49533` | Bottom navigation | icon | Bottom navigation + Notification badge | A | | |
| Notification Centre `49:50063` | Header *Notification Centre* + saved icon | word | Navigation header Fixed | A | | |
| Notification Centre `49:50063` | Stories row: tall photo cards, pink ring when unseen | picture | Avatar | C | | *Story rings* (rectangular here) |
| Notification Centre `49:50063` | Filters All, Information, Alert, Training, Incentive | word | Tag Selection | A | | |
| Notification Centre `49:50063` | Post cards: icon, title, time, full-bleed photo / video / carousel with view count, paragraph | picture | Card Feed · Media middle (Media item Photo, Video, Carousel) | A | | placeholder text in the frames; view-count overlay not in Card |
| Notification Centre `49:50063` | Reaction bar: heart, 🔥 2, 👍 1, 😍 1, 🙏 120, save | icon | Tag Selection (nearest) | C | | *Reaction bar* (emoji + count chips) |
| A post opened `49:50274` | Back and close over the photo | icon | Modal full screen (immersive) | A | | |
| A post opened `49:50274` | Full-screen photo with title and paragraph over it | picture | Card Isolated · Artwork background | B | | artwork-background slot = full-screen photo |
| A post opened `49:50274` | Reaction bar on dark | icon | Tag Selection (nearest) | C | | *Reaction bar* |
| Saved posts `49:50334` | Back header | icon | Navigation header Fixed | A | | |
| Saved posts `49:50334` | *Saved Posts* heading | word | List heading | A | | |
| Saved posts `49:50334` | Post cards (photo, video) | picture | Card Feed · Media middle | A | | |
| Saved posts `49:50334` | Reaction bars, save filled | icon | Tag Selection (nearest) | C | | *Reaction bar* |

## 11 Rate card — `58:50202`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| My Rate Card `59:235012` | Header, *Expert ID: 14586* | word | Navigation header Fixed | A | | |
| My Rate Card `59:235012` | Month and hood switcher: ‹ *March 2025 / Raheja Vihar* › | word | Button Square Secondary ×2 + text | A | | |
| My Rate Card `59:235012` | *VISHWAAS* rate-card banner: logotype, tagline, photo | picture | Message card Dark · Artwork trailing | B | | artwork slot = photo; logotype as heading |
| My Rate Card `59:235012` | *Daily Earnings ›* + speaker | word | List heading with icon button | A | | speaker plays the rule |
| My Rate Card `59:235012` | Min G table: 5 tiers × Mon–Fri / Sat / Sun, ₹350 / ₹400 | number | none | C | | *Rate table*; tier icon leads each row |
| My Rate Card `59:235012` | *Or* divider | — | Divider Section | A | | label in the rule |
| My Rate Card `59:235012` | *Job Earnings* heading | word | List heading | A | | |
| My Rate Card `59:235012` | Job Earnings: five tier tables (Silver *Your tier*, No Tier, Gold, Diamond, Pink Diamond), Work + Check In + Summer Bonus + Distance Bonus = Base Pay | number | none | C | | *Rate table* ×5, tier-tinted header band, + and = between rows |
| My Rate Card `59:235012` | *Shakti Bonus ›* + speaker | word | List heading with icon button | A | | |
| My Rate Card `59:235012` | Shakti table: 3D C / S / P badges, ₹1,500 / ₹2,000 / ₹3,000, shifts, rating, Sundays | number | none | C | | *Rate table* with 3D badge column heads |
| My Rate Card `59:235012` | *Other Income & Deductions* + speaker | word | List heading with icon button | A | | |
| My Rate Card `59:235012` | Income Tax 1% ›, Tips *Check* › | word | List item: core Compact · Chevron + Label trailing | A | | each in an outlined card |
| My Rate Card `59:235012` | *Penalties* heading | word | List heading | A | | |
| My Rate Card `59:235012` | *Red Cards ›* received this month, red card + 5 | number | List item: core Standard · Badge | B | | trailing = red card icon + count chip; Orbit Badge layout is a dot only |

## 12 Attendance: marking the next days — `71:18614`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Home, tomorrow not marked `71:18986` | Bell with count 1 | icon | Button Circle Tertiary + Notification badge | A | | |
| Home, tomorrow not marked `71:18986` | SOS, Saathi, coins 30 buttons | icon | Button Circle (Tertiary) | C | | *Labelled icon button* |
| Home, tomorrow not marked `71:18986` | *Tomorrow*, 8 Feb, 2026, Wednesday, calendar icon | word | List item: core Standard · Icon medium | A | | card header band |
| Home, tomorrow not marked `71:18986` | *Shift- 7:00 AM – 12:00 PM* | number | List item: core Compact | A | | |
| Home, tomorrow not marked `71:18986` | Red *Absent* / green *Present* | word | Button Rect ×2, icon leading | B | | the fill colour is the meaning; no status appearance in Button |
| Home, tomorrow not marked `71:18986` | More From Snabbit: *Refer and earn upto ₹4000* with photo | picture | Message card - Carousel · Artwork trailing | B | | artwork slot = full-bleed photo |
| Home, tomorrow not marked `71:18986` | Bottom navigation | icon | Bottom navigation + Notification badge | A | | |
| Sheet 1: mark tomorrow `71:19196` | Scrim over Home, close disc above the sheet | icon | Modal overlay + Button Circle | A | | close sits outside the sheet |
| Sheet 1: mark tomorrow `71:19196` | Calendar pictogram on pink disc | picture | Modal sheet · Artwork on top | B | | artwork slot = calendar illustration |
| Sheet 1: mark tomorrow `71:19196` | *Mark attendance for tomorrow* | word | Sheet header | A | | centred |
| Sheet 1: mark tomorrow `71:19196` | Wednesday, 8 February, 7:00 AM – 12:00 PM | number | Card Isolated (Line item Eyebrow + Heading) | A | | grey box |
| Sheet 1: mark tomorrow `71:19196` | Red *Absent* / green *Present* | word | Button dock, Button Rect ×2 | B | | fill colour is the meaning |
| Sheet 2: mark Thursday `71:19377` | Scrim over Home, close disc above the sheet | icon | Modal overlay + Button Circle | A | | close sits outside the sheet |
| Sheet 2: mark Thursday `71:19377` | Calendar pictogram on pink disc | picture | Modal sheet · Artwork on top | B | | artwork slot = calendar illustration |
| Sheet 2: mark Thursday `71:19377` | *Mark attendance for Thursday* | word | Sheet header | A | | centred |
| Sheet 2: mark Thursday `71:19377` | Thursday, 9 February, 7:00 AM – 12:00 PM | number | Card Isolated (Line item Eyebrow + Heading) | A | | grey box |
| Sheet 2: mark Thursday `71:19377` | Red *Absent* / green *Present*, each with a red-card 0 chip | word | Button dock, Button Rect ×2 + Tag | B | | fill colour is the meaning; red-card count inside the button |
| Sheet 2: mark Thursday `71:19377` | Floating voice guide: character face in a progress ring with pause | picture | Avatar + Progress circle | C | | *Voice avatar* |
| Home after marking `71:19700` | Bell, SOS, Saathi, coins | icon | Button Circle + Notification badge | C | | *Labelled icon button* (bell itself is A, counted here as one region) |
| Home after marking `71:19700` | *Tomorrow* 8 Feb, 2026 + *Change* | word | List item: core Standard · Icon medium · Button | A | | Change is a tertiary text button with icon |
| Home after marking `71:19700` | 7:00 AM – 12:00 PM with green check *Present* | icon | List item: core Compact · Label trailing + Tag Display icon leading | A | | status by icon + colour + word |
| Home after marking `71:19700` | More From Snabbit carousel | picture | Message card - Carousel · Artwork trailing | B | | photo in artwork slot |
| Home after marking `71:19700` | Bottom navigation | icon | Bottom navigation + Notification badge | A | | |
| Home, tomorrow Present `71:19908` | Bell, SOS, Saathi, coins | icon | Button Circle + Notification badge | C | | *Labelled icon button* (bell itself is A, counted here as one region) |
| Home, tomorrow Present `71:19908` | *Tomorrow* 8 Feb, 2026 + *Change* | word | List item: core Standard · Icon medium · Button | A | | Change is a tertiary text button with icon |
| Home, tomorrow Present `71:19908` | 7:00 AM – 12:00 PM with green check *Present* | icon | List item: core Compact · Label trailing + Tag Display icon leading | A | | status by icon + colour + word |
| Home, tomorrow Present `71:19908` | More From Snabbit carousel | picture | Message card - Carousel · Artwork trailing | B | | photo in artwork slot |
| Home, tomorrow Present `71:19908` | Bottom navigation | icon | Bottom navigation + Notification badge | A | | |
| Home, tomorrow Absent `71:20116` | Bell, SOS, Saathi, coins | icon | Button Circle + Notification badge | C | | *Labelled icon button* (bell itself is A, counted here as one region) |
| Home, tomorrow Absent `71:20116` | *Tomorrow* 8 Feb, 2026 + *Change* | word | List item: core Standard · Icon medium · Button | A | | Change is a tertiary text button with icon |
| Home, tomorrow Absent `71:20116` | 7:00 AM – 12:00 PM with red cross *Absent* | icon | List item: core Compact · Label trailing + Tag Display icon leading | A | | status by icon + colour + word |
| Home, tomorrow Absent `71:20116` | More From Snabbit carousel | picture | Message card - Carousel · Artwork trailing | B | | photo in artwork slot |
| Home, tomorrow Absent `71:20116` | Bottom navigation | icon | Bottom navigation + Notification badge | A | | |
| Home, tomorrow Weekly Off `71:20324` | Bell, SOS, Saathi, coins | icon | Button Circle + Notification badge | C | | *Labelled icon button* (bell itself is A, counted here as one region) |
| Home, tomorrow Weekly Off `71:20324` | *Tomorrow* 8 Feb, 2026 + *Change* | word | List item: core Standard · Icon medium · Button | A | | Change is a tertiary text button with icon |
| Home, tomorrow Weekly Off `71:20324` | 7:00 AM – 12:00 PM with moon *Weekly Off* | icon | List item: core Compact · Label trailing + Tag Display icon leading | A | | status by icon + colour + word |
| Home, tomorrow Weekly Off `71:20324` | More From Snabbit carousel | picture | Message card - Carousel · Artwork trailing | B | | photo in artwork slot |
| Home, tomorrow Weekly Off `71:20324` | Bottom navigation | icon | Bottom navigation + Notification badge | A | | |

## 12 Attendance: changing it from Profile — `71:20405`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Profile, Attendance row `71:20777` | *Profile* large title | word | Navigation header Expanded | A | | |
| Profile, Attendance row `71:20777` | Profile card: photo placeholder, Reema Saju, #SNAB2413, ★ 4.2 | word | List item: core Standard · Custom (Avatar) · Label trailing + Star rating | A | | outlined card, rating in a chip |
| Profile, Attendance row `71:20777` | *UPI ID/ Bank details missing* + *Add* | word | Banner Critical Low with button | A | | |
| Profile, Attendance row `71:20777` | *Earnings & Payments*: Monthly earnings ₹24,000 ›, Payout history ›, Early Payout NEW › | word | List heading + List item: core Compact · Icon small · Chevron + Label trailing | A | | NEW is a Tag beside the chevron |
| Profile, Attendance row `71:20777` | *Shift & Availability*: Attendance NEW ›, Apply leave › | word | List heading + List item: core Compact · Icon small · Chevron | A | | |
| Profile, Attendance row `71:20777` | Bottom navigation, four tabs here | icon | Bottom navigation + Notification badge | A | | four tabs, not five |
| Attendance page `71:21078` | Header *Attendance and shift* | word | Navigation header Fixed | A | | |
| Attendance page `71:21078` | Day cards ×2: date, *7:00 AM – 12:00 PM*, green check *Present*, lock or *Change* | number | Card Isolated (Line item Eyebrow + Heading) + List item: core Compact · Tag + Button | A | | status by icon + colour + word |
| Change Wednesday `71:21239` | Scrim, close disc | icon | Modal overlay + Button Circle | A | | |
| Change Wednesday `71:21239` | Money jar pictogram | picture | Modal sheet · Artwork on top | B | | artwork slot = jar of notes illustration |
| Change Wednesday `71:21239` | *You can earn ₹800 tomorrow* / *Change your attendance?* | number | Sheet header (title + description) | A | | amount in green inside the title |
| Change Wednesday `71:21239` | Red *Absent* / green *Present* | word | Button dock, Button Rect ×2 | B | | fill colour is the meaning |
| To Absent, 3 red cards `71:21375` | Scrim, close disc | icon | Modal overlay + Button Circle | A | | |
| To Absent, 3 red cards `71:21375` | Three 3D red cards *-50* on a red-tint sheet top | picture | Modal sheet · Artwork on top | C | | *Reward 3D* (red card penalty, three across, ~230 wide) |
| To Absent, 3 red cards `71:21375` | *Are you sure you want to change attendance?* | word | Sheet header | A | | |
| To Absent, 3 red cards `71:21375` | Floating voice guide | picture | Avatar + Progress circle | C | | *Voice avatar* |
| To Absent, 3 red cards `71:21375` | Red *Absent* with red card 3 / green *Present* | word | Button dock, Button Rect ×2 + Tag | B | | fill colour is the meaning |
| Attendance Updated `71:21598` | *Attendance Updated* toast with check, at top | word | Snackbar (icon leading) | A | | shown at the top on a success fill |
| Attendance Updated `71:21598` | Day cards ×2, Wednesday red cross *Absent* | number | Card Isolated + List item: core Compact · Tag + Button | A | | |
| Wednesday is Absent `71:21733` | Header *Attendance and shift* | word | Navigation header Fixed | A | | |
| Wednesday is Absent `71:21733` | Day cards ×2 | number | Card Isolated + List item: core Compact · Tag + Button | A | | |
| Attendance page after cutoff `71:21867` | Header | word | Navigation header Fixed | A | | |
| Attendance page after cutoff `71:21867` | Day cards ×2, Wednesday locked | number | Card Isolated + List item: core Compact · Tag | A | | lock icon in place of Change |
| Attendance page, Smart Shift `71:22024` | Header | word | Navigation header Fixed | A | | |
| Attendance page, Smart Shift `71:22024` | Day cards ×4, two shifts a day | number | Card Isolated + List item: core Compact · Tag + Button | A | | |

## 13 Emergency logout — `59:255562`

Both screens sit over a dimmed Home; the Home behind is not counted again (it is audited in row 09 and row 12).

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| *Emergency logout will lead to* sheet `68:181155` | Scrim over Home, close disc | icon | Modal overlay + Button Circle | A | | |
| *Emergency logout will lead to* sheet `68:181155` | *Shift ending in 01h : 36m : 12s* chip on the sheet edge | number | Tag Display (critical) | A | | live countdown in a tag |
| *Emergency logout will lead to* sheet `68:181155` | *Emergency logout will lead to* | word | Sheet header | A | | red-tint sheet top |
| *Emergency logout will lead to* sheet `68:181155` | Three consequences: 3D red card *-50* (1 Red Card), *FULL SHIFT* card (Miss Full Shift), ₹ note (Lose ₹250) | picture | none (Tile ×3 nearest) | C | yes | *Reward 3D* (row of three penalty objects with captions); Tile would lead with label |
| *Emergency logout will lead to* sheet `68:181155` | *Go back* / red *Logout* with red card 1 | word | Button dock, Secondary + Rect + Tag | B | | Logout fill is red: the colour is the meaning |
| Red card moment, *EMERGENCY LOGOUT* `68:181550` | Red-tinted overlay, 3D *-50* red card with rays, *EMERGENCY LOGOUT* ribbon | picture | Modal overlay (Dark / Light only) | C | | *Reward 3D* (red card moment); ribbon and red tint not in Orbit |

## 14 Change shift or hood — `58:50728` (360 × 800)

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Choose what to change `61:55544` | Back + *Select an option* | word | Navigation header Expanded | A | | |
| Choose what to change `61:55544` | Three option cards: radio, label, large picture (clock, map with pin, two experts) | picture | Tile Selection · Radio · Artwork custom | B | | artwork slot = illustration ~100 tall, trailing; Tile artwork is 48 and leads; Tile puts the radio trailing |
| Choose what to change `61:55544` | Floating voice guide with replay | picture | Avatar | C | | *Voice avatar* |
| Choose what to change `61:55544` | *Confirm* | word | Button dock, Primary | A | | |
| Listen to the example `61:56375` | Close + subtitles icon | icon | Navigation header (icon actions) | A | | |
| Listen to the example `61:56375` | *Please Listen to this carefully...* | word | List heading (centred) | A | | |
| Listen to the example `61:56375` | Example card: map icon, *Place*, *"HSR"* on blue gradient | word | Card Isolated · Artwork background | B | | artwork background = blue gradient with grid pattern |
| She says the place `61:56405` | Close | icon | Navigation header | A | | |
| She says the place `61:56405` | Example card *Place "HSR"* | word | Card Isolated · Artwork background | B | | |
| She says the place `61:56405` | Live transcript *"मुझे HSR या Bellandur में काम...* fading in | word | none | C | | *Voice input* (live transcript) |
| She says the place `61:56405` | Listening ring: gradient ring, waveform, glow at screen foot | shape | Progress circle (nearest) | C | | *Voice input* (mic ring); 120 across, Progress circle max 64 |
| She says the place `61:56405` | *Select* fallback with keyboard icon | word | Button Pill Secondary, icon leading | A | | |
| Confirm what you said `61:56456` | Back + *Confirm what you said* | word | Navigation header Expanded | A | | |
| Confirm what you said `61:56456` | Sentence with HSR and Bellandur highlighted | word | none (Tag inline nearest) | C | | *Voice input* (recognised words highlighted) |
| Confirm what you said `61:56456` | *Place* HSR Layout, Bellandur ›, pin disc | word | List item: core Standard · Icon large · Chevron | A | | outlined card |
| Confirm what you said `61:56456` | Floating voice guide with mic | picture | Avatar | C | | *Voice avatar* |
| Confirm what you said `61:56456` | *Find work* / *Select instead* with mic | word | Button dock, Primary + Secondary | A | | |
| Open slots `61:56565` | Header *Open slots* | word | Navigation header Fixed | A | | |
| Open slots `61:56565` | *Filters* dropdown | word | Select (icon leading) | A | | |
| Open slots `61:56565` | Hood groups: pin, HSR Sector 7 … 11, *5.5 km from your home*, expand chevron | number | List item: core Standard · Icon small · Chevron | A | | each an outlined card that expands; Orbit has no accordion |
| Open slots `61:56565` | Slot row: radio, *Best match*, 9:00 AM to 5:00 PM + speaker, 8 hours, *Earn up to ₹22,000* | number | List item: control · Radio + Label trailing | B | | paragraph slot holds tag, time, speaker and duration; trailing holds the amount |
| Open slots `61:56565` | Floating voice guide | picture | Avatar | C | | *Voice avatar* |
| Open slots `61:56565` | *Confirm* | word | Button dock, Primary | A | | |
| Confirm your move `61:56753` | Header *Confirm your move* | word | Navigation header Fixed | A | | |
| Confirm your move `61:56753` | New hood card: *New hood* tag, HSR Sector 7, HSR, pink city landmark picture | picture | Card Isolated · Artwork trailing | B | | artwork slot = landmark illustration |
| Confirm your move `61:56753` | Old vs New: clock, 9 AM – 5 PM, 8 hours, up to ₹20,000 → ₹22,000 | number | none | C | | *Compare columns* (old greyed, new bold) |
| Confirm your move `61:56753` | Floating voice guide | picture | Avatar | C | | *Voice avatar* |
| Confirm your move `61:56753` | *Move to HSR Sector 7* | word | Button dock, Primary | A | | |
| Starts in 3 days `61:56879` | Scrim, close disc | icon | Modal overlay + Button Circle | A | | |
| Starts in 3 days `61:56879` | Glowing date tile TUE 13 OCT | shape | Modal sheet · Artwork on top | B | | artwork slot = calendar date tile with the real date |
| Starts in 3 days `61:56879` | *Starts in 3 days* / HSR Sector 7, 9 AM – 5 PM | number | Sheet header (title + description) | A | | |
| Starts in 3 days `61:56879` | Floating voice guide (playing) | picture | Avatar + Progress circle | C | | *Voice avatar* |
| Starts in 3 days `61:56879` | *Confirm* | word | Button dock, Primary | A | | |
| You're moving `61:57022` | Large green check, *You're moving to HSR Sector 7*, clock 9 AM – 5 PM, *From Tue 13 Oct* | icon | Empty state Success | B | | check disc ~120, Empty state artwork 64; two detail lines in place of a paragraph |
| You're moving `61:57022` | *Go to Home* | word | Button dock, Primary | A | | |

## 14 Seva and Snabbit store — `64:55588`

Three of the four store slots are pictures (phone screenshots with a real status bar, 393 × 879): `59:256701`, `59:256685`, `59:256693`. They were read as pictures.

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Seva `64:56538` | Header *Seva* | word | Navigation header Fixed | A | | |
| Seva `64:56538` | Map with pink women-safe place pins | shape | none | C | | *Map with pin* |
| Seva `64:56538` | Sheet title *Snabbit Seva* | word | Modal sheet + Sheet header | A | | non-modal sheet over the map |
| Seva `64:56538` | Place card: pin, Shell Petrol Pump, 3.2 km away, *MAPS*, photo strip with +4 | picture | Card Isolated · Media bottom (Media item Carousel) + Button Square | A | | +4 overflow tile; Maps is a brand-fill square, Orbit Square is Secondary/Tertiary only |
| Seva `64:56538` | Place row: Washroom, 3.2 km away, *Free*, call, *MAPS* | word | List item: core Standard · Icon small · Two buttons | A | | outlined card |
| A Seva place `64:57169` | Map with the chosen pin labelled | shape | none | C | | *Map with pin* |
| A Seva place `64:57169` | Close disc | icon | Button Circle | A | | |
| A Seva place `64:57169` | Place name, 3.2 km away, *MAPS* | word | List item: core Standard · Icon small · Button | A | | |
| A Seva place `64:57169` | Full-width photo carousel | picture | Card Media item Carousel (Bleed) | A | | |
| Snabbit Store `64:57431` | Header *Snabbit Store* + Gold tag with 3D coin | word | Navigation header + Tag icon leading | A | | |
| Snabbit Store `64:57431` | *As a Gold Expert, you get 10% discount*, bag icon disc | number | Card Isolated · Artwork trailing (Line item Eyebrow + Currency) | B | | number at hero size; tier-tinted fill |
| Snabbit Store `64:57431` | Merch photo (umbrella, uniform, cap) + *Explore* | picture | Card Isolated · Media top + Button item Full width | A | | dark button |
| Snabbit Store `59:256701` (picture) | Header *Snabbit Shop* | word | Navigation header Fixed | A | | |
| Snabbit Store `59:256701` (picture) | *ACCESSORIES* section label | word | List heading | A | | pink bar before it |
| Snabbit Store `59:256701` (picture) | Product grid: photo, name, description, ₹4800, *+ Add* | picture | Card Isolated · Media top (Line items Heading, Paragraph, Currency) + Button item | A | | two across; one card has text *Cycle Down Payment* in place of a photo; gradient buttons |
| Snabbit Store `59:256685` (picture) | Header *Your Cart* | word | Navigation header Fixed | A | | |
| Snabbit Store `59:256685` (picture) | Cart row: gift icon, Cycle - Ladies, ₹4800, remove | number | List item: core Standard · Custom · Label trailing + Button Circle | A | | |
| Snabbit Store `59:256685` (picture) | *Total Deduction ₹4800 From your next payout* | number | Card Isolated · Artwork background (Line item Currency) | B | | amount at hero size on magenta gradient |
| Snabbit Store `59:256685` (picture) | *Payment Option*: Pay in Full / EMI tiles, selected check | icon | List heading + Tile Selection · Artwork large · Check | A | | artwork is emoji (card, calendar) |
| Snabbit Store `59:256685` (picture) | *⚡ Auto-Deduction Notice* | word | Banner Warning Low | A | | |
| Snabbit Store `59:256685` (picture) | *Confirm Order →* | word | Button dock, Primary | A | | gradient fill |
| Snabbit Store `59:256693` (picture) | Header *Cycle - Ladies (Hero Jhanvi)* | word | Navigation header Fixed | A | | |
| Snabbit Store `59:256693` (picture) | Product photo | picture | Card Media item Photo | A | | |
| Snabbit Store `59:256693` (picture) | ₹4800 | number | Card Line item Currency | A | | |
| Snabbit Store `59:256693` (picture) | Description paragraph with legal note | word | text style Body (no component) | A | | eight lines |
| Snabbit Store `59:256693` (picture) | *One Size Fits All* chip | word | Tag Display, icon leading | A | | |
| Snabbit Store `59:256693` (picture) | *Add to Cart* | word | Button dock, Primary | A | | gradient fill |

## Totals for group 4

60 screens, 310 regions (status bar, navigation bar and home indicator skipped; Home behind a scrim not re-counted).

| Bucket | Regions | Share |
| --- | --- | --- |
| A, Orbit as is | 187 | 60% |
| B, Orbit with a visual fill | 58 | 19% |
| C, no Orbit component | 65 | 21% |

| Medium | Regions |
| --- | --- |
| picture | 54 |
| shape | 22 |
| icon | 49 |
| number | 51 |
| word | 132 |
| none (a scrim, a divider) | 2 |

Text risk `yes`: **9** regions — *Emergency logout will lead to* sheet `68:181155`, Gold tier `43:44942`, Moving down `45:47708`, Moving up `45:47685`, No tier yet `43:43698`, Pink Diamond tier `43:45648`, Saheli referral page `47:49433`, Snabbit Coins `45:46389`, Streak earned `45:46571`.

Visual regions (picture + shape) by bucket:
A 8 · B 25 · C 43 of 76. Word regions are A in 119 of 132 cases.

## C candidates

| Candidate | Regions | Screens |
| --- | --- | --- |
| *Reward 3D* | 11 | No tier yet; Gold tier; Pink Diamond tier; Moving up; Moving down; Snabbit Coins; Streak earned; Shakti Bonus; To Absent, 3 red cards; *Emergency logout will lead to* sheet; Red card moment, *EMERGENCY LOGOUT* |
| *Story rings* | 10 | No tier yet; Gold tier; Pink Diamond tier; A benefit: health insurance; A benefit: accident insurance; Snabbit Coins; Early logins; Perfect jobs; Daily streak; Notification Centre |
| *Labelled icon button* | 8 | Her tier on Home; Invite on Home; Notifications tab on Home; Home, tomorrow not marked; Home after marking; Home, tomorrow Present; Home, tomorrow Absent; Home, tomorrow Weekly Off |
| *Voice avatar* | 7 | Sheet 2: mark Thursday; To Absent, 3 red cards; Choose what to change; Confirm what you said; Open slots; Confirm your move; Starts in 3 days |
| *Tier ladder* | 4 | No tier yet; Gold tier; Pink Diamond tier; Moving down |
| *Map with pin* | 3 | Her tier on Home; Seva; A Seva place |
| *Calendar strip* | 3 | Early logins; Daily streak; Streak earned |
| *Voice player* | 3 | Her referrals; One saheli's progress; Bonus sent to her bank |
| *Reaction bar* | 3 | Notification Centre; A post opened; Saved posts |
| *Rate table* | 3 | My Rate Card ×3 |
| *Voice input* | 3 | She says the place ×2; Confirm what you said |
| *Prize podium* | 2 | Saheli referral page; Bumper contest leaderboard |
| *Floating sheet* | 1 | Coins for one day |
| *Timer ring* | 1 | Invite on Home |
| *Hero illustration* | 1 | Saheli referral page |
| *Milestone bar* | 1 | Shakti Bonus |
| *Compare columns* | 1 | Confirm your move |

*Rate table* counts the five Job Earnings tier tables on My Rate Card as one region; counted one per table it is 7.

## Not read, or read only as a picture

- **Four slots are pictures, not frames**: 09 *A benefit: accident insurance* `34:234623` and the three store slots `59:256701` (*Snabbit Shop* grid), `59:256685` (*Your Cart*), `59:256693` (product page). All four are phone screenshots (real status bar, 393 × 879). They were read from the picture; no layers, so the Orbit mapping for them is by eye only.
- **`get_metadata` was not used**: every mapping is from the screenshot, not from layer names. Which regions are already built from library components was not checked.
- **Notification Centre, A post opened, Saved posts** carry placeholder text (lorem ipsum, *Placeholder*); regions were classified by layout, not by copy.
- **Home after marking `71:19700` and Home, tomorrow Present `71:19908`** render identically; both were audited as drawn.
- **Coins for one day `45:48909`**: the day list behind the scrim was audited (it is only on this screen); the Home behind the scrims in rows 12, 13 and 14 was not re-counted.
- Every node id in these ten rows resolved. Row 14 *Change shift or hood* frames are 360 × 800 (*Open slots* 360 × 858) as the index says; nothing was missing.
