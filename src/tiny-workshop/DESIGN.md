# Tiny Workshop design, version 1.2.1

Direction: a cycle mechanic tuning a coral commuter bicycle while a small repair mecha supports the wheel.

## Home artwork contract

The full scene is authored as `home.wallpaper`, not as a foreground cutout: the scene already contains its single subject, so `home.artwork` is `null` and `homeIdentity.artwork` is `hidden`. No second copy of the subject is overlaid. `launch.artwork` reuses the same scenes per mode. `empty.artwork` reuses the square new-session action illustration.

Because there is no foreground cutout, `homeComposition` is intentionally omitted; responsive composition is controlled by separate compact (phone portrait) and wide regular (tablet/desktop) scene assets and focal points.

- **Phone compact**: the subject is small in the right-hand third with a baked quiet text-safe zone on the left (variant background colour, faded to zero before the subject), so phone text stays readable without washing the subject. tiny-workshop uses a dedicated phone header-band composition instead: a quiet workshop-wall gradient fills the canvas and a soft-feathered crop of the complete repair group sits in the top header band between the CYCLE brand and header icons, above the scope row, bots and every list row, so list titles, numbers and arrows stay on quiet background at full width.
- **Wide regular**: the complete main subject sits in the visible left column between the top-left title area and the launch tiles (approximately 3%-36% width, 27%-54% height for titled themes; the open left column above the launch tiles for untitled spore-protocol and sulfur-and-silence), with the right 55% carrying environment only. A baked quiet gradient with a soft oval protection around the subject keeps the title, section headings and labels readable while leaving the subject at full contrast. The live website tablet layout places opaque Connections/Recent cards on the right (x 0.40-0.98); the subject no longer sits behind them.

| Mode | Width | Asset | Fit | Opacity | Focal point |
| --- | --- | --- | --- | --- | --- |
| light | compact | `home-scene-light-compact.jpg` | cover | 0.95 | 0.88, 0.5 |
| light | regular | `home-scene-light.jpg` | cover | 0.95 | 0.5, 0.5 |
| dark | compact | `home-scene-dark-compact.jpg` | cover | 0.96 | same as light compact |
| dark | regular | `home-scene-dark.jpg` | cover | 0.96 | 0.5, 0.5 |

No `shell.wallpaper`, composer background/overhang or surface patterns are declared in this revision; the native surfaces remain clean and no decorative texture is forced into the composer.

## Icons (19 roles, all declared, template rendering)

| Slot | Asset | Render | Declared direction | Function |
| --- | --- | --- | --- | --- |
| `chrome.back` | `icon-back` | template | left | Header back arrow, drawn pointing left. |
| `chrome.send` | `icon-send` | template | up-right | Composer send paper plane, drawn pointing up-right. |
| `chrome.attach` | `icon-attach` | template | none | Composer attachment paperclip. |
| `chrome.create` | `icon-create` | template | none | Header create-session plus. |
| `chrome.scan` | `icon-scan` | template | none | Gateway QR scanner frame with scan line. |
| `chrome.settings` | `icon-settings` | template | none | Settings cog. |
| `chrome.parameters` | `icon-parameters` | template | none | Task-option sliders, distinct from the settings cog. |
| `chrome.conversation` | `icon-conversation` | template | none | Reply drawer speech bubble with two lines. |
| `home.arrow` | `icon-arrow` | template | up-right | Shared Home navigation arrow, drawn pointing up-right. |
| `chrome.search` | `icon-search` | template | none | Search magnifier. |
| `chrome.close` | `icon-close` | template | none | Close cross. |
| `home.bots` | `icon-bots` | template | none | Companion bot head with the theme's own antenna motif. |
| `home.bot-manage` | `icon-bot-manage` | template | none | Bot head with a maintenance gear badge. |
| `home.sessions` | `icon-sessions` | template | none | Session list rows with bullets. |
| `home.terminal` | `icon-terminal` | template | none | Terminal window with prompt chevron and cursor bar. |
| `home.computer` | `icon-computer` | template | none | Desktop monitor with stand. |
| `home.project` | `icon-project` | template | none | Project folder. |
| `home.disclosure` | `icon-disclosure` | template | down | Expand/collapse chevron, drawn pointing down. |
| `home.attention` | `icon-attention` | template | none | Attention bell. |

All nineteen assets exist as non-empty 128×128 transparent PNGs. `template` is correct for every glyph because each drawing carries its shape in alpha and the theme supplies the colour, so one asset works in light and dark. `chrome.parameters` is a sliders glyph and is independent of `chrome.settings` (cog); neither falls back to the other. `home.bots` carries the theme's small antenna motif while `home.bot-manage` adds a maintenance gear badge.

## Action artwork slots

| Slot | Asset | Artwork pixels | `homeActionSizes` | Role |
| --- | --- | --- | --- | --- |
| `home.reply.artwork` | `action-reply.png` | 480x192 | 120x48 compact / 160x64 regular | Reply story illustration |
| `home.bots.artwork` | `action-bots.png` | 256x256 | 56x56 compact / 64x64 regular | Bots story illustration |
| `home.bot-manage.artwork` | `action-bot-manage.png` | 256x256 | 48x48 compact / 56x56 regular | Bot management story illustration |
| `home.session-create.artwork` | `action-session-create.png` | 256x256 | 52x52 compact / 60x60 regular | New session story illustration |

The four slots use wordless story illustrations rather than functional icon substitutes, with bounds matched to each artwork's aspect ratio (`home.reply.artwork` is 2.5:1; the others are square). `home.bot-manage.artwork` has its own illustration and does not rely on the `home.bots.artwork` fallback.

## Palette and motion

The published light and dark palettes, terminal ANSI colours and solid materials are unchanged. Contrast floors: light interface floor 96%, dark interface floor 93%, shared terminal floor 78%. Ambient motion is explicitly `none`; no animated effect is claimed and no newer effect enum is used.

## Compatibility and older builds

Validated with `@osuki-dev/muqun-theme` 2.5.0 against the Muqun App theme schema on `origin/main` (a624a692). No `minAppVersion` is set and no App 4.0 or native-build support is claimed. Older App builds drop unknown top-level fields (`homeActionSizes`, `effects`) per the app's permissive manifest schema, ignore icon names they do not know and keep their native glyphs, and ignore unknown decoration slots; `iconDirections` without a direction keeps the original glyph in existing slots and uses system icons where rotation is required. Older strict validators may reject fields newer than their release, so the pack should be opened with a current App/CLI build.

## Verification record

- `validate`: valid, 28/32 assets.
- `contrast`: usable in both modes; floors reported above.
- `pack`: round trip ok, 28 assets.
- `check --sources --require-preview`: part of the repository-wide check (100 themes ok).
- Web preview QA: the theme was served with `@osuki-dev/muqun-theme` 2.5.0 `preview` and rendered on the live `muqun.dev/themes/preview` page for Classic and Editorial, phone and tablet, light and dark. After the phone compact header-band change, 20 phone Home screenshots were recaptured and inspected: Classic/Editorial × light/dark first screen, long Chinese title, long English title, list middle and list end. All list titles, numbers and arrows stay on quiet background; the complete repair group (mechanic, coral bicycle, repair mecha holding the wheel) sits in the header band without touching the brand, icons, bots or rows. The capture script waits for every figure image (`complete && naturalWidth > 0`) and retries up to four times; all four combinations loaded on attempt 1. Editorial light avatars (`/theme-preview/bots/*.webp`) were verified loaded; an earlier broken-avatar frame was a transient remote avatar failure, not a theme asset failure (theme blob assets loaded). Tablet Home/Conversation/Terminal and phone Conversation/Terminal screenshots were reused unchanged. The gallery preview was recomposed from the two wide regular scenes and palette.
- Kit check: a local harness loaded the same manifest and assets and rendered all 19 icons at 18 px and 24 px (text, muted and primary tint) plus the four action artworks at their declared compact and regular bounds. All were inspected.
- Native App phone/Pad/desktop screenshots (long drafts, keyboard, parameters panel, voice-to-text, low opacity, reduced motion) were not run because no simulator was available; they are not claimed. The website preview is not a substitute for native QA.
