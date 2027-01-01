> Current revision: see the final **Codex image-generation revision** / **Codex built-in image_gen final prompt set** section. Earlier paragraphs record superseded draft compositions and are retained as design history.

# Brasswing Skies 1.1.0 design notes

## Direction

A collectible miniature airfield diorama: brushed brass, stitched leather and
glossy enamel rivets. A confident raccoon aviator (goggles, shearling flight
jacket, cream scarf) and a small rounded brass-and-enamel maintenance drone with
a tiny propeller stand on a riveted brass ledge and look at each other. The
lower edge shows a close-up miniature tarmac with tiny glowing runway edge
lights and brass lamp posts, and layered cirrus clouds fill the warm sky. Light
is golden-hour daylight; dark is a lantern-lit charcoal night with warm lamp and
runway glow. The old railing that cut through the centre is gone: the centre is
open sky.

The original raccoon aviator, leather jacket, goggles, scarf and brass harbour
identity are preserved. The palette, terminal ANSI colours, materials,
`homeIdentity` (custom `BRASSWING`) and
`homePresentation` preferences from 1.0.3 are unchanged. `minAppVersion` keeps
the existing `3.0.0` value.

## Home artwork contract

- Whole scene in `home.wallpaper`; `home.artwork` is `null` and
  `homeIdentity.artwork` is `hidden` — no duplicate cutout of the same pair.
- `launch.artwork` reuses the mode scene with the same compact/regular choice;
  `empty.artwork` reuses the square `action-session-create` illustration.
- Independent compositions, not a hard crop of a wide image:
  - compact (phone): 756×1344 portrait. The complete raccoon + drone pair
    (both faces, propeller and brass ledge) sits as a small scene inside the
    right outer strip (about x 69–92%, y 28–44%) with margin from the right
    edge and a gap from long titles; the left 68% from top to bottom is a calm
    sky reading channel for list text and the bottom input; foreground tarmac
    with runway lights sits only along the bottom corners/edge with the bottom
    middle calm.
  - regular (tablet/wide): 1152×864 landscape. The complete pair sits in the
    upper-left column (about x 12–37%, y 24–52%) below a reserved calm top 13%
    for the custom `BRASSWING` heading, before the tablet cards start; the
    centre and right are open cirrus sky, with brass structure framing the left
    edge and tarmac lights along the bottom corners.
- Readability: only a light top wash from the variant background colour
  (`#F7EFE2` light peak 0.30, `#181311` dark peak 0.34; compact 0.36/0.40)
  fading to zero by about 32% height. Wallpaper opacity is 0.94/0.96 — the
  brass, leather and enamel material is not globally faded. The gallery preview
  is pure artwork, no UI or text.

## 19 functional glyphs (all distinct, template render)

`chrome.back` (left arrow), `chrome.send` (paper plane, up-right),
`chrome.attach` (paperclip with rivet dots), `chrome.create` (riveted frame
plus), `chrome.scan` (viewfinder), `chrome.settings` (brass gear),
`chrome.parameters` (three sliders), `chrome.conversation` (speech bubble),
`home.arrow` (up-right), `chrome.search` (magnifier), `chrome.close` (cross in
dashed ring), `home.bots` (drone face with propeller), `home.bot-manage` (drone
+ gear and wrench badge), `home.sessions` (flight-log rows),
`home.terminal`, `home.computer`, `home.project` (folder with rivet),
`home.disclosure` (down chevron), `home.attention` (bell).
Directions: `chrome.back=left`, `chrome.send=up-right`, `home.arrow=up-right`,
`home.disclosure=down`.

## 4 independent Home action illustrations

| Slot | Asset | compact / regular | Story |
| --- | --- | --- | --- |
| `home.reply.artwork` | `action-reply` 480×192 | 120×48 / 160×64 | drone radios a speech-bubble message to the listening aviator |
| `home.bots.artwork` | `action-bots` 256×256 | 56×56 / 64×64 | aviator and drone face each other on a brass badge |
| `home.bot-manage.artwork` | `action-bot-manage` 256×256 | 48×48 / 56×56 | wrench and gear service the drone |
| `home.session-create.artwork` | `action-session-create` 256×256 | 52×52 / 60×60 | paper plane climbs out of a riveted new-frame with a plus |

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

Pale sunset sky and charcoal night retain subtle cloud depth and miniature brass runway lamps only at outer bottom corners. The projecting character balcony and bright central runway were removed from compact because scrolling arrows reached the raccoon and final rows crossed runway highlights. Regular aviator-drone scene remains byte-for-byte unchanged.

### Four independent action stories

Raccoon receives a drone radio message / three different maintenance drones assemble / raccoon repairs a drone bolt / drone takes off over a flight map.


## Immersive portrait draft 1.1.1 — January 2027

Large raccoon aviator and maintenance drone jointly repairing an enamel wing hinge; continuous lower wing ribs, repair companion, toolbox and cable within a cloud harbor. Two dedicated portrait day/night images created with built-in OpenAI image_gen from original theme vocabulary. Generated PNGs retained outside package under theme-previews/immersive28/f/source. Local image processing only resizes and encodes the generated pictures. Replaces the compact scene assets, without importing the rejected small transparent hero layer. Phone wallpaper opacity is 1. Existing regular/Pad artwork, 19 icon mappings and four action illustrations retained.

DRAFT ONLY: actual live website screenshots expose text/face and list/background interference. This does not pass visual release acceptance. Current fixed wallpaper and transparent Home content do not protect arbitrary titles or scrolling rows. No App/CLI/website modifications, fake control relocation or publication. Long title samples are labeled browser text fixtures; native rendering and keyboard/voice/input states remain unverified. Gallery preview is the prior published preview pending art/layout acceptance.


## Background-only readability revision — final local candidate

Supersedes the layout-waiting draft above. User selected unchanged existing Home layout with full-size immersive background. Built-in image_gen edited local material values: bright matte/soft-shadow day areas, colored low-key night highlights. Character scale, expressions, shared action and continuous bottom depth retained. No App/CLI/website changes or new foreground overlay. Dedicated image_gen 50/50 light-left/dark-right cover now replaces old gallery artwork, resized to1024x640. Source originals preserved outside package.

Current website evidence: ui-revision/<id>/ under theme-previews/immersive28/f; default, long EN/ZH text-only browser fixtures and real mid/end scroll for both layouts/modes. Text may cross characters intentionally; no fake layout reservation. Native App and keyboard/input/voice remain unverified. 19 icons/four actions/Pad untouched. CLI validation does not prove every image-overlaid contrast ratio. Lead visual review still required before integration/publication.
