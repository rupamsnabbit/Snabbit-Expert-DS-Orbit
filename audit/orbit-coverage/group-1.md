# Group 1 — Master screens against Orbit

Rows: 00 App tabs · 01 Signup · 01 Signup: House help · 01 Signup: Home cook · 01 Signup: Beauty · 01 Signup: bank, PAN and insurance. 47 screens, read from *Expert App (Master)* `crIpLr3EAN0l6U9s7HerTj`, page *All flows*, by `get_screenshot` (whole frame; tall frames at full height). Read-only; nothing written to Figma or the repository.

How the columns were applied, so the counts can be compared with other groups:

- **Region** is one table row. A list of identical items (5 date tiles, 4 menu groups, 4 feed posts) is one region. Status bar, home indicator, Android nav bar and the system keyboard are skipped.
- **Medium**: artwork of 48 px or less in a row or a header counts as `icon`; larger art, photos and scenes as `picture`. Timer buttons (the filling end) and stepped progress bars count as `shape`. Input fields count as `number` when the value is numeric (phone, OTP, account number), else `word`.
- **Text risk** is `yes` only when the region's medium is picture, shape or number **and** the nearest Orbit component's default anatomy is heading + paragraph (Empty state, Message card, Banner).
- Repeated regions on later screens (header, progress, dock) are counted again on each screen, because each screen has to be drawn.

## 00 App tabs — `51:49720`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Home `52:50289` | Header on pink gradient: bell with count, SOS, Saathi, coins 30 | icon | Navigation header (actions) · Notification badge · Tag | B | | Actions slot filled with labelled icon discs (disc + Tag under); gradient header surface not in Orbit |
| Home | Tomorrow attendance card: date, shift time, Absent / Present | number | Card (Isolated) · List item: core (leading artwork) · Button Rect ×2 | B | | Colour carries the answer: red / green button fills; Orbit Button has only Primary / Secondary / Tertiary |
| Home | "More From Snabbit" heading | word | List heading | A | | |
| Home | Refer promo: photo of expert, "Refer and earn upto ₹4000", Refer Now | picture | Card (Artwork background) · Message card | B | yes | Artwork background = full-bleed photo; ₹4000 set as a large number, not a heading |
| Home | Bottom navigation, 5 tabs, ₹4000 on Refer | icon | Bottom navigation · Notification badge | A | | ₹4000 is a text pill, Notification badge holds a count or icon |
| Earnings `51:50225` | Header: back, Expert ID, Payout Issue | word | Navigation header · Button (Secondary, Small) | A | | |
| Earnings | Month switcher: < July 2025 > | number | Button (Square, Secondary) ×2 + text | C | | Candidate: *Period switcher* |
| Earnings | Earnings / Refer Saheli tabs | icon | Tabs (with icons) | A | | |
| Earnings | Payout carousel: date tile 2 AUG, Monthly Payout, ₹19,555 > , page dots | number | Card (Isolated) · List item: core (trailing label, chevron) · Page controls | B | | Artwork slot filled with a date tile (day + month) |
| Earnings | Statement: Total Earnings ₹24,500 band with wavy edge, deductions, Monthly Payout ₹19,555 | number | List item: core (Compact, trailing label) in a Card | C | | Candidate: *Statement card* (green total bands, receipt edge) |
| Earnings | Monthly Earnings Breakup: heading + amount rows + total band | number | List heading · Tile (trailing label, chevron) | A | | Lock icon before amount; total band belongs to *Statement card* |
| Earnings | Rewards & Penalties: 40 Gold Coins · 5 Red Cards | number | Tile | C | | Candidate: *Stat tile* (3D coin / red card + count + label, stacked centre) |
| Earnings | Other Actions: rows with 3D artwork, label, sublabel, chevron / Update | icon | Tile (Artwork custom, chevron) · Tag | A | | |
| Earnings | Floating Saathi character | picture | none | C | | Candidate: *Saathi helper* |
| Refer `51:50511` | Header: back, info, language | icon | Navigation header (actions) · Select | A | | |
| Refer | Saheli hero: logo, character, reward path After 70 days ₹8,000 … | picture | none | C | | Candidate: *Hero scene* |
| Refer | Bumper Contest heading + subtitle | word | List heading (two lines) | A | | Emoji in subtitle |
| Refer | Prize podium: 3D cooler, gold coin, phone on 1-2-3 plinths | picture | none | C | | Candidate: *Reward 3D* |
| Refer | Button dock: Refer Saheli | word | Button (Pill, Primary) · Button dock | A | | |
| Notifications `51:50787` | Header: back, Notification Centre, bookmark | word | Navigation header | A | | |
| Notifications | Stories: heading + photo thumbnails | picture | List heading · none | C | | Candidate: *Stories row* |
| Notifications | Filter chips: All, Information, Alert, Training, Incentive | word | Tag (Selection) | A | | |
| Notifications | Feed posts ×4 (photo, video, photo, carousel): source row, media with views, text, reactions, bookmark | picture | Card (Feed, Media middle) · Tag · Page controls | B | | Media slot = photo / video with play / swipe carousel; body is Lorem ipsum on the board |
| Profile `51:50998` | Large title "Profile" | word | Navigation header (Expanded) | A | | |
| Profile | Tier card: photo avatar, name, ID, ★4.2, Gold Tier, View tier on gold gradient | picture | Card (Artwork background) · Avatar · Star rating · Tag | B | | Background = tier gradient; 3D tier coin in artwork |
| Profile | View Snabbit Tiering promo | picture | Message card (artwork) | B | yes | Artwork is a grey placeholder disc on the board |
| Profile | Menu groups ×4 (Earnings & Payments, Shift & Availability, Benefits & Perks, Account & Settings) | word | List heading · List item: core (leading icon, trailing label / Tag NEW / chevron) | A | | Emergency logout row in critical red |
| Profile | Bottom navigation | icon | Bottom navigation · Notification badge | A | | |

## 01 Signup — `67:66284`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| App opens `67:66656` | Splash: BECOME A Snabbit Expert over pink arcs, photo of expert (namaste) | picture | none | C | | Candidate: *Hero scene* |
| Select language `67:66820` | Hero: 3D आ / A speech bubbles on dark pink | picture | none | C | | Candidate: *Hero scene* |
| Select language | Panel title "Select language" | word | Sheet header (Fixed) | A | | |
| Select language | Language grid ×5: script name, English name, radio | word | Tile (Label, Line 2, radio) | A | | |
| Select language | Button dock: Continue (disabled) | word | Button (Pill, Primary, Disabled) · Button dock | A | | |
| Enter your mobile number `67:67022` | Hero photo carousel "Work in flexible shifts" + dots | picture | Page controls · none | C | | Candidate: *Hero scene* |
| Enter your mobile number | Panel title + listen button | word | Sheet header (trailing button) | A | | Listen = speaker icon button |
| Enter your mobile number | +91 number field with hint | number | Country field | A | | |
| Enter your mobile number | Button dock: Continue | word | Button · Button dock | A | | |
| Enter OTP `67:67178` | Hero photo "Join 30,000 happy experts" | picture | none | C | | Candidate: *Hero scene* |
| Enter OTP | Panel title + listen + auto-read spinner | word | Sheet header (Indefinite progress) | A | | |
| Enter OTP | 4 OTP slots, sent-to number with edit, Resend OTP (50s) | number | PIN code (4 slots, hint) | A | | Resend countdown sits in the hint line |
| Enter OTP | Button dock: Confirm (disabled) | word | Button · Button dock | A | | System keyboard skipped |
| Get ready to earn `67:67513` | Full-screen scene: heading, subline, expert climbing stairs to a tick | picture | Empty state (Custom) | B | yes | Artwork slot = full-bleed scene, far larger than the slot |
| Get ready to earn | Let's start button with filling end | shape | Button (Timer) | A | | |
| Name and gender `67:67662` | Header: Personal details, Call, language | word | Navigation header · Button (Secondary, Small) · Select | A | | |
| Name and gender | 5-step progress | shape | Progress bar - Stepped | A | | |
| Name and gender | Title "Name and gender" | word | List heading | A | | |
| Name and gender | Work location (read only) with Change | word | Text field (Read only, label) | A | | Change link sits in the label row |
| Name and gender | Full name with hint | word | Text field (label, hint) | A | | |
| Name and gender | Gender: two tiles, radio + illustrated face | picture | Tile (radio, artwork) | B | | Face illustration ~70 px, larger than Artwork custom 48 |
| Name and gender | Have a referral code? (collapsed) | word | none | C | | Candidate: *Accordion* |
| Name and gender | Floating Saathi with voice-wave bubble | picture | none | C | | Candidate: *Saathi helper* |
| Name and gender | Button dock: Continue (1/5) | word | Button · Button dock | A | | |
| Name and gender, filled `67:67892` | Header, progress, title, fields | word | as previous screen | A | | Progress shows 4 segments here, 5 on the previous screen; counted once as one region |
| Name and gender, filled | Gender tile selected | picture | Tile (radio, artwork) | B | | Selected ring + tint |
| Name and gender, filled | Referral expanded with error field | word | none · Text field (Error) | C | | Candidate: *Accordion* |
| Name and gender, filled | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Name and gender, filled | Button dock: Continue (1/5) | word | Button · Button dock | A | | |
| Select your type of work `67:68115` | Header: back, Work details, language | word | Navigation header · Select | A | | |
| Select your type of work | Stepped progress | shape | Progress bar - Stepped | A | | |
| Select your type of work | Title | word | List heading | A | | |
| Select your type of work | Work type tiles ×3: radio, label, NEW, large illustration | picture | Tile (radio, Tag) or Card (Media bottom) | B | | Illustration ~170 × 150 fills the tile below the label |
| Select your type of work | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Select your type of work | Button dock: Continue (2/5) | word | Button · Button dock | A | | |

## 01 Signup: House help — `67:68227`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Confirm these requirements `67:68599` | Header: back, Work details, language | word | Navigation header · Select | A | | |
| Confirm these requirements | Stepped progress | shape | Progress bar - Stepped | A | | |
| Confirm these requirements | Tag House help + title | word | Tag · List heading | A | | |
| Confirm these requirements | Requirement pictures ×2: illustrated disc with green tick, caption | picture | none | C | | Candidate: *Picture checklist* |
| Confirm these requirements | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Confirm these requirements | Button dock: I accept | word | Button · Button dock | A | | |
| Get trained to join us `67:68792` | Full-bleed scene (trainer and expert at counter), eyebrow TRAINING, headline | picture | Empty state (Custom) | B | yes | Artwork slot = full-bleed scene |
| Get trained to join us | Finding slots button with filling end (dark) | shape | Button (Timer) | A | | Dark fill, not Primary pink |
| Pick a training centre `67:68947` | Header: back, Training centre, language | word | Navigation header · Select | A | | |
| Pick a training centre | Stepped progress | shape | Progress bar - Stepped | A | | |
| Pick a training centre | Nearest centre: Koramangala + edit, 2.5 km away | word | List heading (two lines) · Tag (leading icon) | A | | Centre name set large in brand colour |
| Pick a training centre | Start dates ×5: radio, big date 7 Feb, day name | number | Tile (Label, radio) | B | | Leading Label slot filled with a date stack (day number over month); radio leads here, Orbit puts it trailing |
| Pick a training centre | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Pick a training centre | Button dock: Continue(3/5) | word | Button · Button dock | A | | |
| Training Confirmed `67:69142` | Header: back, language | icon | Navigation header | A | | |
| Training Confirmed | Strip: Verify Aadhaar before reaching the centre | word | System banner | A | | Blue tint; System banner fills are Brand / Success / Warning / Critical |
| Training Confirmed | Success hero: tick, Training Confirmed, Starts Friday 10:00 AM pill | number | Empty state (Success) | B | yes | Paragraph slot filled with an outlined time pill |
| Training Confirmed | Your Timings + Change: Day 1 / Day 2 with times on a vertical line | number | List heading (button) · Progress steps (vertical, bulleted) in Card | A | | Steps used as a schedule |
| Training Confirmed | Important: Aadhaar thumbnail + Please carry your original Aadhar | icon | Banner (Brand, Low, artwork) · Tag | A | | Tag sits on the top edge |
| Training Confirmed | Training Centre Details + Change: photo strip, name, address, metro / bus, listen, Map / Call / Share | picture | Card (Isolated, Media top) · List item: core · Button (Square) ×3 | B | | Media slot = horizontal photo strip; labelled square buttons |
| Training Confirmed | Training Videos: video cards with title on still and play, dots | picture | Card (Artwork background) · Page controls | B | | Artwork = video still with play |
| Training Confirmed | Card cut off under the dock | — | — | — | | Not readable on the board |
| Training Confirmed | Button dock: Verify Aadhar + Go to training centre | word | Button dock (Primary + Secondary with icon) | A | | |
| Keep Aadhaar number ready `67:69803` | Header: back, Aadhar, language | word | Navigation header · Select | A | | |
| Keep Aadhaar number ready | Stepped progress | shape | Progress bar - Stepped | A | | |
| Keep Aadhaar number ready | Title + one paragraph | word | List heading (two lines) | A | | |
| Keep Aadhaar number ready | Aadhaar card picture with the number circled | picture | none | C | | Candidate: *Document guide* |
| Keep Aadhaar number ready | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Keep Aadhaar number ready | Do not exit app now strip on the dock | icon | Banner (Warning, Low) | A | | Joined to the top of the dock |
| Keep Aadhaar number ready | Continue to verify with filling end | shape | Button (Timer) · Button dock | A | | |
| Upload Aadhaar images `67:70135` | Header, stepped progress, title | word | Navigation header · Progress bar - Stepped · List heading | A | | |
| Upload Aadhaar images | Upload Front Side / Back Side zones | icon | File drop (Enabled) ×2 | A | | No picture of which side |
| Upload Aadhaar images | How to take aadhar photos (collapsed) | word | none | C | | Candidate: *Accordion* |
| Upload Aadhaar images | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Upload Aadhaar images | Button dock: Verify Aadhar (disabled) | word | Button · Button dock | A | | |
| Aadhaar verified `67:70345` | Header, stepped progress | word | Navigation header · Progress bar - Stepped | A | | |
| Aadhaar verified | Tick + Your Aadhar is verified! | icon | Empty state (Success) | A | | |
| Aadhaar verified | Detail cards ×2: Name, Gender, DOB, Father's name · Aadhar, Address | word | List item: core (Compact, trailing label) in Card | A | | |
| Aadhaar verified | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Aadhaar verified | Continue with filling end | shape | Button (Timer) · Button dock | A | | |
| Signup done `67:70596` | Full-bleed celebration scene: confetti, clipboard, training centre, play; CONGRATULATIONS!, headline | picture | Empty state (Success) | B | yes | Artwork slot = full-bleed scene |
| Signup done | Let's train now with filling end (dark) | shape | Button (Timer) | A | | |
| Reach the training centre `67:70749` | Header: back, language | icon | Navigation header | A | | |
| Reach the training centre | Countdown hero: tick, Reach the training centre, Starts in 53:43 | number | Empty state (Success) | B | yes | Paragraph slot filled with a live countdown pill (orange outline) |
| Reach the training centre | Your Timings: Day 1 highlighted with Reach by 9:45 AM, Day 2 | number | Progress steps (vertical, bulleted) in Card | A | | |
| Reach the training centre | Important: documents to carry + Aadhaar picture trailing | picture | Card (Isolated, Artwork trailing) · Tag | B | | Artwork = document picture ~80 px |
| Reach the training centre | Training Centre Details card | picture | Card (Media top) · List item: core · Button (Square) ×3 | B | | As on Training Confirmed |
| Reach the training centre | Training Videos carousel | picture | Card (Artwork background) · Page controls | B | | As on Training Confirmed |
| Reach the training centre | Button dock: Start training + Go to training centre | word | Button dock | A | | |

## 01 Signup: Home cook — `67:71283`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Confirm these requirements `67:71655` | Header: back, Work details, Call, language | word | Navigation header · Button (Secondary, Small) · Select | A | | |
| Confirm these requirements | Stepped progress | shape | Progress bar - Stepped | A | | |
| Confirm these requirements | Tag + title | word | Tag · List heading | A | | Tag reads Beauty on the Home cook row |
| Confirm these requirements | Requirement pictures ×3 with ticks | picture | none | C | | Candidate: *Picture checklist* |
| Confirm these requirements | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Confirm these requirements | Button dock: I accept | word | Button · Button dock | A | | |
| Get trained to join us `67:72061` | Full-bleed cooking scene, TRAINING, headline | picture | Empty state (Custom) | B | yes | Artwork slot = full-bleed scene |
| Get trained to join us | Finding slots with filling end (dark) | shape | Button (Timer) | A | | |

## 01 Signup: Beauty — `67:73040`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Work experience `67:73412` | Header: back, Work details, Call, language | word | Navigation header · Button (Secondary, Small) · Select | A | | |
| Work experience | Stepped progress | shape | Progress bar - Stepped | A | | |
| Work experience | Question title | word | List heading | A | | |
| Work experience | Options ×3: radio + I am just starting / 1-3 years / More than 3 years | word | Tile (radio) | A | | Radio leads; Orbit puts it trailing |
| Work experience | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Work experience | Button dock: Continue (3/5) (disabled) | word | Button · Button dock | A | | |
| Confirm these requirements `67:73637` | Header with Call, stepped progress | word | Navigation header · Progress bar - Stepped | A | | |
| Confirm these requirements | Tag Beauty + title | word | Tag · List heading | A | | |
| Confirm these requirements | Requirement pictures ×3 with ticks | picture | none | C | | Candidate: *Picture checklist* |
| Confirm these requirements | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Confirm these requirements | Button dock: I accept | word | Button · Button dock | A | | |
| Take our skill test `67:73838` | Full-bleed scene (expert doing make-up), SKILL TEST, headline | picture | Empty state (Custom) | B | yes | Artwork slot = full-bleed scene |
| Take our skill test | Finding slots with filling end (dark) | shape | Button (Timer) | A | | |
| Pick a centre `67:73993` | Header with Call, stepped progress | word | Navigation header · Progress bar - Stepped | A | | |
| Pick a centre | Nearest skill test centre: Koramangala + edit, 2.5 km away | word | List heading (two lines) · Tag (leading icon) | A | | Name in brand colour at display size |
| Pick a centre | Dates ×5: radio, 7 Feb, day | number | Tile (Label, radio) | B | | Leading Label slot = date stack |
| Pick a centre | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Pick a centre | Button dock: Continue | word | Button · Button dock | A | | |
| Select start time `67:74188` | Header with Call, stepped progress, title | word | Navigation header · Progress bar - Stepped · List heading | A | | |
| Select start time | Times ×6: radio + 10 AM … 3 PM | number | Tile (radio) | A | | Radio leads |
| Select start time | Button dock: Continue | word | Button · Button dock | A | | |
| Skill Test Confirmed `67:74366` | Header: name + ID, Call, language | word | Navigation header · Button (Secondary, Small) · Select | A | | Two-line title |
| Skill Test Confirmed | Strip: Verify Aadhaar before reaching the centre | word | System banner | A | | Blue tint |
| Skill Test Confirmed | Success hero: tick, Skill Test Confirmed, Starts Friday 10:00 AM | number | Empty state (Success) | B | yes | Paragraph slot = time pill |
| Skill Test Confirmed | Your Timings + Change: one day | number | List heading (button) · Progress steps (vertical) in Card | A | | |
| Skill Test Confirmed | Important: Aadhar card, Driving license + document picture | picture | Card (Artwork trailing) · Tag | B | | Artwork = document picture |
| Skill Test Confirmed | Skill test centre details card | picture | Card (Media top) · List item: core · Button (Square) ×3 | B | | Media = photo strip |
| Skill Test Confirmed | Training Videos carousel | picture | Card (Artwork background) · Page controls | B | | Artwork = video still with play |
| Skill Test Confirmed | Refer your friend, earn ₹5,000 + two experts illustration (partly under dock) | picture | Message card (Artwork trailing) | B | yes | Amount inside the heading |
| Skill Test Confirmed | Button dock: Verify Aadhar + View directions | word | Button dock | A | | |
| Keep Aadhaar number ready `67:75021` | Header (Complete KYC, Call), stepped progress, title + paragraph | word | Navigation header · Progress bar - Stepped · List heading | A | | |
| Keep Aadhaar number ready | Aadhaar card picture, number circled | picture | none | C | | Candidate: *Document guide* |
| Keep Aadhaar number ready | Do not exit app now strip | icon | Banner (Warning, Low) | A | | |
| Keep Aadhaar number ready | Continue to verify with filling end | shape | Button (Timer) · Button dock | A | | |
| Aadhaar verified `67:75352` | Header, stepped progress | word | Navigation header · Progress bar - Stepped | A | | |
| Aadhaar verified | Tick + Your Aadhar is verified! | icon | Empty state (Success) | A | | |
| Aadhaar verified | Detail cards ×2 | word | List item: core (Compact, trailing label) in Card | A | | |
| Aadhaar verified | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Aadhaar verified | Completing onboarding with filling end | shape | Button (Timer) · Button dock | A | | |
| Add your driving license `67:75795` | Header, stepped progress, title + paragraph | word | Navigation header · Progress bar - Stepped · List heading | A | | |
| Add your driving license | Driving licence picture | picture | none | C | | Candidate: *Document guide* |
| Add your driving license | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Add your driving license | Dock: Take photo, Upload from gallery, I don't have DL | word | Button dock (Primary, Secondary, Tertiary) | A | | |
| Get ready for the skill test `67:75969` | Full-bleed celebration scene, VERIFICATION COMPLETED!, headline | picture | Empty state (Success) | B | yes | Same scene as House help Signup done |
| Get ready for the skill test | Getting ready with filling end (dark) | shape | Button (Timer) | A | | |
| Share Expert ID and OTP `67:76122` | Header: back, Call, language | icon | Navigation header | A | | |
| Share Expert ID and OTP | Title, two lines | word | List heading | A | | |
| Share Expert ID and OTP | Your Expert ID #AB12456 in a pink outline | number | Text field (Read only, label) | A | | Label sits inside the outline in brand pink |
| Share Expert ID and OTP | Trainer OTP 5 4 2, very large, Valid for today's training session | number | PIN code (nearest) | C | | Candidate: *Code display* (show-to-someone digits, no slots) |
| Skill test in progress `67:76295` | Header: language only | icon | Navigation header | A | | |
| Skill test in progress | Calendar icon disc + Skill test in progress | icon | Empty state (Progress) | A | | |
| Skill test in progress | Status rows ×3: small 3D icon, Beauty skills / Personal details / Driving questions, Going on / Pending | word | List item: core (Artwork, trailing Tag) in Card | A | | |
| Skill test in progress | Refer your friend, earn ₹5,000, Refer now + illustration | picture | Message card (Artwork trailing) | B | yes | Dark button |
| Skill test in progress | Button dock: Logout (disabled) | word | Button · Button dock | A | | |
| Skill test passed `67:76540` | Green-tinted top, illustration disc with progress arc, Skill test passed! | picture | Empty state (Success) | B | yes | Artwork ~200 px disc with a ring arc, larger than the slot |
| Skill test passed | Select shift area with filling end | shape | Button (Timer) · Button dock | A | | |
| Select shift and location `67:76795` | Header: name + ID, Call, language; stepped progress; title | word | Navigation header · Progress bar - Stepped · List heading | A | | |
| Select shift and location | Filters card: Work area, Shift time, Shift type | word | Select · Field group in Card | A | | |
| Select shift and location | Shift options ×n: radio, area name, Earn upto ₹22,000, location, 8 AM to 2 PM \| 6 hrs | number | Tile (radio, trailing label, Line 2) | B | | Line 2 filled with icon-led facts (place, time, hours); radio leads |
| Select shift and location | Button dock: Proceed (disabled) | word | Button · Button dock | A | | |

## 01 Signup: bank, PAN and insurance — `67:76941`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Bank details missing on Home `67:77313` | Header on pink gradient: bell with count, SOS, Saathi, coins 30 | icon | Navigation header (actions) · Notification badge · Tag | B | | As on Home tab |
| Bank details missing on Home | Welcome card: avatar, date, 7:00 AM - 12:00 PM large, You can earn ₹800 - ₹1000, Absent / Present | number | Card (Isolated) · List item: core (Compact, trailing label) · Button Rect ×2 | B | | Shift time set at display size; red / green button fills not in Orbit Button |
| Bank details missing on Home | Task card carousel: Add bank account (3D bank on green), Protect … (3D on orange, cut off) | picture | Card (Isolated, Media top) | B | | Media = 3D illustration on a tinted gradient; card tint per task |
| Bank details missing on Home | Need help? Call our team: 3 people, avatar, name, role, Call | word | List heading · Avatar · Button (Secondary, Small) | C | | Candidate: *Contact tile* (stacked, centred); all three avatars are the same placeholder face |
| Bank details missing on Home | Bottom navigation, 4 tabs | icon | Bottom navigation · Notification badge | A | | 4 tabs here, 5 on the Home tab |
| How to receive money `67:77562` | Header: back, Bank Details; stepped progress (4) | word | Navigation header · Progress bar - Stepped | A | | |
| How to receive money | Title question | word | List heading | A | | |
| How to receive money | Options ×2: I'll provide UPI ID (Tag Fast & Easy) / bank account, large 3D illustration trailing | picture | Tile or Card (Artwork trailing) · Tag | B | | Artwork ~150 px, larger than Artwork custom 48; selected = outline + tint, no radio |
| How to receive money | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Bank Details `67:77737` | Header with Call, language; stepped progress (3) | word | Navigation header · Progress bar - Stepped | A | | |
| Bank Details | Video with play (expert holding phone) | picture | none | C | | Candidate: *Video player* |
| Bank Details | Fields ×3: account number, confirm, IFSC | number | Text field (label) | A | | |
| Bank Details | Floating Saathi | picture | none | C | | Candidate: *Saathi helper*; overlaps the IFSC field |
| Bank Details | Button dock: Verify bank details (disabled) | word | Button · Button dock | A | | |
| Confirm this is you `67:77907` | Header with Call; stepped progress; title | word | Navigation header · Progress bar - Stepped · List heading | A | | |
| Confirm this is you | Name / account number / IFSC rows, each with a green tick | word | List item: core (paragraph, trailing icon) in Card | A | | |
| Confirm this is you | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Confirm this is you | Button dock: Yes / No | word | Button dock (Primary + Secondary) | A | | |
| Bank details added `67:78091` | Scalloped pink tick badge with rays, Bank details added, one line | icon | Empty state (Success) | A | | No button; auto-advance assumed |
| Enter PAN card number `67:78251` | Header: back, Call, language; title | word | Navigation header · List heading | A | | No progress bar on this step |
| Enter PAN card number | PAN card picture with the input set inside it | picture | Text field on none | C | | Candidate: *Document guide* (field placed on the document picture) |
| Enter PAN card number | Save ₹100 - ₹200 extra strip with tick | number | Banner (Success, Low) | A | | |
| Enter PAN card number | Dont have a PAN? Apply for an e-PAN now! | word | Button (Tertiary) | A | | Inline link inside a sentence |
| Enter PAN card number | Floating Saathi | picture | none | C | | Candidate: *Saathi helper* |
| Enter PAN card number | Dock: I'll do later (text) + Confirm | word | Button dock (Tertiary + Primary) | A | | |
| PAN verified `67:78416` | Header: Verification, Call, language | word | Navigation header | A | | |
| PAN verified | Tick + Your PAN is verified! | icon | Empty state (Success) | A | | |
| PAN verified | Detail cards ×2 with leading icons | word | List item: core (leading artwork, trailing label) in Card | A | | Leading icons are megaphone placeholders, one is a person illustration |
| PAN verified | Button dock: Go home | word | Button · Button dock | A | | |
| Insurance `67:78849` | Header: back, Insurance Details | word | Navigation header | A | | |
| Insurance | Hero card: Tag 100% FREE COVERAGE, Health and accidental protection, 3D shield | picture | Message card (Light, Artwork trailing) · Tag | B | yes | Artwork = 3D shield, larger than the trailing slot |
| Insurance | Your Benefits ×4: icon tile, cover up to ₹6,00,000 etc., one line under | word | List heading · List item: core (leading icon, paragraph) | A | | Amounts inline in brand colour inside the label |
| Insurance | Dock: Add nominee + I don't want to add nominee | word | Button dock (Primary + Secondary) | A | | |
| Who should get the money? `67:79026` | Header, stepped progress (3), title | word | Navigation header · Progress bar - Stepped · List heading | A | | |
| Who should get the money? | Relation grid ×8: label + radio | word | Tile (radio) | A | | |
| Who should get the money? | Button dock: Add children (disabled) | word | Button · Button dock | A | | |

## Totals for group 1

**215 regions on 47 screens.**

| Bucket | Regions | Share |
| --- | --- | --- |
| A, Orbit as is | 135 | 63 % |
| B, Orbit with a visual fill | 38 | 18 % |
| C, no Orbit component | 42 | 20 % |

| Medium | Regions | Share |
| --- | --- | --- |
| picture | 61 | 28 % |
| shape | 18 | 8 % |
| icon | 21 | 10 % |
| number | 23 | 11 % |
| word | 92 | 43 % |

**Text risk: 15 regions** (all B: full-bleed scenes in an Empty state, time pills in an Empty state, promos in a Message card).

Per row:

| Row | Regions | A | B | C | picture | shape | icon | number | word | Text risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 00 App tabs | 28 | 14 | 7 | 7 | 8 | 0 | 6 | 6 | 8 | 2 |
| 01 Signup | 35 | 22 | 4 | 9 | 11 | 3 | 0 | 2 | 19 | 1 |
| 01 Signup: House help | 48 | 30 | 10 | 8 | 14 | 7 | 6 | 5 | 16 | 4 |
| 01 Signup: Home cook | 8 | 5 | 1 | 2 | 3 | 2 | 0 | 0 | 3 | 1 |
| 01 Signup: Beauty | 60 | 40 | 11 | 9 | 16 | 6 | 5 | 7 | 26 | 6 |
| 01 Signup: bank, PAN and insurance | 36 | 24 | 5 | 7 | 9 | 0 | 4 | 3 | 20 | 1 |

Read across: almost all A regions are the frame of a screen (navigation header, stepped progress, title, fields, button dock) and are `word` or `shape`. Of the 61 `picture` regions, none is A: 27 are B and 34 are C. Of the 23 `number` regions, 10 are A, 9 B and 4 C.

## C candidates

| Candidate | Regions | Screens |
| --- | --- | --- |
| *Saathi helper* (floating character, sometimes with a voice-wave bubble) | 19 | Earnings · Name and gender · Name and gender, filled · Select your type of work · House help: Confirm these requirements, Pick a training centre, Keep Aadhaar number ready, Upload Aadhaar images, Aadhaar verified · Home cook: Confirm these requirements · Beauty: Work experience, Confirm these requirements, Pick a centre, Aadhaar verified, Add your driving license · Bank: How to receive money, Bank Details, Confirm this is you, Enter PAN card number |
| *Hero scene* (full-bleed photo or illustration above a sheet, or as the whole screen) | 5 | Refer · App opens · Select language · Enter your mobile number · Enter OTP |
| *Document guide* (picture of the ID with the field to look at circled, or the input placed on it) | 4 | House help: Keep Aadhaar number ready · Beauty: Keep Aadhaar number ready, Add your driving license · Enter PAN card number |
| *Picture checklist* (illustrated discs with a green tick and a caption) | 3 | Confirm these requirements in House help, Home cook and Beauty |
| *Accordion* (collapsed / expanded row) | 3 | Name and gender · Name and gender, filled · Upload Aadhaar images |
| *Period switcher* (< July 2025 >) | 1 | Earnings |
| *Statement card* (total band, deductions, payout band, receipt edge) | 1 | Earnings |
| *Stat tile* (3D coin or red card + count + label, stacked) | 1 | Earnings |
| *Reward 3D* (prize podium) | 1 | Refer |
| *Stories row* (photo story thumbnails) | 1 | Notifications |
| *Code display* (large digits to show someone, no slots) | 1 | Share Expert ID and OTP |
| *Contact tile* (avatar, name, role, Call, stacked) | 1 | Bank details missing on Home |
| *Video player* (inline video with play) | 1 | Bank Details |

Recurring B fills worth naming, as they may also want a component: a full-bleed scene in Empty state's artwork slot (7: Get ready to earn, Get trained ×2, Signup done, Take our skill test, Get ready for the skill test, Skill test passed); a time or countdown pill in Empty state's paragraph slot (3: Training Confirmed, Reach the training centre, Skill Test Confirmed); a date stack in Tile's leading Label slot (2: both Pick a centre screens); illustration larger than Tile's 48 artwork (4: gender, work type, payout method, filled gender); red / green Absent / Present buttons (2: Home, Bank details missing on Home).

## Not read, or read only in part

- No `get_metadata` calls were made: Orbit mapping is by eye from the screenshots, not from layer or instance names, so whether a frame is already built from Orbit instances was not checked.
- Training Confirmed `67:69142`: a card under the button dock is cut off and cannot be read (listed as a region with no bucket, not counted).
- Bank details missing on Home `67:77313`: the second card of the task carousel is cut off at the edge (only "Protect … 5 lac" and an orange 3D shape show).
- Skill Test Confirmed `67:74366`: the Refer your friend card is partly under the dock; read from what shows.
- Placeholders on the board, counted as drawn: Profile *View Snabbit Tiering* artwork is a grey disc; Notifications post bodies are Lorem ipsum; the three contact avatars on Bank details missing on Home are the same face; PAN verified row icons are megaphones.
- The system keyboard on Enter OTP was skipped as system UI.
- Every node id resolved; no screenshot failed.
