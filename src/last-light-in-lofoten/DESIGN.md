# Last Light in Lofoten — composition notes (1.1.0)

## Roles

| Slot | Asset | Placement |
| --- | --- | --- |
| `home.wallpaper` | `scene-light-*` / `scene-dark-*` | Compact (phone) uses a calm environment backdrop: sky and soft terrain, with the landmark small and distant near the horizon, so list text never crosses a character, hand or key prop. Regular (tablet) uses the wider scene with a soft top-left wash behind the foreground column. |
| `home.artwork` | `hero` (light) / `hero-dark` (dark) | Regular (tablet) only: transparent foreground cutout, contain-fit, complete silhouette, placed in the left column above the action cards. `compact` is explicitly `null` — phones draw no foreground. |
| `empty.artwork` | `hero` | Square contain fit at 0.9 opacity. |
| `launch.artwork` | omitted | Startup reuses the resolved Home foreground. |
| `home.bots.artwork` | `action-bots` | 56×52 dp, 64×60 regular. |
| `home.bot-manage.artwork` | `action-manage` | 48×48 dp. |
| `home.reply.artwork` | `action-reply` | 120×48 dp, 160×64 regular. |
| `home.session-create.artwork` | `action-create` | 52×48 dp, 60×56 regular. |

The wallpaper never contains the foreground subject, so the two layers do not repeat
one figure. `homeComposition` places the regular foreground at the top-left of the Home
viewport (left column, above the action cards, clear of the Connections and Recent
cards). Phones declare no foreground because the measured phone layouts give text,
number and arrow spans from the title down to the last row at every scroll position,
and the app draws composed artwork as an absolute overlay outside the scrolling
content; the compact scene therefore lives in the wallpaper, keeping the reading area
quiet without a fade or blur.

## Icons

Nineteen roles are declared from nineteen template glyphs: `home.bot-manage` is an
adjustment wrench, `home.sessions` is a pair of stacked bubbles, and `home.disclosure`
is a down chevron, so bots, conversation, sessions, manage and the diagonal arrow are
all separate drawings. `chrome.settings` (gear) and `chrome.parameters` (two adjustment
rails) are separate drawings.

## Checks

`validate`, `contrast`, `pack` and `check --sources --require-preview` were run on the
source tree. The muqun.dev theme preview was rendered for Classic and Editorial, phone
and tablet, light and dark, with browser-only long-title and scrolled-list fixtures.
Native app screenshots were not captured in this task.

## Codex narrative action refinement

A burgundy-coated adult explorer with a silver thermos exchanges a coastal chart with a compact survey drone beside a steel beacon. The independent reply slot now uses a complete 160×64 dp
composition (regular 180×72 dp), contain-fit at full opacity, retaining the
existing functional action/accessibility target. Current native code clamps the
Editorial phone slot to 76 dp width and Pad to 160 dp; the image scales proportionally,
so the motif is intentionally simpler at Editorial size. This is verified by
source inspection and current website screenshots, not a native-device claim.

The fixed phone foreground remains disabled: its absence is deliberate, because
scrolling rows can traverse the entire fixed wallpaper. The story now lives in
the dedicated action slot and scrolls with content instead of underneath it.
Approved regular hero, four responsive environment backdrops, 19 distinct
glyphs and the other three independent actions are retained. Composer background
and decoration remain omitted in light/dark compact/regular, with no outset.
No native keyboard, voice, long-draft, desktop, or parameters-panel claim is made.

## Immersive phone draft — not layout-approved

Large adult characters now inhabit the compact background scene with expressive close faces and continuous foreground across the lower 25–35%. Phone hero overlay remains disabled to avoid duplicating the scene. Pad composition and nineteen functional glyphs are unchanged; action mappings/sizes remain intact, with independently illustrated props replacing repeated characters.

The current website and native fixed-wallpaper model cannot reserve text space. Default and scrolled UI can cross characters/hands/key props, and local visual text contrast is not guaranteed by palette validation. This is an artwork/integration draft only, not accepted for publication. No App/CLI/website or DOM/CSS layout modification was made. Native testing is unperformed.

## Final background-only direction

The user explicitly accepts text scrolling across background characters; overlap itself is not a failure. No dedicated hero region or application layout change is required. Local lighting/material edits improve copy readability while preserving large characters and continuous bottom scenery. Supersedes the earlier layout-authorization hold. Browser inspection and native coverage limits are recorded in the delivery report.

Readability review: current browser default/scroll/long EN+ZH captures inspected in both layouts/modes. Main copy separation improved; fine metadata on textured light regions remains a review caveat. Native interaction coverage is untested. Fixed CLI2.5 validate/contrast/pack and full sources check completed; local report is theme-previews/immersive28/a/REPORT.md.

Daylight hair-only fix: Editorial long Chinese title and Classic scroll-end rows14/15 were re-inspected at original screenshot size after soft flaxen hair replaced dark brown planes. Both layouts daylight first/end and EN/ZH fixtures were re-captured (10 shots); dark variant, palette, Pad and all other themes unchanged.
