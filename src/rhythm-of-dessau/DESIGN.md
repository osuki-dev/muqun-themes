> Current revision: see the final **Codex image-generation revision** / **Codex built-in image_gen final prompt set** section. Earlier paragraphs record superseded draft compositions and are retained as design history.

# Rhythm of Dessau 1.1.0 design notes

## Direction

An abstract Bauhaus architectural maquette made of warm white paper card,
frosted glass and matte plaster: a steel-tube window grid and cantilevered
blocks cast real crisp shadows, a frosted window carries a subtle warm inner
glow, stepped paper terraces sit in the bottom corners with one glossy vermilion
ball, and a small signal-yellow accent appears on the model. Light is an
off-white paper studio; dark is a charcoal graphite studio with glowing windows.
No characters or people are added. The concrete-white / graphite / vermilion /
signal-yellow palette, terminal ANSI colours, materials, `homeIdentity` and
`homePresentation` (cover header, toolbar background off) from 1.0.10 are
unchanged. No `minAppVersion` was set before and none is claimed now.

## Home artwork contract

- Whole scene in `home.wallpaper`; `home.artwork` is `null` and
  `homeIdentity.artwork` is `hidden` — no duplicate cutout.
- `launch.artwork` reuses the mode scene with the same compact/regular choice;
  `empty.artwork` reuses the square `action-session-create` illustration.
- Independent compositions:
  - compact (phone): 756×1344 portrait. The main model sits as a small scene
    in the right outer strip lower down (about x 64–93%, y 50–64%), below the
    long-title zone and the Editorial reply/bots action positions, above the
    bottom-right terraces, and clear of the list text column; the left 63% and
    upper-right are calm off-white/charcoal paper for list text and the bottom
    input; stepped paper terraces and the single vermilion ball sit only in the
    bottom-left and bottom-right corners, with a calm bottom middle.
  - regular (tablet/wide): 1152×864 landscape. The complete model sits in the
    left column lower down (about x 12–35%, y 33–53%), leaving the top 28% calm
    so the large Muqun wordmark (or a custom heading) does not cover the steel
    frame, while staying completely above the Create card; the centre and right are calm
    paper backdrop; stepped terraces and the vermilion ball sit in the bottom
    corners.
- Readability: only a light top wash from the variant background (`#F0EEE8`
  light peak 0.28, `#181918` dark peak 0.32; compact 0.32/0.36) fading to zero
  by about 32% height. Wallpaper opacity 0.96 both modes. Gallery preview is
  pure artwork, no UI or text.

## 19 functional glyphs (all distinct, template render)

Geometric Bauhaus glyphs: `chrome.back` (left arrow), `chrome.send` (plane,
up-right), `chrome.attach` (paperclip), `chrome.create` (boxed plus),
`chrome.scan` (framed target), `chrome.settings` (radial gear),
`chrome.parameters` (three boxed sliders), `chrome.conversation` (rectangular
speech bubble), `home.arrow` (up-right), `chrome.search` (magnifier),
`chrome.close` (plain X), `home.bots` (companion block with antenna and eyes),
`home.bot-manage` (block + gear badge), `home.sessions` (stepped list rows),
`home.terminal`, `home.computer`, `home.project` (folder), `home.disclosure`
(down chevron), `home.attention` (warning triangle).
Directions: `chrome.back=left`, `chrome.send=up-right`, `home.arrow=up-right`,
`home.disclosure=down`.

## 4 independent Home action illustrations

| Slot | Asset | compact / regular | Story |
| --- | --- | --- | --- |
| `home.reply.artwork` | `action-reply` 480×192 | 120×48 / 160×64 | paper speech bubble and glass window panel exchange a message with an envelope |
| `home.bots.artwork` | `action-bots` 256×256 | 56×56 / 64×64 | two geometric companions face each other inside a steel ring |
| `home.bot-manage.artwork` | `action-bot-manage` 256×256 | 48×48 / 56×56 | calipers and a gear measure a cantilevered block |
| `home.session-create.artwork` | `action-session-create` 256×256 | 52×52 / 60×60 | new stepped block rises with a plus and the vermilion ball |

## Limits

- 28/32 assets. `effects.ambient` is `none`. Composer background/decoration stay
  unset.
- `homeActionSizes`, the four action slots, additional icon names and
  `iconDirections` follow the current App schema (4.0.0 line); older Apps that
  predate them ignore unknown names and keep built-in icons or draw no action
  art. Current-schema validation is not a statement about any released tag.
- Web preview screenshots are not native App evidence; native keyboard, voice,
  attachment/send and parameter states remain unverified.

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

Ivory paper steps and a tiny vermilion ball stay at the extreme lower edges; night uses graphite paper and restrained inner edge light. The fixed middle-right model was removed because the create control and disclosure arrows crossed its roof. Regular architecture remains byte-for-byte unchanged.

### Four independent action stories

Paper speech-bubble exchange / connected abstract modules / adjustment wheel and wrench / new glass module joining a maquette.


## Immersive portrait draft 1.1.1 — January 2027

Original adult woman designer and a personable cubic workshop helper jointly placing a frosted wall panel; continuous stepped model architecture, second tool carrier and vermilion sphere. This supersedes the former character-free phone concept. Two dedicated portrait day/night images created with built-in OpenAI image_gen from original theme vocabulary. Generated PNGs retained outside package under theme-previews/immersive28/f/source. Local image processing only resizes and encodes the generated pictures. Replaces the compact scene assets, without importing the rejected small transparent hero layer. Phone wallpaper opacity is 1. Existing regular/Pad artwork, 19 icon mappings and four action illustrations retained.

DRAFT ONLY: actual live website screenshots expose text/face and list/background interference. This does not pass visual release acceptance. Current fixed wallpaper and transparent Home content do not protect arbitrary titles or scrolling rows. No App/CLI/website modifications, fake control relocation or publication. Long title samples are labeled browser text fixtures; native rendering and keyboard/voice/input states remain unverified. Gallery preview is the prior published preview pending art/layout acceptance.


## Background-only readability revision — final local candidate

Supersedes the layout-waiting draft above. User selected unchanged existing Home layout with full-size immersive background. Built-in image_gen edited local material values: bright matte/soft-shadow day areas, colored low-key night highlights. Character scale, expressions, shared action and continuous bottom depth retained. No App/CLI/website changes or new foreground overlay. Dedicated image_gen 50/50 light-left/dark-right cover now replaces old gallery artwork, resized to1024x640. Source originals preserved outside package.

Current website evidence: ui-revision/<id>/ under theme-previews/immersive28/f; default, long EN/ZH text-only browser fixtures and real mid/end scroll for both layouts/modes. Text may cross characters intentionally; no fake layout reservation. Native App and keyboard/input/voice remain unverified. 19 icons/four actions/Pad untouched. CLI validation does not prove every image-overlaid contrast ratio. Lead visual review still required before integration/publication.


### Light toolbar crown highlight

Built-in image_gen localized pale golden-caramel sunlight and softer strand detail in the upper-right crown of the light compact portrait, improving the existing dark search/settings glyph outlines. Same scene, character size and action; dark asset, cover, Pad and all icons/actions unchanged. Current website Classic/Editorial light default and long EN/ZH text-only fixtures inspected under theme-previews/immersive28/f/ui-toolbar. No control/layout changes; native remains unverified.
