# Group 3: Orbit audit of current Master screens

Rows: 06 Job, 06 Job: Snabbit Kavach, 07 Red cards, 08 Earnings and payouts, 08 Early payout. Figma *Expert App (Master)* `crIpLr3EAN0l6U9s7HerTj`, page *All flows*, read 2026-12-19 from full-frame screenshots. Status bar, home indicator and system keyboard skipped. Where a sheet sits over a dimmed screen, the dimmed backdrop is not counted (except the System banner on *Payout on hold*, which is part of the hold state).

## 06 Job

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| New job `33:34066` | Header: Help, SOS, title | icon | Navigation header (Fixed, iOS, Icon leading + actions) + Button Circle | B |  | actions slot filled with Help and SOS discs, each with a label tag under; title has a leading status icon |
| New job `33:34066` | Earning hero: You Will Earn ₹150 | number | Card (Isolated, Line item) (nearest) | C: *Amount hero* | yes | display-size amount over a breakdown; no Orbit style or slot for a hero figure |
| New job `33:34066` | Earnings breakdown rows | number | List item core (Compact, trailing label) | A |  | one row tinted with a stripe |
| New job `33:34066` | Dock: ACCEPT IN countdown + Accept Job | number | Button dock + Button (Timer) | B |  | time sits above the button as a large number; button shows a draining fill, Timer has none |
| Reach job location `33:34076` | Header: Help, SOS, title | icon | Navigation header (Fixed, iOS, Icon leading + actions) + Button Circle | B |  | actions slot filled with Help and SOS discs, each with a label tag under; title has a leading status icon |
| Reach job location `33:34076` | Earnings summary: ₹150, ₹145 + ₹5, Check In tag | number | List item core (trailing label) + Tag | A |  | expand chevron |
| Reach job location `33:34076` | Customer: name, Listen, address | word | List item core (leading icon, paragraph, trailing Button Pill Small) | A |  |  |
| Reach job location `33:34076` | Map, Call, Street view | icon | Button Square (Secondary) + Card element Media item (Photo) | B |  | icon squares carry a caption under; a street-view photo sits in the action row |
| Reach job location `33:34076` | Dock: CHECK IN BY countdown + Check In | number | Button dock + Button (Timer) | B |  | as New job |
| Check in `33:34086` | Sheet header: Enter OTP to start job | word | Modal sheet + Sheet header | A |  | close X floats above the sheet |
| Check in `33:34086` | OTP slots + hint line | number | PIN code (Large) + Input / Hint | A |  | 3 slots; PIN code draws 4 at least |
| Check in `33:34086` | Dock: Start Job + No OTP | word | Button dock (Primary + Secondary) | A |  | Modal sheet dock holds one button |
| Job Started `79:20098` | Success mark + Job Started | icon | Empty state (Success) in Sheet header | A |  |  |
| Job Started `79:20098` | Scene: Say Namaste illustration + caption chip | picture | Modal sheet (Artwork top) | B | yes | band filled with a scene about 220 high (band is 200) and a caption chip |
| Job Started `79:20098` | Dock: OK | word | Button dock (Narrow) + Button (Rect, Primary) | A |  | draining fill; label OK is on the banned list |
| Customer preferences (1268 tall) `33:34098` | Header: Help, SOS, title | icon | Navigation header (Fixed, iOS, Icon leading + actions) + Button Circle | B |  | actions slot filled with Help and SOS discs, each with a label tag under; title has a leading status icon |
| Customer preferences (1268 tall) `33:34098` | Timer: TIME LEFT pill ring | shape | Progress circle (nearest) | C: *Timer ring* |  | pill-shaped ring about 190 wide with the time inside; Progress circle is 64 at most and draws nothing inside |
| Customer preferences (1268 tall) `33:34098` | Customer card: name, chat, call, Job Timing, Duration | number | List item core (leading icon, trailing label / Button Square) in Card | A |  |  |
| Customer preferences (1268 tall) `33:34098` | Kavach strip: shield, name, Activate | icon | List item core (Artwork, trailing Button) | A |  | Activate is blue, not an Orbit appearance |
| Customer preferences (1268 tall) `33:34098` | Customer preferences: heading + rows | word | List heading + List item core (leading icon, trailing label) | A |  |  |
| Customer preferences (1268 tall) `33:34098` | House rules: heading + Yes / No rows | word | List heading + List item core (trailing label) | A |  | Yes / No in success and critical text |
| Customer preferences (1268 tall) `33:34098` | Dock: Complete Job (disabled) | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Job in progress `33:34144` | Header: Help, SOS, title | icon | Navigation header (Fixed, iOS, Icon leading + actions) + Button Circle | B |  | actions slot filled with Help and SOS discs, each with a label tag under; title has a leading status icon |
| Job in progress `33:34144` | Timer: TIME LEFT pill ring | shape | Progress circle (nearest) | C: *Timer ring* |  | pill-shaped ring about 190 wide with the time inside; Progress circle is 64 at most and draws nothing inside |
| Job in progress `33:34144` | Customer card | number | List item core in Card | A |  |  |
| Job in progress `33:34144` | Kavach live strip: shield, dot, audio waveform | shape | none | C: *Kavach live strip* |  | waveform shows recording is on |
| Job in progress `33:34144` | Customer preferences (under the fold) | word | List heading + List item core | A |  |  |
| Job in progress `33:34144` | Dock: Complete Job (disabled) | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Ask if you can help `79:20211` | Sheet header: two-line instruction | word | Modal sheet + Sheet header | A |  | close X floats above the sheet |
| Ask if you can help `79:20211` | Scene: offering help illustration | picture | Modal sheet (Artwork top) | B | yes | scene about 260 high; band is 200 |
| Ask if you can help `79:20211` | Dock: Okay | word | Button dock (Narrow) + Button (Rect, Primary) | A |  | draining fill |
| Enter OTP to end job `79:20186` | Sheet header: Enter OTP to end job | word | Modal sheet + Sheet header | A |  | close X floats above the sheet |
| Enter OTP to end job `79:20186` | OTP slots + hint line | number | PIN code (Large) + Input / Hint | A |  | 3 slots; PIN code draws 4 at least |
| Enter OTP to end job `79:20186` | Dock: End Job | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| What tasks did you do? `79:20236` | Sheet header: What tasks did you do? | word | Modal sheet + Sheet header | A |  | close X floats above the sheet |
| What tasks did you do? `79:20236` | Task picture grid, 3 × 3 | picture | Tile (nearest) | C: *Picture choice grid* | yes | nine illustrated choices with no labels; Tile is a label row |
| What tasks did you do? `79:20236` | Dock: Okay | word | Button dock (Narrow) + Button (Rect, Primary) | A |  | draining fill |
| Rate the customer `79:20373` | Header: Help, SOS, title | icon | Navigation header (Fixed, iOS, Icon leading + actions) + Button Circle | B |  | actions slot filled with Help and SOS discs, each with a label tag under; title has a leading status icon |
| Rate the customer `79:20373` | Earned hero: You Earned ₹150 | number | Card (Isolated, Line item) (nearest) | C: *Amount hero* | yes | display-size amount over a breakdown; no Orbit style or slot for a hero figure |
| Rate the customer `79:20373` | Earnings breakdown rows | number | List item core (Compact, trailing label) | A |  | one row tinted with a stripe |
| Rate the customer `79:20373` | Rate the customer: heading + five faces | picture | Star rating (nearest) | C: *Face rating* |  | five illustrated faces; Star rating draws stars |
| Rate the customer `79:20373` | Dock: Ready for next job (disabled) | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Rating given `79:20386` | Header: Help, SOS, title | icon | Navigation header (Fixed, iOS, Icon leading + actions) + Button Circle | B |  | actions slot filled with Help and SOS discs, each with a label tag under; title has a leading status icon |
| Rating given `79:20386` | Earned hero (scrolled) | number | Card (Isolated, Line item) (nearest) | C: *Amount hero* | yes | display-size amount over a breakdown; no Orbit style or slot for a hero figure |
| Rating given `79:20386` | Earnings breakdown rows | number | List item core (Compact, trailing label) | A |  | one row tinted with a stripe |
| Rating given `79:20386` | Rate the customer: heading + five faces | picture | Star rating (nearest) | C: *Face rating* |  | five illustrated faces; Star rating draws stars |
| Rating given `79:20386` | Block Customer? heading + line | word | List heading (two lines) | A |  |  |
| Rating given `79:20386` | Customer row + Block | word | List item core (leading icon, trailing Button) | A |  | Block is a critical fill, not an Orbit appearance |
| Rating given `79:20386` | Dock: Ready for next job | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Block the customer? `79:20427` | Sheet: title + paragraph | word | Modal sheet + Sheet content - Text | A |  | close X floats above the sheet |
| Block the customer? `79:20427` | Dock: No + Yes side by side | word | Button dock (Secondary + Primary) | A |  | side by side; Narrow dock stacks |
| Unblock someone first `79:20449` | Warning mark + title + customer name | icon | Empty state (Warning) | A |  | name on a second line in brand colour |
| Unblock someone first `79:20449` | Customer card: name + address | word | List item core (leading icon, paragraph) in Card | A |  |  |
| Unblock someone first `79:20449` | Block list heading + 5/5 People blocked | number | List heading (trailing label) | A |  |  |
| Unblock someone first `79:20449` | Blocked rows + Unblock | word | List item core (paragraph, trailing Button Small Secondary) | A |  |  |
| Unblock one `79:20548` | Warning mark + title + customer name | icon | Empty state (Warning) | A |  |  |
| Unblock one `79:20548` | Customer card: name + address | word | List item core (leading icon, paragraph) in Card | A |  |  |
| Unblock one `79:20548` | Block list heading + 4/5 People blocked | number | List heading (trailing label) | A |  |  |
| Unblock one `79:20548` | Blocked rows + Unblock | word | List item core (paragraph, trailing Button Small Secondary) | A |  |  |
| Customer is blocked `79:20406` | Toast: The customer is blocked | icon | Snackbar / System banner (Critical) | A |  | shown at the top in critical red; Snackbar sits at the bottom. Covers the header |
| Customer is blocked `79:20406` | Earned hero (scrolled) | number | Card (Isolated, Line item) (nearest) | C: *Amount hero* | yes | display-size amount over a breakdown; no Orbit style or slot for a hero figure |
| Customer is blocked `79:20406` | Earnings breakdown rows | number | List item core (Compact, trailing label) | A |  | one row tinted with a stripe |
| Customer is blocked `79:20406` | Rate the customer: heading + five faces | picture | Star rating (nearest) | C: *Face rating* |  | five illustrated faces; Star rating draws stars |
| Customer is blocked `79:20406` | Block Customer? heading + line | word | List heading (two lines) | A |  |  |
| Customer is blocked `79:20406` | Customer row, blocked, + Unblock | word | List item core (trailing Button) | A |  | critical gradient tint on the row |
| Customer is blocked `79:20406` | Dock: Ready for next job | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |

## 06 Job: Snabbit Kavach

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Introducing Snabbit Kavach `79:26921` | Hero: 3D shield, signal lines, INTRODUCING Snabbit Kavach | picture | Modal sheet (Artwork top) | B | yes | band filled with a 3D shield and signal lines; wordmark title |
| Introducing Snabbit Kavach `79:26921` | Three feature rows: 3D icon, title, line | picture | List item core (Artwork Custom, paragraph) | A |  | 3D icons fit the 48 artwork container |
| Introducing Snabbit Kavach `79:26921` | Dock: consent line + Yes, I agree | word | Button dock | A |  | consent line above; button is blue, not an Orbit appearance |
| Battery is running low `79:27662` | Screen-edge glow (Kavach on) | shape | none | C: *Kavach live indicator* |  | blue glow around the whole screen |
| Battery is running low `79:27662` | 3D low battery on pink gradient | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Battery is running low `79:27662` | Title + paragraph | word | Modal sheet + Sheet content - Text | A |  |  |
| Battery is running low `79:27662` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Are you in danger? `33:34178` | Kavach tag on the sheet edge | icon | Tag | A |  |  |
| Are you in danger? `33:34178` | 3D siren with pulse rings | picture | Modal sheet (Artwork top) | B | yes | band filled with a 3D siren and pulse rings |
| Are you in danger? `33:34178` | Title: Are you in danger? | word | Sheet header | A |  |  |
| Are you in danger? `33:34178` | Dock: I am in danger + I am safe | word | Button dock (Primary + Secondary) | A |  | critical fill and emoji in labels; Orbit Primary is brand only |

## 07 Red cards

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Red cards breakup `36:29943` | Header: back, Expert ID, 3D red card −₹50 | picture | Navigation header (Fixed, Android) | B |  | trailing slot filled with a 3D red card |
| Red cards breakup `36:29943` | Month / week switcher | number | none (two Button Square around a label) | C: *Period switcher* |  | prev / next around March 2026, Week 1 |
| Red cards breakup `36:29943` | Week card header: icon, Week 1, date range | number | List item core (Artwork, trailing label) | A |  |  |
| Red cards breakup `36:29943` | 2 Jobs, Not accepted/rejected, See Why? | number | Card (Line item) | B | yes | heading slot holds the count in red; link under |
| Red cards breakup `36:29943` | Red cards tally: Received, Waived, Total | number | List item core (Compact, trailing label) | B |  | trailing label carries the number with a red-card glyph |
| Red cards breakup `36:29943` | Link: Red cards penalty Structure | word | Button (Tertiary) | A |  |  |
| Red cards breakup `36:29943` | This Week card (under the fold) | word | Card + List item core | A |  |  |
| Why she got it `39:30768` | 3D red-card phone in a disc, Listen, 3 Red Cards, reason | picture | Empty state (Custom) | B | yes | artwork slot (64) filled with a 3D asset in a disc; Listen button top right |
| Why she got it `39:30768` | Timeline: date tag + four steps with icons and times | icon | Progress steps (Vertical) | B |  | bullets replaced by icon tiles; times under labels |
| Why she got it `39:30768` | Tip banner with 3D bulb | picture | Banner (Low, Success) | B | yes | artwork slot filled with a 3D bulb |
| Why she got it `39:30768` | Dock: Challenge this red card? + Okay, Got it! | word | Button dock (Secondary + Primary) | A |  |  |
| Challenge by voice `39:31600` | 3D red-card phone, 3 Red Cards, reason | picture | Empty state (Custom) | B | yes | as Why she got it |
| Challenge by voice `39:31600` | Voice input: question, mic with gradient glow, Tap to speak | icon | none | C: *Voice input* |  |  |
| Checking the red card `39:32365` | Header: Listen + close | icon | Navigation header (Floating) | A |  |  |
| Checking the red card `39:32365` | Ring with magnifier + Checking your red card | shape | Empty state (Progress) (nearest) | C: *Hero ring* |  | ring about 170 with an icon inside; Progress circle is 64 at most and draws nothing inside |
| Checking the red card `39:32365` | Steps: icon, label, time or spinner | icon | List item core (Artwork, trailing label) + Progress circle (Small) | A |  |  |
| Checking the red card `39:32365` | Dock: Okay, Got it! (disabled) | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Red cards stay `39:32385` | Header: Listen + close | icon | Navigation header (Floating) | A |  |  |
| Red cards stay `39:32385` | 3D red cards −₹150 in a disc, 3 Red cards stay, time line | picture | Empty state (Custom) | B | yes | 3D reward about 150 high; artwork slot is 64 |
| Red cards stay `39:32385` | Steps: icon, label, time | icon | List item core (Artwork, trailing label) | A |  |  |
| Red cards stay `39:32385` | Tip banner with 3D bulb | picture | Banner (Low, Success) | B | yes | artwork slot filled with a 3D bulb |
| Red cards stay `39:32385` | Dock: Okay, Got it! | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Or, red card waived `39:32475` | Header: close | icon | Navigation header (Floating) | A |  |  |
| Or, red card waived `39:32475` | 3D torn red card −50 in a disc, 1 Red card waived | picture | Empty state (Custom) | B | yes | 3D reward about 150 high; artwork slot is 64 |
| Or, red card waived `39:32475` | ₹50 saved | number | Tag (Success) | A |  |  |
| Or, red card waived `39:32475` | Steps: icon, label, time | icon | List item core (Artwork, trailing label) | A |  | struck-through time |
| Or, red card waived `39:32475` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Or, red card waived `39:32475` | Dock: Okay, Got it! | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Penalty structure (1774 tall) `36:30650` | Header: back, Expert ID | word | Navigation header (Fixed, Android) | A |  |  |
| Penalty structure (1774 tall) `36:30650` | Title: Red Cards Penalty Structure | word | List heading | A |  |  |
| Penalty structure (1774 tall) `36:30650` | Single-penalty rows: 3D icon, name, red-card count chip | picture | List item core (Artwork Custom, trailing Tag) | A |  | count chip is a Tag with a red-card icon; rows have a critical tint |
| Penalty structure (1774 tall) `36:30650` | Expandable groups with tiered sub-rows (3) | number | none (List item core nested) | C: *Accordion* |  | Orbit has no expandable row |
| Penalty structure (1774 tall) `36:30650` | Dock: Okay! | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |

## 08 Earnings and payouts

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Monthly earnings (1933 tall) `41:30785` | Header: back, Expert ID, Payout Issue | word | Navigation header (Fixed, Icon leading + text button trailing) | A |  |  |
| Monthly earnings (1933 tall) `41:30785` | Month switcher | number | none (two Button Square around a label) | C: *Period switcher* |  | prev / next around the month |
| Monthly earnings (1933 tall) `41:30785` | Tabs: Earnings, Refer Saheli | icon | Tabs (with icons) | A |  |  |
| Monthly earnings (1933 tall) `41:30785` | Payout carousel: date tile, Monthly Payout, ₹19,555 + dots | number | Tile + Page controls | B |  | artwork slot filled with a calendar date tile (2 AUG) |
| Monthly earnings (1933 tall) `41:30785` | Earnings statement: Total band, tax, deductions, Monthly Payout band | number | Card + List item core (Compact) (nearest) | C: *Statement card* |  | wavy receipt edge and tinted total bands |
| Monthly earnings (1933 tall) `41:30785` | Monthly Earnings Breakup: heading + rows | number | List heading + List item core (trailing label, chevron) | A |  | each row its own bordered tile |
| Monthly earnings (1933 tall) `41:30785` | Total Earnings band (end of breakup) | number | none | C: *Statement card* |  | wavy band, as the statement |
| Monthly earnings (1933 tall) `41:30785` | Rewards & Penalties: Gold Coins 40, Red Cards 5 | number | Tile (nearest) | C: *Stat tile* | yes | count in a pill with a 3D coin or card, caption under |
| Monthly earnings (1933 tall) `41:30785` | Other Actions: illustrated rows | picture | List item core (Artwork Custom, paragraph, chevron, Tag) | A |  |  |
| Monthly earnings (1933 tall) `41:30785` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Payout scheduled `41:32511` | 3D calendar with ₹ | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Payout scheduled `41:32511` | Title: Scheduled for 2 Aug '26 + Monthly Payout ₹19,555 | number | Sheet header (title + description) | A |  |  |
| Payout scheduled `41:32511` | Sent to: bank row | word | List item core (Artwork Custom, paragraph) | A |  |  |
| Payout scheduled `41:32511` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Payout scheduled `41:32511` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Payout sent `41:32818` | 3D clock with ₹ | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Payout sent `41:32818` | Title: Payout sent + amount | number | Sheet header (title + description) | A |  |  |
| Payout sent `41:32818` | Status steps with dates | shape | Progress steps (Vertical, bulleted) | A |  | trailing dates are not in Progress steps |
| Payout sent `41:32818` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Payout sent `41:32818` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Credited to her bank `41:33145` | 3D ₹ coin with check | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Credited to her bank `41:33145` | Title: Credited to your bank + amount | number | Sheet header (title + description) | A |  |  |
| Credited to her bank `41:33145` | Status steps with dates | shape | Progress steps (Vertical, bulleted) | A |  | trailing dates are not in Progress steps |
| Credited to her bank `41:33145` | Sent to: bank row | word | List item core (Artwork Custom, paragraph) | A |  |  |
| Credited to her bank `41:33145` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Credited to her bank `41:33145` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Daily earnings (1174 tall) `41:35775` | Header: back, Expert ID, Payout Issue | word | Navigation header (Fixed, Icon leading + text button trailing) | A |  |  |
| Daily earnings (1174 tall) `41:35775` | Month switcher | number | none (two Button Square around a label) | C: *Period switcher* |  | prev / next around the month |
| Daily earnings (1174 tall) `41:35775` | Tabs: Earnings, Refer Saheli | icon | Tabs (with icons) | A |  |  |
| Daily earnings (1174 tall) `41:35775` | Attendance card: Present, Full Shift band + timing rows | icon | Banner (High, Success) + List item core (leading icon, trailing label) | A |  | band joined to the card top |
| Daily earnings (1174 tall) `41:35775` | Daily earnings statement: ₹530 band + rows with coin and red-card chips | number | Card + List item core (Compact) (nearest) | C: *Statement card* |  | wavy receipt edge |
| Daily earnings (1174 tall) `41:35775` | Earnings Breakdown: heading + job cards | number | List heading + Card (Line items) | A |  |  |
| Daily earnings (1174 tall) `41:35775` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Trust and Safety penalty `41:33627` | 3D shield with ! | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Trust and Safety penalty `41:33627` | Title + Deducted from July Payout −₹2,000 | number | Sheet header (title + description) | A |  |  |
| Trust and Safety penalty `41:33627` | Details: Job ID, Job date, Earnings | number | List item core (leading icon, trailing label) | A |  |  |
| Trust and Safety penalty `41:33627` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Trust and Safety penalty `41:33627` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Payout on hold `41:33941` | System banner: Your July payout is on hold (screen behind) | icon | System banner (Critical) | A |  |  |
| Payout on hold `41:33941` | 3D shield with pause | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Payout on hold `41:33941` | Title + paragraph | word | Sheet header (title + description) | A |  |  |
| Payout on hold `41:33941` | Status steps with dates | shape | Progress steps (Vertical, bulleted) | A |  | trailing dates are not in Progress steps |
| Payout on hold `41:33941` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Payout on hold `41:33941` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |

## 08 Early payout

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Early payout `42:36455` | Header: back, title, history, Gold tag | word | Navigation header (Fixed, Icon leading + actions) + Tag | A |  | Gold tag carries a 3D tier badge |
| Early payout `42:36455` | Ring: Available Payout ₹2,200 + Listen | shape | Progress circle (nearest) | C: *Hero ring* |  | ring about 180 across with the amount inside; Progress circle is 64 at most and draws nothing inside |
| Early payout `42:36455` | Stat tiles: Total earnings, On hold | number | Tile (nearest) | C: *Stat tile* | yes | amount with a 3D coin and calendar, a Listen button; Tile is a label row |
| Early payout `42:36455` | Withdrawal limit by tier: ladder | picture | Progress bar - Stepped (nearest) | C: *Tier ladder* |  | 3D tier badges on a track with amounts and a YOU marker |
| Early payout `42:36455` | Recent withdrawals heading | word | List heading | A |  |  |
| Early payout `42:36455` | Dock: Withdraw | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Enter amount `42:36635` | Header: back, title, history, Gold tag | word | Navigation header (Fixed, Icon leading + actions) + Tag | A |  | Gold tag carries a 3D tier badge |
| Enter amount `42:36635` | Ring: ₹1,200 left | shape | Progress circle (nearest) | C: *Hero ring* |  | ring about 180 across with the amount inside; Progress circle is 64 at most and draws nothing inside |
| Enter amount `42:36635` | Amount field ₹1,000 + Minimum hint | number | Text field (Large) + Input / Hint | B |  | value slot filled with a display-size amount |
| Enter amount `42:36635` | Button: Withdraw ₹1,000 (above keyboard) | word | Button (Rect, Primary) | A |  | system keyboard not counted |
| Confirm `42:36812` | Grabber + To your bank ₹1,000 | number | Sheet header (Draggable) (nearest) | C: *Amount hero* | yes | display-size amount is the content |
| Confirm `42:36812` | Remaining, Bank rows | number | List item core (Compact, trailing label) | A |  |  |
| Confirm `42:36812` | Dock: Confirm ₹1,000 | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Money sent (869 tall) `42:37207` | Success seal with rays + ₹1,000 reaches your bank within 12 hours + Sent to | picture | Empty state (Success) | B | yes | seal about 130 with rays; artwork slot is 64 |
| Money sent (869 tall) `42:37207` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Back on Early Payout `42:37296` | Header: back, title, history, Gold tag | word | Navigation header (Fixed, Icon leading + actions) + Tag | A |  | Gold tag carries a 3D tier badge |
| Back on Early Payout `42:37296` | Ring: Available Payout ₹1,200 | shape | Progress circle (nearest) | C: *Hero ring* |  | ring about 180 across with the amount inside; Progress circle is 64 at most and draws nothing inside |
| Back on Early Payout `42:37296` | Withdrawal row: ₹1,000, On its way | number | List item core (trailing Tag, chevron) | A |  |  |
| Back on Early Payout `42:37296` | Stat tiles: Total earnings, On hold | number | Tile (nearest) | C: *Stat tile* | yes | amount with a 3D coin and calendar, a Listen button; Tile is a label row |
| Back on Early Payout `42:37296` | Withdrawal limit by tier: ladder | picture | Progress bar - Stepped (nearest) | C: *Tier ladder* |  | 3D tier badges on a track with amounts and a YOU marker |
| Back on Early Payout `42:37296` | Dock: Withdraw | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Payout processing `45:50611` | 3D clock with ₹ | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Payout processing `45:50611` | Title: Payout processing + Early Payout ₹1,000 | number | Sheet header (title + description) | A |  |  |
| Payout processing `45:50611` | Status steps with dates | shape | Progress steps (Vertical, bulleted) | A |  | trailing dates are not in Progress steps |
| Payout processing `45:50611` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Payout processing `45:50611` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Credited to her bank `45:50746` | 3D ₹ coin with check | picture | Modal sheet (Artwork top) | B | yes | artwork band filled with a 3D asset on a tinted gradient |
| Credited to her bank `45:50746` | Title: Credited to your bank + amount | number | Sheet header (title + description) | A |  |  |
| Credited to her bank `45:50746` | Status steps with dates | shape | Progress steps (Vertical, bulleted) | A |  | trailing dates are not in Progress steps |
| Credited to her bank `45:50746` | Sent to: bank row | word | List item core (Artwork Custom, paragraph) | A |  |  |
| Credited to her bank `45:50746` | Dock: Understood | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| Credited to her bank `45:50746` | Voice guide avatar (floating) | picture | none | C: *Voice guide avatar* |  | character avatar with a play ring and pause button |
| Not available yet `45:50880` | Header: back, title, history, Gold tag | word | Navigation header (Fixed, Icon leading + actions) + Tag | A |  | Gold tag carries a 3D tier badge |
| Not available yet `45:50880` | Ring: Available Payout ₹0 + Earn ₹1,300 more to unlock | shape | Progress circle (nearest) | C: *Hero ring* |  | empty ring with the amount inside and a lock pill over its edge |
| Not available yet `45:50880` | Stat tiles: Total earnings, On hold | number | Tile (nearest) | C: *Stat tile* | yes | amount with a 3D coin and calendar, a Listen button; Tile is a label row |
| Not available yet `45:50880` | Withdrawal limit by tier: ladder | picture | Progress bar - Stepped (nearest) | C: *Tier ladder* |  | 3D tier badges on a track with amounts and a YOU marker |
| Not available yet `45:50880` | Recent withdrawals heading | word | List heading | A |  |  |
| Not available yet `45:50880` | Dock: Withdraw (disabled) | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |
| No bank account `45:51017` | Header: back, title, history, Gold tag | word | Navigation header (Fixed, Icon leading + actions) + Tag | A |  | Gold tag carries a 3D tier badge |
| No bank account `45:51017` | 3D bank card + No bank account + Add bank account to receive ₹2,200 | picture | Empty state (Failure) | B | yes | 3D asset about 130 wide; artwork slot is 64 |
| No bank account `45:51017` | Stat tiles: Total earnings, On hold | number | Tile (nearest) | C: *Stat tile* | yes | amount with a 3D coin and calendar, a Listen button; Tile is a label row |
| No bank account `45:51017` | Withdrawal limit by tier: ladder | picture | Progress bar - Stepped (nearest) | C: *Tier ladder* |  | 3D tier badges on a track with amounts and a YOU marker |
| No bank account `45:51017` | Dock: Add Bank Account | word | Button dock (Narrow) + Button (Rect, Primary) | A |  |  |

## Totals for group 3

41 screens, 197 regions.

| Bucket | Regions | Share |
| --- | --- | --- |
| A, Orbit as is | 116 | 59% |
| B, Orbit with a visual fill | 35 | 18% |
| C, no Orbit component | 46 | 23% |

| Medium | Regions |
| --- | --- |
| picture | 43 |
| shape | 14 |
| icon | 25 |
| number | 47 |
| word | 68 |

Text risk: **32** regions.

Per row:

| Row | Screens | Regions | A | B | C |
| --- | --- | --- | --- | --- | --- |
| 06 Job | 15 | 66 | 44 | 11 | 11 |
| 06 Job: Snabbit Kavach | 3 | 11 | 7 | 3 | 1 |
| 07 Red cards | 7 | 33 | 18 | 10 | 5 |
| 08 Earnings and payouts | 7 | 44 | 25 | 6 | 13 |
| 08 Early payout | 9 | 43 | 22 | 5 | 16 |

## C candidates

| Candidate | Regions | Screens |
| --- | --- | --- |
| Voice guide avatar | 11 | Or, red card waived, Monthly earnings (1933 tall), Payout scheduled, Payout sent, Credited to her bank, Daily earnings (1174 tall), Trust and Safety penalty, Payout on hold, Money sent (869 tall), Payout processing |
| Amount hero | 5 | New job, Rate the customer, Rating given, Customer is blocked, Confirm |
| Hero ring | 5 | Checking the red card, Early payout, Enter amount, Back on Early Payout, Not available yet |
| Stat tile | 5 | Monthly earnings (1933 tall), Early payout, Back on Early Payout, Not available yet, No bank account |
| Tier ladder | 4 | Early payout, Back on Early Payout, Not available yet, No bank account |
| Face rating | 3 | Rate the customer, Rating given, Customer is blocked |
| Period switcher | 3 | Red cards breakup, Monthly earnings (1933 tall), Daily earnings (1174 tall) |
| Statement card | 3 | Monthly earnings (1933 tall), Daily earnings (1174 tall) |
| Timer ring | 2 | Customer preferences (1268 tall), Job in progress |
| Kavach live strip | 1 | Job in progress |
| Picture choice grid | 1 | What tasks did you do? |
| Kavach live indicator | 1 | Battery is running low |
| Voice input | 1 | Challenge by voice |
| Accordion | 1 | Penalty structure (1774 tall) |

## Not read, or read with a caveat

- **Every one of the 41 node ids resolved** and was screenshotted whole (tall frames at full height: *Customer preferences* 1268, *Penalty structure* 1774, *Monthly earnings* 1933, *Daily earnings* 1174). No picture slots in these rows.
- *Money sent* `42:37207` renders 393 × 869, not the 852 the index implies.
- **Layer names were not read** (`get_metadata` not called): the Orbit column is the nearest component judged from the picture, not from which instances the frame is built with.
- **Backdrops not counted**: about twenty screens are sheets over a dimmed screen; the dimmed screen is the previous step and is counted there.
- **Six Help/SOS headers are counted as B**, not C: Navigation header's actions slot holds them if the labelled disc is accepted as an action. If the lead rules the labelled disc is its own thing, six regions move B → C (*Safety header*).
- **The Job row may be older** than the working files (README *Known gaps*: Check In, Job In Progress); not re-checked here.
- Copy seen on these frames that the lint would flag: *OK* (Job Started), *Okay* (Ask if you can help, What tasks), *Okay!* (Penalty structure). Recorded, not judged.
