# Tiny Workshop design — 1.2.1

Phone: a newly generated complete miniature repair scene in the header, integrated into warm plaster and a quiet floor instead of the old pasted photographic crop. Every wheel, head, hand and foot stays above the avatar/title/list flow. Wide: a newly generated coherent workshop moves the complete group below the Cycle title and above the Create card. The former mirrored furniture extension is removed. A small raised repair plinth and contact shadows ground the group.

The phone and regular compositions are deliberately different. Phone readability is not claimed from a palette validator: it was checked in the current website's Classic and Editorial previews with long English/Chinese session titles and list middle/end browser fixtures. Characters are not repeated as a second foreground.

## Manifest contract

- Full scenes use `home.wallpaper`; shared and mode `home.artwork` are null and `homeIdentity.artwork` remains hidden.
- Both modes explicitly select compact and regular assets. `fit`, `opacity` and focal points remain the existing authored values; no opacity reduction or full-image blur was used to conceal a collision.
- `launch.artwork` resolves to the matching width/mode scene. `empty.artwork` retains the existing complete new-session illustration.
- `shell.wallpaper`, `home.composer.background`, `home.composer.decoration`, their outset values and generic composer art remain absent. No new input decoration or native-layout behaviour is introduced.
- Palette, ANSI colours, materials, Home identity preferences, 19 glyphs, four action illustrations and their sizes are retained. Ambient remains `none`; no new release requirement or guessed `minAppVersion` is added.
- The existing unshipped version stays 1.2.1; this is a revision of the same pending release.

## Functional glyphs

| Slot | Asset | Rendering | Source direction |
| --- | --- | --- | --- |
| `chrome.back` | `icon-back` | `template` | left |
| `chrome.send` | `icon-send` | `template` | up-right |
| `chrome.attach` | `icon-attach` | `template` | not directional |
| `chrome.create` | `icon-create` | `template` | not directional |
| `chrome.scan` | `icon-scan` | `template` | not directional |
| `chrome.settings` | `icon-settings` | `template` | not directional |
| `chrome.parameters` | `icon-parameters` | `template` | not directional |
| `chrome.conversation` | `icon-conversation` | `template` | not directional |
| `home.arrow` | `icon-arrow` | `template` | up-right |
| `chrome.search` | `icon-search` | `template` | not directional |
| `chrome.close` | `icon-close` | `template` | not directional |
| `home.bots` | `icon-bots` | `template` | not directional |
| `home.bot-manage` | `icon-bot-manage` | `template` | not directional |
| `home.sessions` | `icon-sessions` | `template` | not directional |
| `home.terminal` | `icon-terminal` | `template` | not directional |
| `home.computer` | `icon-computer` | `template` | not directional |
| `home.project` | `icon-project` | `template` | not directional |
| `home.disclosure` | `icon-disclosure` | `template` | down |
| `home.attention` | `icon-attention` | `template` | not directional |

All 19 references are independent non-null custom assets. Template rendering uses alpha and theme tint. The parameters sliders are separate from the settings cog. Native fallback is not counted as custom artwork.

## Four independent Home illustrations

`home.reply.artwork`, `home.bots.artwork`, `home.bot-manage.artwork` and `home.session-create.artwork` retain four separately authored, non-null story illustrations and the existing `homeActionSizes`. They are not crops of the new wallpaper and are not substituted with functional glyphs.

## Verification and limits

Fixed authoring version: `@osuki-dev/muqun-theme@2.5.0`. Validate, contrast, pack round trip and the repository `check --sources --require-preview` are recorded in the Codex delivery report. Current live website captures cover Classic/Editorial, phone/tablet, light/dark, plus phone long-title and middle/end scroll fixtures. The website tablet mock is identical across the two selected layouts; it does not establish native differences.

Native import/apply, desktop layout, keyboard, multiline Home composer, parameters, voice, attachments, reduced motion and low-opacity states are not tested: discovery reached the bridge in the parent task but no usable Muqun App session was available. Browser DOM fixtures are explicitly not native evidence. No merchant App, pairing or draft state was changed. No push, merge or publication is part of this local revision.


## Immersive28 compact revision (2027-01-01)

This section supersedes the previous environment-only/tiny-header compact direction. Large expressive adult mechanic and cream-orange repair robot collaborate on a coral bicycle. The bottom third includes wheel, repair stand, metal parts, continuous timber bench and tools with material depth.

The character now belongs to the opaque portrait wallpaper at full compact opacity. No separate transparent home.artwork or homeComposition was added. Original regular/Pad art, all nineteen icons, four actions, palette/ANSI and surfaces are preserved. Phone Home and launch use the new portrait scene; no changes to App/website/CLI. Gallery preview displays complete light/dark portrait art on respective palette fields.

The initial fixed-text mock prompted the subsequent local-lighting revision below. Text moving across background people is expected under the latest user decision; assess current readability rather than overlap itself. Contrast CLI checks palette pairs, not arbitrary painted pixels. Do not claim its pass resolves text on artwork. Native input/keyboard/voice/import states remain untested.


## Background readability revision

Latest user decision: characters remain in the background; text crossing a character is expected, and overlap alone is not a rejection. Built-in OpenAI image generation edited local material lighting only: bright diffuse light lifts dark clothing/tires/rocks in light mode; coloured night shadow restrains skin, white fabric, lamps and bright foreground materials in dark mode. Large characters, expressions, interaction and continuous lower scenery are preserved. No App/CLI/site or control-layout changes, no separate hero added. Existing Pad and19+4assets unchanged. Current browser readability review supersedes the earlier overlap-only rejection; native states remain untested.


## Fixed toolbar background refinement

Soft honey light on the upper wooden beam and chestnut highlights on the hair crown separate the dark search/settings glyphs. OpenAI built-in image generation edited the existing compact light illustration only. Character scale, expression, interaction and lower scenery remain unchanged; dark and regular art, icons and controls are unchanged. The gallery preview remains the preceding full-scene composition because this is a small material-lighting refinement.
