# Lucky Little Lamb — 1.1.0

This update replaces the adult papercut ram with an original plush baby lamb,
uses an English display name and description, and changes the subdued paper/ink
palette to scarlet, milk white, golden yellow and crimson. The stable theme ID
remains sanyang-kaitai so existing users can update the same theme.

## Visual and responsive design

- Light: milk-white reading planes and scarlet controls, with saturated red
  lanterns confined to the wallpaper edges.
- Dark: crimson backgrounds and raised ruby planes, cream text and gold actions.
- Hero: one fully opaque mascot; no character is baked into either wallpaper.
  The compact 2:1 transparent banner gives the selected-session text and recent
  list their own space. Regular uses a complete square mascot.
- The standard Home header and explicit compact/regular entries provide a
  shared fallback. Modern composition profiles separate Classic, Editorial,
  Stage/default and desktop placement. The Classic/Editorial phone mascot is
  offset left of the reply/create action illustrations.
- Existing hidden Home name/logo choices are retained. No visible Chinese text
  or lettering is embedded in the artwork.
- Composer background and overhang remain null in both modes and both sizes.
  No outset is specified. There is no additional artwork inside the input,
  around its keyboard controls or beneath dictation.
- No ambient animation is declared. The theme is static under reduced motion.

## Custom functional glyphs

All nineteen entries reference distinct bundled PNG alpha masks. They are
template-tinted so the same shapes take the light and dark semantic colors.
They were visually inspected at 18, 24 and 40 pixels. Settings is a gear;
parameters is a slider bank. Conversation is one speech bubble; sessions is
a stacked bubble. Create is a plus; close is a cross. The robot-management
glyph adds adjustment marks to the robot silhouette.

| Slot | Asset | Rendering |
| --- | --- | --- |
| chrome.back | assets/icon-chrome-back.png | template |
| chrome.send | assets/icon-chrome-send.png | template |
| chrome.attach | assets/icon-chrome-attach.png | template |
| chrome.create | assets/icon-chrome-create.png | template |
| chrome.scan | assets/icon-chrome-scan.png | template |
| chrome.settings | assets/icon-chrome-settings.png | template |
| chrome.parameters | assets/icon-chrome-parameters.png | template |
| chrome.conversation | assets/icon-chrome-conversation.png | template |
| home.arrow | assets/icon-home-arrow.png | template |
| chrome.search | assets/icon-chrome-search.png | template |
| chrome.close | assets/icon-chrome-close.png | template |
| home.bots | assets/icon-home-bots.png | template |
| home.bot-manage | assets/icon-home-bot-manage.png | template |
| home.sessions | assets/icon-home-sessions.png | template |
| home.terminal | assets/icon-home-terminal.png | template |
| home.computer | assets/icon-home-computer.png | template |
| home.project | assets/icon-home-project.png | template |
| home.disclosure | assets/icon-home-disclosure.png | template |
| home.attention | assets/icon-home-attention.png | template |

Directions match the drawn pixels: chrome.back is left; chrome.send and
home.arrow are up-right; home.disclosure is right.

## Independent Home action artwork

| Slot | Picture | Compact | Regular |
| --- | --- | --- | --- |
| home.bots.artwork | Two lamb teammates | 56 x 56 | 64 x 64 |
| home.reply.artwork | Lamb with envelope and paper bird | 56 x 56 | 64 x 64 |
| home.bot-manage.artwork | Lamb with gold gear | 56 x 56 | 64 x 64 |
| home.session-create.artwork | Lamb with blank note and plus | 56 x 56 | 64 x 64 |

All four are distinct full-color transparent assets, contain-fitted at opacity
1 with centered focal points. Both modes use the same opaque subject colors.
These are separate from the nineteen small functional glyphs. The package uses
28 of the 32 allowed assets.

## Compatibility

The complete 19-icon and four-action contract, homeActionSizes and
homeComposition were checked against the App main schema and CLI 2.5.0.
The tagged App v4.0.0 does not consume all the newer fields. On older builds,
unrecognized optional glyphs/actions fall back to the native UI and modern
composition is ignored; those fallbacks are not claimed as custom coverage.
No unreleased version number is invented for minAppVersion. Use a build
supporting the expanded theme contract for the complete visual treatment.

## Verification and honest coverage

- CLI 2.5.0 validate passes with 28 declared assets and no oversize-art warnings.
- Contrast passes: interface opacity floor 94% light / 88% dark; terminal
  88% light / 82% dark. Dark ANSI 0 is intentionally a dark ANSI black and is
  the one ANSI foreground below 4.5:1; no interface pair fails at full opacity.
- Web Home screenshots: Classic and Editorial on phone and tablet, plus Stage
  on phone, each in light and dark (10 combinations). No broken theme images
  or JavaScript page errors were observed. Conversation/terminal previews
  were also inspected. The analytics beacon was refused by the local network;
  it did not affect theme loading or rendering.
- Final Classic/Editorial phone placement was rechecked after separating the
  hero from the action illustrations. Icons were reviewed at actual glyph sizes.
- The generated gallery cover is a purely visual 1024 x 640 light/dark split.
  It contains no simulated UI, title, controls or palette labels.
- Native import/apply and device-state checks could not run: the registered
  simulator observation tool returned HTTP 403. No credential workaround was
  attempted. Keyboard, parameter panels, voice, long drafts/titles, missing-art
  fallback, low-opacity interactions and native desktop are NOT claimed tested.
  The current website tablet mock is not desktop or native iPad evidence.
- Desktop has an authored composition profile but was not visually verified on
  a native desktop build. Stage is not claimed on native tablet.

Only this theme's source directory is committed. Packed downloads, screenshots
and QA scripts remain outside the source tree.
