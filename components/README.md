# Components

One spec per Orbit component page, Snabbit Expert theme. Source: Figma *Snabbit ODS Components* (`2lfSLV19sIL7wXsUTh2aU9`). `switch.md` is the shape every spec follows: Figma, Properties, Rules, States, Sizes, Tokens, Notes. Each spec is built to `site/components/<name>.html`, which opens with a live demo (`site/components/demos/<name>.html`) above the Figma render of the page's Expert examples.

Status here: Reconciled (written from the Figma component) → Stable (the package ships it). *Orbit status* is what the Figma page says.

| Component | Status | Orbit status | Figma | Spec | What it is |
| --- | --- | --- | --- | --- | --- |
| Artwork | Reconciled | Stable | `46:33202` | `artwork.md` | A 48 × 48 container that holds leading artwork, such as a badge, in list rows when Artwork is set to Custom. Figma titles this page "Artwork container". |
| Avatar | Reconciled | Stable | `213:14585` | `avatar.md` | Represents a person with their initials, a generic person icon or a placeholder artwork. Six sizes from XSmall (24) to XXLarge (116). |
| Banner | Reconciled | Stable | `224:23865` | `banner.md` | An inline message that communicates brand, success, warning or critical status. It has an optional heading and paragraph, badge or icon artwork, and an icon or text button. Low and High hierarchy. |
| Bottom navigation | Reconciled | Stable | `262:64718` | `bottom-navigation.md` | The primary app navigation bar at the bottom of the screen with 3 to 5 tabs. Narrow and Wide display, with any tab selected. |
| Button group | Reconciled | Stable | `213:15259` | `button-group.md` | A row of 2 to 6 Secondary buttons for choosing between related options, with one button shown as the active selection. Pill or Rect shape, Medium or Small size. |
| Button | Reconciled | Stable | `1:11939` | `button.md` | Triggers an action. Pill, Rect, Square, Circle, Timer and Sliding shapes in Primary, Secondary and Tertiary appearances, Medium and Small sizes, with label, icon-only, loading and disabled states. Button dock pins the main action or actions to the bottom of a screen. |
| Card | Reconciled | Stable | `230:23337` | `card.md` | Ready-composed card templates built from Card elements: Isolated or Feed, with artwork trailing, media top, middle or bottom, or an artwork background. Each comes in Enabled and Loading. |
| Check | Reconciled | Stable | `197:6746` | `check.md` | A checkbox for selecting one or more options. Checked, Unchecked, Indeterminate and Preselected, each Enabled or Disabled. |
| Country field | Reconciled | Stable | `143:25294` | `country-field.md` | A phone-number input: a fixed-width dial-code select (+91) beside a number field, with optional label and hint. Four sizes. |
| Dialog | Reconciled | Stable | `238:2814` | `dialog.md` | A centred web modal, 480 wide, with a title, description, optional artwork and up to four actions plus an X dismiss. |
| Divider | Reconciled | Stable | `46:13728` | `divider.md` | A horizontal rule that separates content. Three weights: Cell (between rows), Section and Module. |
| Empty state | Reconciled | Stable | `224:22699` | `empty-state.md` | Fills an area that has nothing to show yet, with artwork, a headline, an optional paragraph and an optional button. Classes: First time use, Progress, Success, Warning, Failure and Custom. |
| Field group | Reconciled | Stable | `143:25105` | `field-group.md` | Up to three fields side by side that share one label and hint, for example a select beside a text field. Four sizes. |
| File drop | Reconciled | Stable | `143:25344` | `file-drop.md` | A dashed drop zone for uploading files, with Enabled, Hover, Processing, Incomplete and Complete states. |
| Grabber - List | Reconciled | Stable | `197:6764` | `grabber-list.md` | A drag handle shown on reorderable list rows. Enabled and Disabled. |
| Hint badge | Reconciled | Stable | `212:13977` | `hint-badge.md` | An 8px status dot that flags new or unread content, in Brand (Accent), Success (Positive), Warning or Critical (Negative). |
| List heading | Reconciled | Stable | `198:6829` | `list-heading.md` | Titles a group of list items, on one or two lines, with an optional button, trailing label or icon button. Includes a Loading skeleton. |
| List item: control | Reconciled | Stable | `202:8230` | `list-item-control.md` | A list row with a trailing control (iOS or Android + web switch, check, radio, grabber or stepper) and optional leading artwork. Enabled and Disabled. |
| List item: core | Reconciled | Stable | `201:7814` | `list-item-core.md` | The base list row: a label, optional paragraph and leading artwork, with a trailing label, chevron, badge or buttons. Compact and Standard sizes, plus a Loading state. |
| Menu item | Reconciled | Stable | `261:65153` | `menu-item.md` | A single row inside a Menu: an option, header, search, paragraph or divider, with optional checkbox, switch, leading and trailing icons and a trailing label. Four sizes. |
| Menu | Reconciled | Stable | `261:68428` | `menu.md` | A popover list of options shown as a List, Grouped list, Profile list or No results, with an optional search field. Four sizes. |
| Message card - Carousel | Reconciled | Stable | `232:25194` | `message-card-carousel.md` | A horizontal row of Message cards for scrolling through promotions, with artwork trailing or on top. |
| Message card | Reconciled | Stable | `232:25055` | `message-card.md` | A promotional card with a heading, optional paragraph, button and dismiss, and artwork trailing or on top. White, Light and Dark styles, plus a Loading state. |
| Modal full screen | Reconciled | Stable | `237:2791` | `modal-full-screen.md` | The header of a full-screen mobile modal with a close button and title, as a stacked sheet or immersive layout, for iOS X, iOS and Android. |
| Modal overlay | Reconciled | Stable | `237:2622` | `modal-overlay.md` | The scrim placed behind modals to dim the page. Dark or Light, for Mobile (375 × 812) and Web (1440 × 1024). |
| Modal sheet | Reconciled | Stable | `237:2682` | `modal-sheet.md` | A bottom sheet for mobile: a sheet header, content and a button dock, with no artwork, artwork on top or artwork trailing. Modal sheet - Large title adds a large-title sheet with a close button, a swappable content slot and an action, floating or docked. |
| Navigation header | Reconciled | Stable | `262:66760` | `navigation-header.md` | The top app bar for iOS and Android with a leading icon or text button, title and actions. Fixed or Floating, Collapsed or Expanded. |
| Notification badge | Reconciled | Stable | `212:13972` | `notification-badge.md` | Shows a count or an icon on top of another element, in Brand (Accent), Success (Positive), Warning or Critical (Negative). Small and Medium sizes. |
| Page controls | Reconciled | Stable | `258:55041` | `page-controls.md` | Dots that show the current page in a carousel or onboarding flow, for 2 to 10 pages, with Enabled, Pressed and Disabled states. |
| Password field | Reconciled | Stable | `131:25348` | `password-field.md` | A text field for passwords with a show / hide toggle. Default or Masked behaviour, three sizes and 12 states. |
| PIN code | Reconciled | Stable | `151:27672` | `pin-code.md` | Square slots for entering a one-time code or PIN. Four slots by default and up to eight, with an optional Secure mode that masks each digit. Four sizes. |
| Progress bar - Determinate | Reconciled | Stable | `214:14551` | `progress-bar-determinate.md` | A horizontal bar that shows known progress, with an optional label. Small, Medium and Large heights. |
| Progress bar - Indeterminate | Reconciled | Stable | `214:14573` | `progress-bar-indeterminate.md` | A horizontal bar for progress of unknown length, with an optional label. Small, Medium and Large heights. |
| Progress bar - Stepped | Reconciled | Stable | `214:14616` | `progress-bar-stepped.md` | A segmented bar that shows progress through a set number of steps, with an optional label. Medium and Large. |
| Progress circle | Reconciled | Stable | `214:14660` | `progress-circle.md` | A circular ring that shows progress, with an optional label outside. Small, Medium, Large and X large. |
| Progress pill - Determinate | Reconciled | Stable | `271:64427` | `progress-pill-determinate.md` | A compact pill-shaped progress indicator, in three configurations (Property 1: Default, Variant2, Variant3). |
| Progress steps | Reconciled | Stable | `217:15195` | `progress-steps.md` | Shows where the user is in a multi-step flow. It is drawn as horizontal numbered steps or as a vertical list of bulleted or numbered steps, with up to eight steps. |
| Radio | Reconciled | Stable | `197:6757` | `radio.md` | Selects exactly one option from a set. Selected or unselected, Enabled or Disabled. |
| Search field | Reconciled | Stable | `126:23243` | `search-field.md` | A text field with a leading search icon for finding content, with optional label and hint. Four sizes and 8 states. |
| Segmented slider (Beta) | Reconciled | Beta | `268:1342` | `segmented-slider.md` | Picks a value on a scale of up to 10 discrete segments by dragging a knob. Hide segments for fewer steps. Enabled and Disabled. |
| Select | Reconciled | Stable | `136:25737` | `select.md` | A field that opens a list of options so the user can choose one, with optional label and hint. Four sizes and 11 states. |
| Shared parts | Reconciled | Utility | `120:22452` | `shared-parts.md` | Private building blocks shared by several components. Input / Label, Input / Hint and Input / Field are nested in every form component (Text field, Select, Search field, Password field, Text area, PIN code, Stepper field, Field group, Country field, Date picker / Web, Time picker / Web / Select). Typography is a documentation helper. |
| Sheet header | Reconciled | Stable | `236:3049` | `sheet-header.md` | The header of a bottom sheet: title, optional description and leading or trailing buttons. Draggable (with grabber) or Fixed, with Default, Defined progress and Indefinite progress states. |
| Side navigation item | Reconciled | Stable | `262:65887` | `side-navigation-item.md` | A row in a side navigation menu with an optional leading icon. Primary, Secondary and Tertiary hierarchy; Unselected, Hover and Selected; Enabled or Disabled. |
| Slider (Beta) | Reconciled | Beta | `269:995` | `slider.md` | Selects a single value (Simple) or a range (Range) by dragging knobs along a track, with optional leading and trailing icons. Enabled and Disabled. |
| Snackbar | Reconciled | Stable | `223:22696` | `snackbar.md` | Brief one-line feedback shown at the bottom of the screen, with an optional leading icon, progress circle or image and an optional Undo button. |
| Star rating | Reconciled | Stable | `213:14854` | `star-rating.md` | Displays a rating out of five stars, with optional leading rating and trailing count labels. Small, Medium and Large. |
| Stepper field | Reconciled | Stable | `140:25385` | `stepper-field.md` | A numeric input field with up and down stepping controls, with optional label and hint. Four sizes and 12 states. |
| Stepper | Reconciled | Stable | `197:6819` | `stepper.md` | Increases or decreases a value with minus and plus buttons around the current value. Enabled and Disabled. |
| Switch | Reconciled | Stable | `197:6731` | `switch.md` | Turns a setting on or off immediately. iOS and Android + web styles, On or Off, Enabled or Disabled. |
| System banner | Reconciled | Stable | `225:24010` | `system-banner.md` | A full-width, high-priority status message on a Brand, Success, Warning or Critical fill, with optional icon and dismiss button. Android, iOS, iOS X and Web. |
| Tabs | Reconciled | Stable | `262:63283` | `tabs.md` | Switches between related views at the same level. Two to seven tabs, Fixed or Intrinsic width, with optional icons and badges, and any tab selected. |
| Tag | Reconciled | Stable | `211:15135` | `tag.md` | Labels, categorises or filters content. Display or Selection behaviour, Primary, Secondary or Tertiary hierarchy, eight colour styles and four sizes, with optional leading and trailing icons. |
| Text area | Reconciled | Stable | `148:26294` | `text-area.md` | A multi-line text input with optional label, hint and character count. Three sizes, Mobile and Web (Web adds a resize handle), and 14 states. |
| Text field | Reconciled | Stable | `121:22359` | `text-field.md` | A single-line text input with optional label and hint. Four sizes and 12 states, from Enabled and Focus to Error, Success, Read only, Disabled and Loading. |
| Tile | Reconciled | Stable | `69:13935` | `tile.md` | A tappable card for an action or a selection, with optional leading artwork or label and a trailing label, badge, chevron, check, radio or switch. Enabled, Disabled, Loading and Focus states. |
| Tooltip | Reconciled | Stable | `223:22584` | `tooltip.md` | A short dark label that explains an element, with the pointer on any side and an optional dismiss button. |

Icons are in `foundations/icons.md`. Tokens are in `tokens/DESIGN_TOKENS.md`.
