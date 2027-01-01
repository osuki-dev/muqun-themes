# Mushroom Daybreak

## Art direction and composition

An adult red-haired explorer with green cloak and staff in a giant-mushroom forest, golden daylight and pine-blue moonlight.

Compact retains a small complete traveler in the upper center and open forest air behind scrolling content. Regular gives the traveler real raised stepping stones below the title and above the Create card.

This revision replaces the lower-right phone subject that previously intersected the scrolling list. It does not rely on a permanently empty lower-right pocket. Scene details are authored outside the main reading region; the whole image is not blurred or faded to conceal collisions. Phone subjects are deliberately smaller than tablet/gallery artwork.

## Assets and surfaces

- `scene-light.png` / `scene-dark.png`: separately generated portrait phone Home scenes, at most 1024 pixels on the long edge.
- `env-light.png` / `env-dark.png`: landscape regular scenes. The compact and regular Home artwork are complete scenes; `home.artwork` is null and `homeIdentity.artwork.mode` is hidden, so no duplicated cutout is drawn.
- `preview.png`: retained 1024×640 cover made from this theme's own art, light left/dark right, no App controls or text.
- `empty.png`: retained contained empty-state artwork.
- Four independent `action-*.png` illustrations and nineteen distinct template glyphs are retained unchanged.
- `home.composer.background` and `home.composer.decoration` stay explicitly null in both modes. No outset is declared. The theme adds no ornament inside/over the Home input.
- Existing name/logo choices and existing unshipped version 1.2.0 are preserved. No new minimum App version or compatibility claim is invented.

## 19 icon slots

| Slot | Asset | Render | Function / direction |
| --- | --- | --- | --- |
| `chrome.back` | `icon-back` | `template` | drawn pointing left; iconDirections: left |
| `chrome.send` | `icon-send` | `template` | drawn pointing up-right; iconDirections: up-right |
| `chrome.attach` | `icon-attach` | `template` | paperclip shape |
| `chrome.create` | `icon-create` | `template` | plus shape |
| `chrome.scan` | `icon-scan` | `template` | scan brackets with centre code cell |
| `chrome.settings` | `icon-settings` | `template` | gear with inner ring, distinct from sliders |
| `chrome.parameters` | `icon-parameters` | `template` | three sliders, independent of settings |
| `chrome.conversation` | `icon-conversation` | `template` | single speech bubble with three dots |
| `home.arrow` | `icon-arrow` | `template` | drawn pointing up-right; iconDirections: up-right |
| `chrome.search` | `icon-search` | `template` | magnifier |
| `chrome.close` | `icon-close` | `template` | cross |
| `home.bots` | `icon-bots` | `template` | robot head with antenna |
| `home.bot-manage` | `icon-bot-manage` | `template` | robot head with small gear |
| `home.sessions` | `icon-sessions` | `template` | stacked two-bubble session list glyph |
| `home.terminal` | `icon-terminal` | `template` | prompt chevron and cursor in a rounded frame |
| `home.computer` | `icon-computer` | `template` | monitor on a stand |
| `home.project` | `icon-project` | `template` | folder with tab |
| `home.disclosure` | `icon-disclosure` | `template` | downward chevron; iconDirections: down; app rotates per open state |
| `home.attention` | `icon-attention` | `template` | bell with clapper |

`iconDirections` declares `chrome.back: left`, `chrome.send: up-right`, `home.arrow: up-right` and `home.disclosure: down`, matching the drawn directions. `home.sessions` has its own stacked-bubble glyph and `home.disclosure` has its own chevron; neither reuses `chrome.conversation` or `home.arrow`. Every asset is a real non-empty PNG declared in `assets`; no slot relies on the app's system fallback.

## 4 Home action slots and sizes

| Slot | Asset | Pixels | `homeActionSizes` | Independent complete scene |
| --- | --- | --- | --- | --- |
| `home.bots.artwork` | `action-bots.png` | 256x256 | 52x52 compact / 60x60 regular | small round friendly mushroom spirit creature with glowing amber cap, leaf arms and lantern |
| `home.reply.artwork` | `action-reply.png` | 480x192 | 120x48 compact / 160x64 regular | wide banner: explorer waving to the mushroom spirit along a forest path with drifting leaves |
| `home.bot-manage.artwork` | `action-bot-manage.png` | 256x256 | 48x48 compact / 52x52 regular | full-body explorer kneeling to tend a glowing amber mushroom with a small pruning tool |
| `home.session-create.artwork` | `action-session-create.png` | 256x256 | 48x48 compact / 56x56 regular | wooden staff with glowing lantern charm planted beside a bioluminescent mushroom sprout |

All four slots are declared with real illustrated assets; sizes match the actual artwork aspect ratios. The four images were generated separately for each slot as complete scenes and then chroma-keyed to transparent PNGs with padding; they are not crops of the main illustration, and no circular backdrop is used to hide cut edges.


## Validation and evidence

Fixed CLI 2.5.0 validate, contrast and pack were run for this revision. The final group report records the all-source check, exact commits and package sizes.

Current website evidence is captured through `https://muqun.dev/themes/preview/` with the local CLI 2.5.0 source: Classic and Editorial, phone and tablet, light and dark. Phone captures include Home, Conversation and Terminal; tablet includes Home and Terminal. Additional browser-only fixtures replace the current-session title with long English/Chinese text and scroll the list to middle/end. Those fixtures are not native text-layout tests. The website's tablet layouts share a mock, so they are not independent native layout coverage.

## Limits

No native Muqun App import/apply, keyboard, voice-to-text, attachment, parameters panel, long draft, reduced-motion, low-opacity or missing-image fallback test was run. The bridge is reachable but no usable Muqun App session was available; historical 403 is not the current explanation. No merchant app or pairing was changed. No push, merge or publication was performed by this authoring pass.
