# Rupam's orbit workspace — the one Paper file

All Paper work happens in this file (`DECISIONS.md` 2026-12-19, `CLAUDE.md` § *Designing on Paper*).

| | |
| --- | --- |
| File | *Rupam's orbit workspace* · `01MA6A9KF5GN69C077TWZD0K2G` · team *Rupam's Team*, folder *Projects* |
| Tokens | Orbit, Snabbit Expert theme only: 487 from `tools/tokens_to_paper.py` plus `--font-sans` (Outfit). No `--legacy-*` token. Semantic tokens alias primitives. |
| Created | 2026-12-19 |

## Pages

| Page | Id | What it holds |
| --- | --- | --- |
| Read me | `Pa1` | The five rules, as one artboard. |
| Orbit components | `Pa2` | One artboard per Orbit component (57), named as Figma names it, showing its main variants and states. |
| Demo screens | `Pa3` | Three test screens (home, form, bottom sheet) built only from component instances, to check that the components compose. Not a project and not evidence. |
| *one page per project* | — | Named the project slug (`<slug>`, then `<slug> · <what>`). Created with `create_page` when the project starts. |

## Components

Paper names a component after its code function, so the name in Paper's component list has no spaces (`ListItemCore`). The Figma name is on the artboard, on the component's root layer and in its first comment line. Place one with `import X from 'paper:components/<id>'`.

Every component was built from `components/<name>.md` and the live demo, and its artboard was compared with `site/components/img/<name>.png` on 2026-12-19.

| Figma name | Paper name | Id | Artboard |
| --- | --- | --- | --- |
| Artwork container | ArtworkContainer | `CaB` | Artwork |
| badge (artwork) | Badge | `CaA` | Artwork |
| Avatar | Avatar | `Ca7` | Avatar |
| Banner | Banner | `Ca12` | Banner |
| Bottom navigation | BottomNavigation | `Ca1W` | Bottom navigation |
| ↳ Tab element | TabElement | `Ca1U` | Bottom navigation |
| Button | Button | `Ca1` | Button |
| Button group | ButtonGroup | `Ca1G` | Button group |
| Card | Card | `Ca5` | Card |
| Check | Check | `Ca2` | Check |
| Country field | CountryField | `Ca1O` | Country field |
| Dialog | Dialog | `CaS` | Dialog |
| Divider | Divider | `CaJ` | Divider |
| Empty state | EmptyState | `Ca1F` | Empty state |
| Field group | FieldGroup | `Ca1S` | Field group |
| File drop | FileDrop | `Ca1T` | File drop |
| Grabber - List | GrabberList | `CaI` | Grabber - List |
| Hint badge | HintBadge | `CaM` | Hint badge |
| List heading | ListHeading | `CaU` | List heading |
| List item: control | ListItemControl | `CaP` | List item: control |
| List item: core | ListItemCore | `Ca8` | List item: core |
| Menu | Menu | `Ca1P` | Menu |
| Menu item | MenuItem | `Ca1C` | Menu item |
| Message card | MessageCard | `CaL` | Message card |
| Message card - Carousel | MessageCardCarousel | `CaN` | Message card - Carousel |
| Modal full screen | ModalFullScreen | `Ca1N` | Modal full screen |
| Modal overlay | ModalOverlay | `CaV` | Modal overlay |
| Modal sheet | ModalSheet | `Ca1B` | Modal sheet |
| Modal sheet - Large title | ModalSheetLargeTitle | `Ca1D` | Modal sheet |
| ↳ Slot - Sheet content · Sheet content - Text · Chip - Sheet · Sheet content - Chips | SlotSheetContent · SheetContentText · ChipSheet · SheetContentChips | `Ca15` · `Ca16` · `Ca17` · `Ca19` | Modal sheet |
| Navigation header | NavigationHeader | `Ca1R` | Navigation header |
| Notification badge | NotificationBadge | `CaQ` | Notification badge |
| Page controls | PageControls | `CaR` | Page controls |
| Password field | PasswordField | `Ca14` | Password field |
| PIN code | PinCode | `Ca1M` | PIN code |
| Progress bar - Determinate | ProgressBarDeterminate | `Ca6` | Progress bar - Determinate |
| Progress bar - Indeterminate | ProgressBarIndeterminate | `Ca9` | Progress bar - Indeterminate |
| Progress bar - Stepped | ProgressBarStepped | `CaC` | Progress bar - Stepped |
| Progress circle | ProgressCircle | `CaD` | Progress circle |
| Progress pill - Determinate | ProgressPillDeterminate | `CaG` | Progress pill - Determinate |
| Progress steps | ProgressSteps | `Ca11` | Progress steps |
| ↳ Progress steps element - horizontal / vertical | ProgressStepsElementHorizontal / …Vertical | `CaX` / `CaZ` | Progress steps |
| Radio | Radio | `Ca3` | Radio |
| Search field | SearchField | `Ca1A` | Search field |
| Segmented slider (Beta) | SegmentedSlider | `Ca1Q` | Segmented slider (Beta) |
| Select | Select | `Ca1E` | Select |
| Shared parts: Input / Label · Input / Hint · Input / Field | InputLabel · InputHint · InputField | `CaF` · `CaK` · `CaO` | Shared parts |
| Sheet header | SheetHeader | `Ca10` | Sheet header |
| Side navigation item | SideNavigationItem | `Ca1X` | Side navigation item |
| Slider (Beta) | Slider | `Ca1L` | Slider (Beta) |
| ↳ Knob (four Figma knobs, one `state`) · _valueLabel | Knob · ValueLabel | `Ca1K` · `Ca1I` | Slider (Beta) |
| Snackbar | Snackbar | `CaY` | Snackbar |
| Star rating | StarRating | `CaW` | Star rating |
| Stepper | Stepper | `CaH` | Stepper |
| Stepper field | StepperField | `Ca1H` | Stepper field |
| Switch | Switch | `Ca4` | Switch |
| System banner | SystemBanner | `Ca18` | System banner |
| Tabs | Tabs | `Ca1Y` | Tabs |
| Tag | Tag | `CaE` | Tag |
| Text area | TextArea | `Ca1J` | Text area |
| Text field | TextField | `Ca13` | Text field |
| Tile | Tile | `Ca1V` | Tile |
| Tooltip | Tooltip | `CaT` | Tooltip |

## What Paper cannot hold, and how the components handle it

- **Border widths.** Paper drops a border whose width is a `var()`. Every border is a literal 1, 1.7 or 2 px equal to its `Border/Width/*` token, with a comment naming the token; the colour is always a token.
- **Shadows and gradients** have no Paper token type. `Shadow/*` values are copied from `tokens/tokens.json`.
- **Motion and gestures** (spinners, indeterminate bars, drag, swipe, sliders, collapse on scroll) are drawn as their still frame. Values a designer would change by dragging are props (`progress`, `value`).
- **Reserved prop names.** Figma's *Style* and *Class* are `badgeStyle` / `bannerStyle` / `menuClass` / `stateClass` in code, labelled *Style* and *Class* in the props panel.
- **Fixed sizes** the spec gives with no token (375 widths, 256 fixed button, menu heights) are literal numbers.

## Known gaps

- **Button on a dark or status fill.** Button has no on-fill colour option, so the buttons inside Tooltip, Snackbar, Banner, System banner and the File drop are drawn in those components with Button's own sizes, radius and type, not as Button instances.
- **Notification badge inside Tabs and Bottom navigation** is drawn locally; it can be swapped for `NotificationBadge` (`CaQ`).
- **Android switch inside List item: control and Tile** draws a fainter track than Figma's.
- **Consumer-only values** are left out on purpose (Avatar's *Consumer* artwork, the Consumer trip copy on Tabs).
