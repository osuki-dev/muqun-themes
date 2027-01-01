> Current revision: see the final **Codex image-generation revision** / **Codex built-in image_gen final prompt set** section. Earlier paragraphs record superseded draft compositions and are retained as design history.

# Reef Reverie 1.1.0 design notes

## Direction

A collectible soft-vinyl and translucent water-glass reef diorama. A coral-orange
octopus offers a pearly scallop shell to a turquoise glass-finned fish that turns
back to look at it. Sculpted coral shelves, contact shadows, rim highlights and
caustic light sit along the bottom edge; the upper water stays calm for interface
text. The dark variant moves the same scene into deep teal night water with local
bioluminescence on the octopus suction cups, coral tips, plankton and pearl shell.

The original coral octopus, turquoise fish and pearl shell are preserved as the
recognisable subjects. The palette, terminal ANSI colours, materials and
homePresentation preferences from 1.0.6 are unchanged.

## Home artwork contract

- The full scene lives in `home.wallpaper`; the scene already contains the
  character group, so `home.artwork` is `null` in both modes and
  `homeIdentity.artwork` is `hidden`. No second cutout of the same group is drawn.
- `launch.artwork` reuses the same mode scene with the same compact/regular
  resolution. `empty.artwork` reuses the square `action-session-create`
  illustration.
- Phone and tablet use independent compositions, not a hard crop of a wide image:
  - compact (phone): `scene-light-compact` / `scene-dark-compact`, portrait
    756×1344. The complete octopus, scallop shell and fish interaction is
    compressed into a small scene along the right outer edge (about x 61–98%,
    y 23–40%); the left 61% from top to bottom, the center and the lower-middle
    are a calm low-detail water channel for list text and the bottom input;
    sharp foreground coral with contact shadows and rim highlights sits only in
    the bottom-right corner; the bottom-left corner keeps depth as a soft-focus
    dark reef rock silhouette tucked at the far-left edge, with smooth calm sand
    and water across the bottom-left and bottom-middle so the ordinal/number
    column and last list rows stay over a continuous quiet channel.
  - regular (tablet/wide): `scene-light` / `scene-dark`, landscape 1152×864.
    The complete interaction group sits in the upper-left water area (about
    x 8–40%, y 22–42%), inside the tablet's left column above the action cards,
    with the top 14% left calm for a heading/brand when the reader shows a
    custom Home name. The center and right remain calm open water; coral frames
    the left edge and bottom corners as side borders rather than burying the
    characters at the bottom.
- Readability: both scenes carry only a light top wash in the variant background
  colour (`#E9F4EC` light, `#081510` dark, 0.26–0.36 peak fading to zero by
  about 30% height) so the top controls and headings stay calm. Wallpaper
  opacity is 0.94 light / 0.96 dark in both compact and regular — the 3D
  soft-vinyl and glass material is not globally faded. The gallery preview is
  pure artwork, no UI or text.

## 19 functional glyphs (all distinct, template render)

| Slot | Asset | Direction | Function |
| --- | --- | --- | --- |
| `chrome.back` | `icon-back` | left | back arrow with water trail |
| `chrome.send` | `icon-send` | up-right | folded shell-plane send |
| `chrome.attach` | `icon-attach` | - | paperclip |
| `chrome.create` | `icon-create` | - | dashed bubble with plus |
| `chrome.scan` | `icon-scan` | - | rounded scan frame and bead line |
| `chrome.settings` | `icon-settings` | - | toothed gear |
| `chrome.parameters` | `icon-parameters` | - | three independent sliders |
| `chrome.conversation` | `icon-conversation` | - | reply speech bubble with two lines |
| `home.arrow` | `icon-arrow` | up-right | diagonal navigation arrow |
| `chrome.search` | `icon-search` | - | magnifier with bubble highlight |
| `chrome.close` | `icon-close` | - | close cross |
| `home.bots` | `icon-bots` | - | companion jelly face with bubble antenna |
| `home.bot-manage` | `icon-bot-manage` | - | companion plus separate gear badge |
| `home.sessions` | `icon-sessions` | - | three list rows with bullets |
| `home.terminal` | `icon-terminal` | - | terminal window with prompt and cursor |
| `home.computer` | `icon-computer` | - | monitor with stand |
| `home.project` | `icon-project` | - | folder with tab |
| `home.disclosure` | `icon-disclosure` | down | chevron for expand/collapse |
| `home.attention` | `icon-attention` | - | bell with bubble clapper |

`home.bot-manage`, `home.sessions` and `home.disclosure` have their own glyphs;
none is an alias of `home.bots`, `chrome.conversation` or `home.arrow`.

## 4 independent Home action illustrations

Each is a separate composition with complete characters, not a crop of the Home
scene or a functional icon.

| Slot | Asset | Pixels | compact / regular | Story |
| --- | --- | --- | --- | --- |
| `home.reply.artwork` | `action-reply` | 480×192 | 120×48 / 160×64 | fish replies with a glass bubble message while the octopus listens and waves (chat action, not the wallpaper shell handoff); its own dark-teal plate rim and white inner line separate the functional button from the decorative scene |
| `home.bots.artwork` | `action-bots` | 256×256 | 56×56 / 64×64 | the two companions face each other inside a glass bubble, gesturing |
| `home.bot-manage.artwork` | `action-bot-manage` | 256×256 | 48×48 / 56×56 | octopus arm tunes a coral-and-gear control dial |
| `home.session-create.artwork` | `action-session-create` | 256×256 | 52×52 / 60×60 | fish swims through a fresh bubble ring toward open water |

## Limits and older apps

- 28/32 assets: four scenes, 19 glyphs, four action illustrations, one preview.
- `minAppVersion` keeps the existing `3.0.0` value from 1.0.6; no newer App
  version is guessed or claimed. `homeActionSizes`, the four action slots, the
  additional icon names and `iconDirections` follow the current App schema
  (4.0.0 line); an older App that predates them ignores unknown names, keeps
  built-in icons or draws no action artwork, and uses system icons where arrow
  rotation is required. Current-schema validation is not a statement about any
  released App tag.
- `effects.ambient` is `none`; no animation is declared.
- `home.composer.background` and `home.composer.decoration` stay unset; the composer
  keeps its solid surface in both modes.
- Web preview screenshots are not native App evidence. Native keyboard, voice,
  attachment/send and parameter-panel states remain unverified in this stage.

## Codex image-generation revision (2027-01-01)

The four Home actions are now independent original 3D illustrations generated
with Codex's built-in `image_gen` tool. No CLI image API, external reference
upload, programmatic scene substitute or main-scene crop was used for this
revision. Generated alpha is preserved; image processing is limited to size and
format conversion. The 19 existing functional template glyphs remain unchanged.
All referenced files exist locally; no fallback is counted as customization.

The compact wallpaper now separates atmospheric material depth from complete
characters/architectural models. Those complete subjects remain in the regular
scene and independent actions. A fixed Home wallpaper sits behind scrolling
content: a character clear of the first-screen title can still intersect later
rows or disclosure arrows. Consequently the compact center is a deliberately
quiet reading surface; corner materials retain dimensional lighting without a
global opacity reduction. This is an explicit phone composition tradeoff, not a
claim that the App reserves a character-safe region.

Current website preview review covers Classic/Editorial, phone/tablet and both
modes; long EN/ZH title and multiline draft fixtures are browser DOM edits.
Scroll-middle/end captures record actual scrollTop and scroll range. The live
preview now renders a Pad Home composer; its multiline fixture was checked.
This is not native App coverage. Native import/apply, keyboard, voice-to-text,
parameters, attachment interactions, reduced motion, low-opacity overrides,
missing-asset behavior and desktop layouts remain unverified. The existing
minAppVersion choices are retained; no released-App compatibility is inferred.

All three are still unpublished 1.1.0 revisions. No PR, push, merge or deployment
is part of this Codex revision.

### Final composition

A turquoise water channel with coral material at the bottom corners replaces the fixed right-side character ledge; night keeps dark water and restrained bioluminescence. Long Chinese titles had crossed the fish face, and lower text crossed bright coral. Regular octopus-shell-fish interaction remains byte-for-byte unchanged.

### Four independent action stories

Fish blows a glass speech bubble to the listening octopus / octopus and two fish study glass coral / octopus turns a glass gear with a wrench / fish enters a newly opened bubble ring.


## Immersive portrait draft 1.1.1 — January 2027

Large delighted soft-vinyl octopus offering a pearl shell to a water-glass fish; continuous coral, reef shelf, receding rock arch and small sea companions across the lower third. Two dedicated portrait day/night images created with built-in OpenAI image_gen from original theme vocabulary. Generated PNGs retained outside package under theme-previews/immersive28/f/source. Local image processing only resizes and encodes the generated pictures. Replaces the compact scene assets, without importing the rejected small transparent hero layer. Phone wallpaper opacity is 1. Existing regular/Pad artwork, 19 icon mappings and four action illustrations retained.

DRAFT ONLY: actual live website screenshots expose text/face and list/background interference. This does not pass visual release acceptance. Current fixed wallpaper and transparent Home content do not protect arbitrary titles or scrolling rows. No App/CLI/website modifications, fake control relocation or publication. Long title samples are labeled browser text fixtures; native rendering and keyboard/voice/input states remain unverified. Gallery preview is the prior published preview pending art/layout acceptance.


## Background-only readability revision — final local candidate

Supersedes the layout-waiting draft above. User selected unchanged existing Home layout with full-size immersive background. Built-in image_gen edited local material values: bright matte/soft-shadow day areas, colored low-key night highlights. Character scale, expressions, shared action and continuous bottom depth retained. No App/CLI/website changes or new foreground overlay. Dedicated image_gen 50/50 light-left/dark-right cover now replaces old gallery artwork, resized to1024x640. Source originals preserved outside package.

Current website evidence: ui-revision/<id>/ under theme-previews/immersive28/f; default, long EN/ZH text-only browser fixtures and real mid/end scroll for both layouts/modes. Text may cross characters intentionally; no fake layout reservation. Native App and keyboard/input/voice remain unverified. 19 icons/four actions/Pad untouched. CLI validation does not prove every image-overlaid contrast ratio. Lead visual review still required before integration/publication.
