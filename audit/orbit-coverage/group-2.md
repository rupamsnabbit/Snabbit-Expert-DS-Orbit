# Group 2: Master screens against Orbit

Read 2026-12-19 from *Expert App (Master)* (`crIpLr3EAN0l6U9s7HerTj`), page *All flows*, one `get_screenshot` per screen (53 screens, all resolved). Status bar, home indicator and Android nav bar skipped.

Conventions used throughout, so the counts are comparable:

- **Medium** is what carries the meaning of the region, taken in P1 order (picture → shape → icon → number → word). A leading icon that only labels a row (a pin before a place name) does not make the row `icon`; the name carries it. Headers are `icon` (back, Call, SOS are icon-led).
- A back row plus the large title under it is one region, *Header + title*, on Orbit `Navigation header` (Expanded).
- A section heading is folded into the region it heads (List heading + its card).
- A dimmed page behind a sheet, dialog or tour is not counted again; it is audited on its own screen.
- A colour override on an otherwise Orbit control (black, green or red button; tinted dock) stays **A**, with the override in *Note*.
- **B** also covers an Orbit frame whose slot holds a visual it was not drawn for (an illustration in Message card's icon-circle artwork, a number in Tile's leading label, a 160 picture in Tile's 48 artwork).
- **Text risk** `yes` = the nearest Orbit component's default anatomy is heading + paragraph (Empty state, Banner, Message card, Card, Modal sheet, Tile, List item) **and** the region is visual (picture, shape, number) **and** the bucket is B or C.

## 02 Training at a centre (TC) — `67:97994`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Training Confirmed `67:98366` | Header (back, Call, language) | icon | Navigation header (leading icon, actions: Button Pill Secondary + Select) | A | | |
| Training Confirmed | Top strip "Verify Aadhaar…" | word | System banner (Brand) | A | | |
| Training Confirmed | Status: check disc + title | icon | Empty state (Success), Paragraph off | A | | |
| Training Confirmed | Start-time pill "Starts Friday 10:00 AM" | number | none (Tag / Button Timer nearest) | C | | *Timer pill*; outlined 56 pill, time in heading size |
| Training Confirmed | Your Timings: heading + Change + 2-day timeline | number | List heading (Text button) + Progress steps (Vertical, Bullets, Artwork small) | A | | |
| Training Confirmed | Important: Aadhaar picture + "Please carry your original Aadhaar" + tag | picture | Banner (Accent, Low) + Tag | B | yes | artwork slot (40 icon) holds an Aadhaar-card picture |
| Training Confirmed | Training centre card: heading, photos, name, address, metro/bus, audio, Map/Call/Share | picture | List heading + Card (Isolated, Media top, Media item Carousel) + Button Square ×3 | B | yes | transit row, audio button and captioned square buttons are outside Card elements |
| Training Confirmed | Training videos carousel + dots | picture | Card (Artwork background) in a horizontal row + Page controls | B | yes | artwork background holds a video still with title and play button; Orbit card is 375 wide, these are 173 |
| Training Confirmed | Referral card (cut by dock) | picture | Message card (Light, Artwork trailing) | B | yes | only the top edge shows |
| Training Confirmed | Button dock: Verify Aadhaar + Go to training centre (₹ icon) | word | Button dock (Primary + Secondary) | A | | |
| Day 1 Training Tomorrow `67:99030` | Header | icon | Navigation header | A | | |
| Day 1 Training Tomorrow | Top strip | word | System banner (Brand) | A | | |
| Day 1 Training Tomorrow | Status: check disc + title | icon | Empty state (Success) | A | | |
| Day 1 Training Tomorrow | Start-time pill "Starts tomorrow 10:00 AM" | number | none | C | | *Timer pill* |
| Day 1 Training Tomorrow | Your Timings timeline, Day 1 highlighted "Reach by 9:45 AM" | number | List heading + Progress steps (Vertical, Bullets) | A | | tinted active row and extra "Reach by" line are overrides |
| Day 1 Training Tomorrow | Important: Aadhaar | picture | Banner (Accent) + Tag | B | yes | as above |
| Day 1 Training Tomorrow | Training centre card | picture | Card (Media top, Carousel) + Button Square ×3 | B | yes | as above |
| Day 1 Training Tomorrow | Training videos carousel | picture | Card (Artwork background) + Page controls | B | yes | |
| Day 1 Training Tomorrow | Referral card (cut) | picture | Message card (Artwork trailing) | B | yes | |
| Day 1 Training Tomorrow | Button dock | word | Button dock (Primary + Secondary) | A | | |
| Reach the training centre `67:99696` | Header | icon | Navigation header | A | | |
| Reach the training centre | Top strip | word | System banner (Brand) | A | | |
| Reach the training centre | Status: check disc + title | icon | Empty state (Success) | A | | |
| Reach the training centre | Countdown pill "Starts in 53:43" (orange) | number | none | C | | *Timer pill*, warning colour |
| Reach the training centre | Your Timings timeline, "Reach by 9:45 AM" | number | List heading + Progress steps (Vertical, Bullets) | A | | tinted active row is an override |
| Reach the training centre | Important: Aadhaar | picture | Banner (Accent) + Tag | B | yes | |
| Reach the training centre | Training centre card | picture | Card (Media top, Carousel) + Button Square ×3 | B | yes | |
| Reach the training centre | Training videos carousel | picture | Card (Artwork background) + Page controls | B | yes | |
| Reach the training centre | Referral card (cut) | picture | Message card (Artwork trailing) | B | yes | |
| Reach the training centre | Button dock | word | Button dock (Primary + Secondary) | A | | |
| Reach before 12 pm `67:100362` | Header | icon | Navigation header | A | | |
| Reach before 12 pm | Top strip | word | System banner (Brand) | A | | |
| Reach before 12 pm | Status: warning disc + 2-line title | icon | Empty state (Warning) | A | | Orbit headline is one line; this is two |
| Reach before 12 pm | Your Timings timeline, "Reach by 12:00 PM" (warning tint) | number | List heading + Progress steps (Vertical, Bullets) | A | | tinted row override |
| Reach before 12 pm | Important: Aadhaar | picture | Banner (Accent) + Tag | B | yes | |
| Reach before 12 pm | Training Centres heading (card cut by dock) | word | List heading | A | | card below the fold not in frame |
| Reach before 12 pm | Button dock: View directions | word | Button dock (Primary) | A | | |
| Share Expert ID and OTP `67:100991` | Header + title (back, language) | word | Navigation header (Expanded) | A | | |
| Share Expert ID and OTP | Your Expert ID box "#AB12456" | number | Text field (Read only, Label) | A | | brand-tint border is an override |
| Share Expert ID and OTP | Trainer OTP card "5 4 2" + validity line | number | none (PIN code is an input) | C | | *Code display*: digits about 48 tall |
| Day 2 Training Tomorrow `67:101164` | Header | icon | Navigation header | A | | |
| Day 2 Training Tomorrow | Top strip | word | System banner (Brand) | A | | |
| Day 2 Training Tomorrow | Status: check disc + title | icon | Empty state (Success) | A | | |
| Day 2 Training Tomorrow | Start-time pill | number | none | C | | *Timer pill* |
| Day 2 Training Tomorrow | Your Timings: Completed / Missed / upcoming with status icons | icon | List heading + Progress steps (Vertical, Artwork medium, Label trailing) | A | | coloured rail and success/warning icons are overrides; Orbit marker is `icon` colour |
| Day 2 Training Tomorrow | Important: Aadhaar | picture | Banner (Accent) + Tag | B | yes | |
| Day 2 Training Tomorrow | Training centre card | picture | Card (Media top, Carousel) + Button Square ×3 | B | yes | |
| Day 2 Training Tomorrow | Referral card "Refer your friend ₹5,000" (cut) | picture | Message card (Artwork trailing) | B | yes | two-character illustration |
| Day 2 Training Tomorrow | Button dock: Proceed to Training | word | Button dock (Primary) | A | | |
| Missed Day 2 Training `67:101809` | Header | icon | Navigation header | A | | |
| Missed Day 2 Training | Status: warning disc + 2-line title | icon | Empty state (Warning) | A | | 2-line headline |
| Missed Day 2 Training | Available dates: 3 date options + Submit | number | Button group (Rect) + Button (Primary) | B | | label slot holds day + date on two lines; Orbit label is one line |
| Missed Day 2 Training | Your Timings: Completed / Missed | icon | List heading + Progress steps (Vertical, Artwork medium, Label trailing) | A | | coloured status overrides |
| Missed Day 2 Training | Important: Aadhaar | picture | Banner (Accent) + Tag | B | yes | |
| Change training centre `67:102188` | Header + title | word | Navigation header (Expanded) | A | | |
| Change training centre | Nearby centres: radio rows, name + pin + distance | word | List heading + List item: control (Radio) | A | | radio is leading here, trailing in Orbit; rows drawn as separate cards |
| Change training centre | Button dock (disabled) | word | Button dock (Primary, Disabled) | A | | |
| Change training date `67:102341` | Header + title | word | Navigation header (Expanded) | A | | |
| Change training date | Date options: radio + big date + month + weekday | number | List heading + Tile (Radio, Leading content Label) | B | yes | leading label slot holds a 24 numeral over month |
| Change training date | Mascot sticker (bottom right) | picture | none | C | | *Mascot helper* |
| Change training date | Button dock: Change date | word | Button dock (Primary) | A | | |

## 02 Training by videos in the app (TC-less) — `67:102382`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Welcome to Snabbit Training `67:102754` | Mascot in disc + "Welcome to Snabbit Training" + line with 5★ tag | picture | Empty state (Custom) + Tag | B | yes | 64 artwork slot holds a 150 character illustration; 2-line headline in brand colour |
| Training home `67:102974` | Header (title, Call, language) | icon | Navigation header | A | | |
| Training home | Hero: "Welcome to Snabbit Training" + books illustration on pink gradient | picture | Message card (Light, Artwork trailing) | B | yes | Orbit artwork is an icon in a circle; gradient fill is an override |
| Training home | Module rail: Intro (illustration), Payouts/Apps/Grooming locked | picture | Tabs (Intrinsic, with icons) | B | | icon slot (24) holds 64 discs with art or lock |
| Training home | Chapters 1/6 + bar | shape | Progress bar - Determinate (label) | A | | |
| Training home | Video grid 2 × 2: thumbnails, play, lock, "10s left" | picture | Card (Media item Video) in a 2-column grid | B | yes | Orbit card 375 wide; tiles 172 |
| Training home | Mascot peeking at edge | picture | none | C | | *Mascot helper* |
| Training home | Button dock: Start Training (play icon) | word | Button dock (Primary) | A | | |
| Training video `67:103331` | Header over video (title, "Currently playing", Call, language) | icon | Navigation header (Floating) | A | | sits on the video |
| Training video | Segment progress (4 bars) | shape | Progress bar - Stepped | A | | |
| Training video | Full-screen video with scrubber and time chip | picture | none (Slider + Tooltip for the scrubber only) | C | | *Video player* |
| Start knowledge check `67:103475` | Header | icon | Navigation header | A | | |
| Start knowledge check | Module rail | picture | Tabs (with icons) | B | | as Training home |
| Start knowledge check | Chapters 6/6 + full bar with check cap | shape | Progress bar - Determinate | A | | check end-cap is an override |
| Start knowledge check | Video grid, all done (check marks) | picture | Card (Media Video) grid | B | yes | |
| Start knowledge check | Mascot sticker | picture | none | C | | *Mascot helper* |
| Start knowledge check | Dock: clipboard illustration + "Start your knowledge check" + auto-advance button | picture | Modal sheet (Artwork trailing) / Button dock + Button (Timer) | B | yes | artwork slot holds a clipboard illustration; button fill animates |
| A question `67:103779` | Header (title, subtitle, Call, language) | icon | Navigation header | A | | |
| A question | Segment progress | shape | Progress bar - Stepped | A | | |
| A question | Question text (Hinglish, 3 lines) | word | text style (Heading) | A | | |
| A question | Mascot sticker beside question | picture | none | C | | *Mascot helper* |
| A question | 2 × 2 picture options with radio + label | picture | Tile (Radio, Artwork custom) | B | yes | 48 artwork slot holds a 160 illustration on top |
| A question | Button dock (disabled) | word | Button dock (Primary, Disabled) | A | | |
| Correct answer `67:103952` | Header | icon | Navigation header | A | | |
| Correct answer | Segment progress | shape | Progress bar - Stepped | A | | |
| Correct answer | Question text | word | text style | A | | |
| Correct answer | Mascot sticker | picture | none | C | | *Mascot helper* |
| Correct answer | 2 picture options (chosen correct, other greyed) | picture | Tile (Radio, Artwork custom) | B | yes | |
| Correct answer | Result dock: check + "Correct answer!" + Continue | icon | Banner (Positive, Icon) + Button dock | A | | green-tinted dock and green button are overrides |
| Correct answer | Confetti | picture | none | C | | *Celebration overlay* |
| Wrong answer `67:104309` | Header | icon | Navigation header | A | | |
| Wrong answer | Segment progress | shape | Progress bar - Stepped | A | | |
| Wrong answer | Question text | word | text style | A | | |
| Wrong answer | Mascot sticker | picture | none | C | | *Mascot helper* |
| Wrong answer | 2 picture options (chosen wrong, red) | picture | Tile (Radio, Artwork custom) | B | yes | |
| Wrong answer | Result dock: X + "Wrong answer." + Watch video again | icon | Banner (Negative, Icon) + Button dock | A | | red dock and red button are overrides |
| Assessment Completed `67:104514` | Status: check disc + title | icon | Empty state (Success) | A | | |
| Assessment Completed | Scene: expert cheering through a window frame | picture | none (Empty state artwork is 64) | C | | *Celebration scene* |
| Assessment Completed | Confetti | picture | none | C | | *Celebration overlay* |
| Assessment Completed | Button: Claim certificate (textured) | word | Button dock (Primary) | A | | texture fill is an override |
| You are now an Expert `67:105002` | Brand card: "You are now a Snabbit Expert" + expert photo + arcs | picture | Card (Artwork background) | B | yes | artwork background holds a full photo and brand arcs |
| You are now an Expert | Button dock: Start working | word | Button dock (Primary) | A | | |
| Assessment Failed `67:105165` | Character + X disc + "Assessment Failed" | picture | Empty state (Failure) | B | yes | 64 artwork slot holds a 200 character |
| Assessment Failed | Score tiles: Correct 7 / Wrong 8 | number | none (Tile / Card nearest) | C | yes | *Stat tile*: tinted header band, count in display size |
| Assessment Failed | Button dock: Rewatch videos | word | Button dock (Primary) | A | | |

## 02 App education — `67:105346`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Starts from training `67:105718` | Header (title, Call, language) | icon | Navigation header | A | | |
| Starts from training | Module rail | picture | Tabs (with icons) | B | | as Training home |
| Starts from training | Chapters 3/6 + bar with knob | shape | Progress bar - Determinate | A | | knob is an override |
| Starts from training | Video grid | picture | Card (Media Video) grid | B | yes | |
| Starts from training | Mascot sticker | picture | none | C | | *Mascot helper* |
| Starts from training | Button dock: Continue Training (₹ icon) | word | Button dock (Primary) | A | | |
| Login `67:106072` | Tour dim with the attendance card spotlit | shape | Modal overlay (no cut-out in Orbit) | C | | *Tour spotlight*; the Home behind is a flat image |
| Login | Spotlit attendance card: date, 7:00 AM - 12:00 PM, Present, Change, Login | number | Card (Isolated: Heading line, Line item, Button item) | B | yes | heading line holds the time range in large figures |
| Change attendance `67:106204` | Tour dim over whole Home | shape | Modal overlay | C | | *Tour spotlight*; nothing is spotlit in the render |
| Job flow `67:107216` | Floating header: bell + badge, SOS, Saathi, coins 30 | icon | Navigation header (Floating, actions) + Notification badge | B | | action slot holds 40 icon discs with caption chips under them |
| Job flow | Map with expert pin and job pins | shape | none | C | | *Map with pin* |
| Job flow | "Searching for jobs nearby" bar with glowing edge | word | none (Tile / Progress bar - Indeterminate nearest) | C | | *Job search status* |
| Job flow | More From Snabbit: referral banner with photo, ₹4000, Refer Now | picture | List heading + Message card (Dark, Artwork trailing) | B | yes | artwork slot holds a 280 wide photo |
| Job flow | Bottom navigation, ₹4000 badge on Refer | icon | Bottom navigation (4 tabs) + Notification badge | A | | badge carries an amount |

## 03 Go live — `24:600`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Passed training `29:40523` | Scene: expert raising Snabbit Expert trophy, training centre, confetti | picture | none | C | | *Celebration scene* (full bleed, about 560 tall) |
| Passed training | "CONGRATULATIONS!" + 2-line title | word | text styles (Empty state headline, no artwork) | A | | |
| Passed training | Button: Continue | word | Button dock (Primary) | A | | black fill is an override; Orbit Primary is brand |
| Pick joining date `29:40556` | Header + title (back, language) | word | Navigation header (Expanded) | A | | |
| Pick joining date | Audio strip: play, scrubber, speaker | shape | none (Slider nearest) | C | | *Voice player* |
| Pick joining date | Date options: radio + big date + weekday | number | Tile (Radio, Leading content Label) | B | yes | label slot holds a 24 numeral |
| Pick joining date | Show more dates | word | Button (Tertiary, Small) | A | | |
| Pick joining date | Button dock: Continue | word | Button dock (Primary) | A | | |
| Your kit is ready `68:143242` | Header + title + paragraph | word | Navigation header (Expanded) | A | | paragraph under the title is not in Orbit's header |
| Your kit is ready | Audio strip | shape | none | C | | *Voice player* |
| Your kit is ready | T-shirt card: photo, name, size, stepper, size chips S–XXL | picture | List item: core (Custom artwork) + Stepper + Button group (Rect, Small) | B | yes | 48 artwork slot holds an 80 product photo |
| Your kit is ready | Pant card: photo, name, size, stepper, "Not your size? Change size" | picture | List item: core (Custom artwork) + Stepper + List item: core (Button trailing) | B | yes | as above |
| Your kit is ready | Button dock: Continue | word | Button dock (Primary) | A | | |
| Select your shift & location `68:143583` | Header + title | word | Navigation header (Expanded) | A | | |
| Select your shift & location | Audio strip | shape | none | C | | *Voice player* |
| Select your shift & location | Filters card: Work area, Shift time, Shift type selects | word | Select ×3 (Label) / Field group | A | | |
| Select your shift & location | Hotspot options: radio, name, "Earn upto ₹22,000", pin + area, clock + "8 AM to 2 PM, 6 hrs" | number | none (Tile Radio + Label trailing nearest) | C | yes | *Rich option card*: second row of icon + value pairs |
| Select your shift & location | Button dock (disabled) | word | Button dock (Primary, Disabled) | A | | |
| Select preferred work areas `68:143775` | Sheet header: title + speaker button | word | Modal sheet + Sheet header (Fixed, trailing button) | A | | |
| Select preferred work areas | Search a location | word | Search field | A | | envelope icon instead of search is an override |
| Select preferred work areas | Area options: rank 1 / radio, name, distance, landmark + speaker, "Best for you" | word | none (Tile Radio + Label trailing nearest) | C | | *Rich option card* |
| Select preferred work areas | Confirm | word | Button dock (Primary) | A | | |
| Select your shift start time `68:144946` | Sheet header: title + speaker | word | Sheet header | A | | |
| Select your shift start time | Morning / Afternoon / Evening, time range, sun/sunset/moon icon | icon | Tile (Radio, Artwork large) | A | | artwork drawn trailing; Orbit puts it leading |
| Select your shift start time | Confirm | word | Button dock (Primary) | A | | |
| Pick a shift that suits you `68:144650` | Sheet header: title + speaker | word | Sheet header | A | | |
| Pick a shift that suits you | Full Time / Part Time with clock-dial pictogram | shape | Tile (Radio, Artwork custom) | B | yes | 48 artwork slot holds a 72 clock dial showing hours |
| Pick a shift that suits you | Confirm | word | Button dock (Primary) | A | | |
| Select your lunch duration `68:145212` | Header + title | word | Navigation header (Expanded) | A | | |
| Select your lunch duration | Audio strip | shape | none | C | | *Voice player* |
| Select your lunch duration | 30 / 45 / 60 min options | number | Button group (Rect, Medium) | A | | radio dot inside each option is an override |
| Select your lunch duration | Button dock: Confirm my lunch | word | Button dock (Primary) | A | | |
| Update your shift timings `68:145350` | Header + title | word | Navigation header (Expanded) | A | | |
| Update your shift timings | Audio strip | shape | none | C | | *Voice player* |
| Update your shift timings | Lunch options (30 min selected) | number | Button group (Rect) | A | | |
| Update your shift timings | Shift timing options: radio, time range, subtitle, weather icon, green "Earn upto ₹…" band | number | none (Tile Radio nearest) | C | yes | *Rich option card*: earnings footer band |
| Update your shift timings | Button dock | word | Button dock (Primary) | A | | |
| Confirm your shift timings `68:145514` | Header + title | word | Navigation header (Expanded) | A | | |
| Confirm your shift timings | Audio strip | shape | none | C | | *Voice player* |
| Confirm your shift timings | Hotspot row: pin disc + "Wipro Park, 2nd Block…" | word | List item: core (Custom artwork) | A | | dashed outline is an override |
| Confirm your shift timings | Two schedule cards: day band, start–end time, hours | number | Card (Eyebrow + Line items) | B | yes | eyebrow drawn as a tinted day band; times in large figures with icons |
| Confirm your shift timings | Estimated monthly ₹35,000, joining bonus +₹1,000 | number | List item: core (Compact, Icon small, Label trailing) ×2 | A | | |
| Confirm your shift timings | Button dock | word | Button dock (Primary) | A | | |
| Hotspot location `29:40722` | Header + title | word | Navigation header (Expanded) | A | | |
| Hotspot location | Audio strip | shape | none | C | | *Voice player* |
| Hotspot location | Your Cluster: Powai | word | List item: core (Label trailing) | A | | |
| Hotspot location | Hotspot card: 4 photos +4, name, address, Maps | picture | Card (Media top, Carousel) + Button Square | B | yes | photo strip of 4 small thumbs, not one Large media |
| Hotspot location | Button dock: Proceed | word | Button dock (Primary) | A | | |
| Terms and conditions `68:145735` | Header + title | word | Navigation header (Expanded) | A | | |
| Terms and conditions | Audio strip | shape | none | C | | *Voice player* |
| Terms and conditions | Legal text (subheading + long paragraphs) | word | text styles | A | | |
| Terms and conditions | Decline / Accept | word | Button dock (Secondary + Primary, side by side) | A | | |
| Congratulations `29:40782` | Sheet: "Congratulations", expert photo, arcs, "You are now a Snabbit Expert", Get started | picture | Modal sheet (Artwork on top) | B | yes | artwork slot holds a photo on a brand gradient; white button is an override |
| Congratulations | Confetti over sheet and Home | picture | none | C | | *Celebration overlay* |

## 04 Login — `24:655`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Home before login `68:145813` | Header: bell + badge, SOS, Saathi, coins 30 | icon | Navigation header (Floating, actions) + Notification badge | B | | action slot holds 40 icon discs with caption chips |
| Home before login | Attendance card: date, 7:00 AM - 12:00 PM, Present, Change, Login | number | Card (Isolated: Heading line, Line item, Button item) | B | yes | heading line holds the time range in large figures |
| Home before login | Login-by strip: arrow + "Login by 6:50 AM" + coin chip 1 | number | Banner (Warning, Low, Icon) | B | yes | trailing slot holds a 3D coin + count chip |
| Home before login | Your Hotspot: pin, place, 3.2 km away, Map button | word | List item: core (Icon small, Button trailing) | A | | caption under the icon button is an override |
| Home before login | Bottom navigation | icon | Bottom navigation (4 tabs) | A | | |
| Login selfie `33:33340` | Header: back, "Take a selfie", subtitle | word | Navigation header (title + subtitle) | A | | |
| Login selfie | Camera view with face oval and logo box | picture | none | C | | *Camera frame* |
| Login selfie | "Align the face and logo" + two example thumbs with checks | picture | none (Card nearest) | C | yes | *Do/don't example* |
| Selfie not accepted `33:33366` | Header | word | Navigation header | A | | |
| Selfie not accepted | Camera view, red frame, X | picture | none | C | | *Camera frame* (error) |
| Selfie not accepted | "Your uniform is not visible" | word | text style | A | | |
| Selfie not accepted | Wrong / right example photos with X and check | picture | none (Card nearest) | C | yes | *Do/don't example* |
| Selfie not accepted | Button dock: Retake Selfie | word | Button dock (Primary) | A | | |
| Login successful `33:33419` | Header | word | Navigation header | A | | |
| Login successful | Camera view, green wash, check + "Login successful" | picture | none | C | | *Camera frame* (success) |
| Login successful | Align guide with two example thumbs | picture | none | C | yes | *Do/don't example* |

## 05 Shift — `24:694`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Waiting for a job `33:33445` | Floating header: bell, SOS, Saathi, coins | icon | Navigation header (Floating) + Notification badge | B | | as Home before login |
| Waiting for a job | Map with expert pin and job pins | shape | none | C | | *Map with pin* |
| Waiting for a job | "Searching for jobs nearby" bar | word | none | C | | *Job search status* |
| Waiting for a job | Snabbit stories: 4 story circles | picture | List heading + Avatar (XXLarge, placeholder) row | B | | picture slots are empty grey in the frame |
| Waiting for a job | More From Snabbit: referral carousel | picture | List heading + Message card - Carousel | B | yes | photo larger than the artwork slot |
| Waiting for a job | Bottom navigation (5 tabs, ₹4000 badge) | icon | Bottom navigation + Notification badge | A | | |
| Lunch break `33:33544` | Header over map strip | icon | Navigation header (Floating) + Notification badge | B | | |
| Lunch break | Map strip behind the sheet | shape | none | C | | *Map with pin* (pins hidden) |
| Lunch break | Tiffin and bottle illustration | picture | Card (Media top, Media item Illustration) | A | | |
| Lunch break | "TIME LEFT 28:23" pill with green progress outline | shape | none (Progress circle / Button Timer nearest) | C | | *Timer pill* |
| Lunch break | End Break & Start Earning | word | Card Button item / Button (Primary) | A | | |
| Lunch break | More From Snabbit: referral banner | picture | Message card (Dark, Artwork trailing) | B | yes | |
| Lunch break | Bottom navigation (covered) | icon | Bottom navigation | A | | |
| Mark leave days `34:37598` | Header: back, Help (phone), refresh | icon | Navigation header (actions) | A | | real-device screenshot (a picture on the board) |
| Mark leave days | "Your leave applications" | word | text style | A | | centred title |
| Mark leave days | Leave list: day-count tile, date range, applied date, status tag | number | List item: core (Custom artwork, Badge/Label trailing) + Tag | B | yes | 48 artwork slot holds the day count "1 days" |
| Mark leave days | Floating + button | icon | Button (Circle) | A | | brand-filled Circle is an override; Orbit Circle is Secondary/Tertiary only |
| Select leave days `34:37606` | Sheet header: grabber + "Apply leave" | word | Modal sheet + Sheet header (Draggable) | A | | real-device screenshot |
| Select leave days | From / To date fields with calendar icon | word | Text field (trailing icon) ×2 | A | | |
| Select leave days | Continue (disabled) | word | Button (Primary, Disabled) | A | | |
| End shift `33:33752` | Floating header | icon | Navigation header (Floating) + Notification badge | B | | |
| End shift | Map with pins | shape | none | C | | *Map with pin* |
| End shift | Shift-end bar: clock-check icon, "Shift ends at 6:00PM", Logout | number | List item: core (Icon, Button trailing) | A | | |
| End shift | More From Snabbit: referral carousel + dots | picture | Message card - Carousel + Page controls | B | yes | |
| End shift | Bottom navigation | icon | Bottom navigation | A | | |
| After logout, earnings `33:33927` | Header: back + "Today's Earnings - 13 March" | word | Navigation header | A | | |
| After logout, earnings | "Logout Successful" strip | icon | Snackbar (leading icon) / Banner (Positive) | A | | |
| After logout, earnings | Attendance summary: Present / Full Shift band, shift timing, login and logout times | number | Card (Eyebrow + Compact lists) | B | yes | eyebrow drawn as a filled status band |
| After logout, earnings | Daily Earnings ₹530 with breakdown, coins and red-card chips | number | Card (Currency line + Compact lists) | B | yes | nested greyed sub-breakdown and 3D coin / red-card chips beyond Card elements |
| After logout, earnings | Shakti Bonus: ₹1,000 / ₹2,000 / ₹3,000 tiers + 3 milestone bars with 3D medals | shape | none (Progress bar - Determinate nearest) | C | | *Milestone progress bar* |
| After logout, earnings | Joining Bonus: 3D badge, 7 Full Shifts done, bar with +1 | shape | none | C | | *Milestone progress bar* |
| After logout, earnings | Winback Bonus: same pattern | shape | none | C | | *Milestone progress bar* |
| After logout, earnings | Vishwaas Bonus row: logo, title, paragraph, chevron | word | List item: core (Custom artwork, Chevron) | A | | |

## 05 Shift: no show — `74:22278`

| Screen | Region | Medium | Orbit | Bucket | Text risk | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Login by 6:40 AM `74:22557` | Floating header | icon | Navigation header (Floating) + Notification badge | B | | |
| Login by 6:40 AM | Attendance card | number | Card (Heading line, Line item, Button item) | B | yes | |
| Login by 6:40 AM | Login-by strip "6:40 AM" + coin chip 3 | number | Banner (Warning, Low) | B | yes | 3D coin chip in trailing slot |
| Login by 6:40 AM | Your Hotspot | word | List item: core (Icon small, Button trailing) | A | | |
| Login by 6:40 AM | More From Snabbit: referral banner | picture | Message card (Artwork trailing) | B | yes | |
| Login by 6:40 AM | Bottom navigation | icon | Bottom navigation | A | | |
| No Show in 25 min `74:22432` | Floating header | icon | Navigation header (Floating) | B | | |
| No Show in 25 min | Attendance card | number | Card | B | yes | |
| No Show in 25 min | Strip "No Show in 25:12 min" + red-card chip 5 (critical tint) | number | Banner (Negative, Low) | B | yes | 3D red card + count in trailing slot |
| No Show in 25 min | Your Hotspot | word | List item: core | A | | |
| No Show in 25 min | More From Snabbit: referral banner | picture | Message card | B | yes | |
| No Show in 25 min | Bottom navigation | icon | Bottom navigation | A | | |
| No show countdown `74:22628` | Centred alert: critical gradient frame + "NO SHOW" | word | Dialog (web, 480) / Modal overlay | C | | *Alert dialog (mobile)*: Orbit Dialog is a 480 web modal |
| No show countdown | "TIME LEFT 15:23" pill with red progress outline | shape | none | C | | *Timer pill* |
| No show countdown | No Show row + red-card chip 5 | number | List item: core (Icon) + Tag | B | yes | trailing slot holds a 3D red card + count |
| No show countdown | Your Hotspot | word | List item: core (Icon small, Button trailing) | A | | |
| No show countdown | Login | word | Button (Primary) | A | | |
| Red cards for no show `74:22711` | Five 3D "-50" red cards + "NO SHOW" ribbon over dimmed Home | picture | none | C | | *Reward 3D* (penalty variant) |
| No Show Today `74:22809` | Floating header | icon | Navigation header (Floating) | B | | |
| No Show Today | No Show Today card: picture circle + title + date | picture | Empty state (Failure / Custom) | B | yes | picture slot is an empty placeholder circle |
| No Show Today | Tomorrow card: date, 7:00 AM - 12:00 PM, ₹800 - ₹1000, Absent / Present | number | Card (Heading line, Line items, Button items) | B | yes | red and green buttons are overrides |
| No Show Today | More From Snabbit (cut) | picture | Message card | B | yes | |
| No Show Today | Bottom navigation | icon | Bottom navigation | A | | |
| Or, she reaches in time `74:22879` | Centred alert + "NO SHOW" | word | Dialog | C | | *Alert dialog (mobile)* |
| Or, she reaches in time | Timer pill 15:23 | shape | none | C | | *Timer pill* |
| Or, she reaches in time | No Show row + red-card chip | number | List item: core + Tag | B | yes | |
| Or, she reaches in time | "You have Reached", 0 km away, Map | word | List item: core | A | | success colour is an override |
| Or, she reaches in time | Login | word | Button (Primary) | A | | |
| Searching for jobs `74:22962` | Floating header | icon | Navigation header (Floating) | B | | |
| Searching for jobs | Map with pins | shape | none | C | | *Map with pin* |
| Searching for jobs | "Searching for jobs nearby" | word | none | C | | *Job search status* |
| Searching for jobs | More From Snabbit: referral banner | picture | Message card | B | yes | |
| Searching for jobs | Bottom navigation | icon | Bottom navigation | A | | |

## Totals (group 2: 7 rows, 53 screens)

256 regions in all.

| Bucket | Regions |
| --- | --- |
| A, Orbit as is | 129 |
| B, Orbit with a visual fill | 72 |
| C, no Orbit component | 55 |

| Medium | Regions | A | B | C |
| --- | --- | --- | --- | --- |
| picture | 66 | 1 | 45 | 20 |
| shape | 29 | 7 | 1 | 21 |
| icon | 46 | 37 | 9 | 0 |
| number | 34 | 9 | 17 | 8 |
| word | 81 | 75 | 0 | 6 |

**Text risk: 64 regions.**

Per row:

| Row | Regions | A | B | C | Text risk |
| --- | --- | --- | --- | --- | --- |
| 02 Training at a centre | 61 | 36 | 19 | 6 | 18 |
| 02 Training by videos | 45 | 23 | 12 | 10 | 11 |
| 02 App education | 14 | 4 | 5 | 5 | 3 |
| 03 Go live | 54 | 34 | 7 | 13 | 9 |
| 04 Login | 16 | 7 | 3 | 6 | 5 |
| 05 Shift | 33 | 15 | 10 | 8 | 6 |
| 05 Shift: no show | 33 | 10 | 16 | 7 | 12 |

Read across: 75 of the 81 word regions are A, but only 17 of the 129 visual regions (picture, shape, number) are. 1 of the 66 picture regions is A (the illustration in Card's Media item); 21 of the 29 shape regions are C.

## C candidates

| Candidate | Regions | Screens |
| --- | --- | --- |
| *Voice player* (play, scrubber, speaker strip under the header) | 8 | Pick joining date, Your kit is ready, Select your shift & location, Select your lunch duration, Update your shift timings, Confirm your shift timings, Hotspot location, Terms and conditions (and the speaker buttons in the three Go live sheet headers) |
| *Timer pill* (start time or countdown in an outlined pill, optionally with a progress outline) | 7 | Training Confirmed, Day 1 Training Tomorrow, Reach the training centre, Day 2 Training Tomorrow, Lunch break, No show countdown, Or she reaches in time |
| *Mascot helper* (floating character sticker) | 7 | Change training date, Training home, Start knowledge check, A question, Correct answer, Wrong answer, Starts from training |
| *Map with pin* (expert pin, job pins) | 5 | Job flow, Waiting for a job, Lunch break, End shift, Searching for jobs |
| *Celebration overlay* (confetti) | 3 | Correct answer, Assessment Completed, Congratulations |
| *Job search status* ("Searching for jobs nearby" bar) | 3 | Job flow, Waiting for a job, Searching for jobs |
| *Rich option card* (radio, title, earnings or distance, icon detail row, audio) | 3 | Select your shift & location, Select preferred work areas, Update your shift timings |
| *Camera frame* (live view, face oval, logo box; error and success states) | 3 | Login selfie, Selfie not accepted, Login successful |
| *Do/don't example* (paired example photos with check and X) | 3 | Login selfie, Selfie not accepted, Login successful |
| *Milestone progress bar* (bar with reward tiers and 3D medal markers) | 3 | After logout, earnings (Shakti, Joining, Winback) |
| *Celebration scene* (full-width reward illustration) | 2 | Passed training, Assessment Completed |
| *Tour spotlight* (dim with a cut-out and tooltip) | 2 | Login, Change attendance (App education) |
| *Alert dialog (mobile)* (centred critical card) | 2 | No show countdown, Or she reaches in time |
| *Code display* (large OTP digits) | 1 | Share Expert ID and OTP |
| *Video player* | 1 | Training video |
| *Stat tile* (score count under a tinted band) | 1 | Assessment Failed |
| *Reward 3D* (red cards dropping, penalty) | 1 | Red cards for no show |

Recurring B fills that would become C candidates if the slot is not widened (not counted above): the 3D coin or red-card count chip in a Banner or List item trailing slot (5 regions), the floating header's captioned icon discs (9 regions), photo or illustration in Message card's icon-circle artwork (13 regions), and a large numeral in Tile or List item's leading slot (3 regions, plus the two-line date labels in Button group on Missed Day 2 Training).

## Not read, or read only in part

- **App education tooltips** (`67:106072` Login, `67:106204` Change attendance, `67:107216` Job flow): the tour tooltips are loose layers and do not render; `67:106076` (*Frame 2147243766*, 193 × 64, partly outside the frame) is empty. The *Change attendance* render shows only the dim, nothing spotlit. The Home behind the two dimmed tour screens is a flat image (`image 353651`), not counted.
- **Empty picture slots**: *Snabbit stories* circles (`33:33445`) and the *No Show Today* illustration circle (`74:22809`) are grey placeholders in the frame; their picture is unknown.
- **Cut off by the frame**: the referral card under the training-video carousel in `67:98366`, `67:99030`, `67:99696` (top edge only) and the Training Centres card in `67:100362` (below the dock).
- **Mark leave days** and **Select leave days** (`34:37598`, `34:37606`) are real-device screenshots placed as pictures, in an older visual style; regions read from the picture.
- Dimmed pages behind sheets and dialogs (`68:143775`, `68:144946`, `68:144650`, `29:40782`, `34:37606`, `74:22628`, `74:22711`, `74:22879`) are not counted again.
- Every node id resolved.
