## Codex artwork revision — 2027-01-01 (current files)

This section supersedes earlier authoring notes for all four Home scene JPEGs (compact and regular, light and dark). They were newly generated or edited by Codex with OpenAI's built-in image-generation tool from this theme's own original artwork. No third-party or private reference image was supplied. The original theme's licence and ownership remain unchanged. Source PNGs and prompt records are retained in the task workspace; packaged JPEGs are resized/encoded derivatives only, with no procedural repaint, white overlay or mirrored extension added in this revision.

`assets/preview.png` was regenerated with the repository cover renderer from the new regular light/dark scenes, with left-side focal crops. It is a visual art/palette cover, not an App screenshot.

# Tiny Workshop artwork provenance

## Earlier revisions

# Tiny Workshop artwork credits

All rights reserved. Original assets created for Muqun Theme Collection.

Full youthful 2D editorial redraw on 2026-10-11. `assets/home-story.png` is original AI-generated story illustration, and `assets/launch-character.png` is separately generated startup character art. Both used OpenAI built-in image generation with genuine transparent output; deterministic trim, resize and transparent padding only. Full prompts are in PROMPTS.md.

`assets/paper-light.png`, `assets/paper-dark.png`, and edge textures are original geometric artwork authored for this theme. Seven native line glyphs reuse the original Muqun Theme Collection geometric family authored during the 2026 Clockwork Harlequin redraw, under the same ownership and rights. Directions: left back, up send, up-right Home arrow.

`assets/preview.png` is an original gallery composition of the final theme art and UI palette, not a device screenshot. No old machinery, diorama or miniature prop art is retained. No external stock image or third-party brand assets are bundled.

## 2026-10 full-page continuity

Additional environmental wallpaper and corrected full-prop artwork generated with OpenAI imagegen from the existing theme art. Exact prompts are recorded in ENVIRONMENT-PROMPTS.md. Existing subject artwork and published icon/composer provenance are retained.

## 2026-10-15 startup and parameter artwork repair

Pack `tiny-workshop` version `1.1.13`.

Startup artwork was completed from this theme's existing character using built-in OpenAI imagegen edits. The face, hair, upper clothing, pose and props were used as preservation constraints; the missing lower body and feet were supplied. These are original derivative assets under this theme's existing license, with no new external sources. Exact edit prompts and original inputs are recorded in [LAUNCH-COMPLETION-PROMPTS.md](LAUNCH-COMPLETION-PROMPTS.md).

- `assets/launch-full.png`: complete transparent startup figure; separate from the preserved shared Home/empty illustration.

The new full silhouettes, complete feet, clothing and props were inspected in a source contact sheet. One completed startup image is shared by both appearance modes. This is artwork inspection, not a device startup capture.

`assets/icon-parameters.png` is an original transparent geometric glyph exported from a vector drawing for this theme: two adjustment rails with bolt handles. It replaces the generic glyph while keeping the parameters control recognizable at small sizes. Its existing independent `chrome.parameters` declaration and `template` tinting remain; no settings fallback or other icon was changed. Light and dark tinted source previews were inspected.

Home input artwork is unchanged. Resolved mode/width declarations (responsive images replace the entire base image):

| Mode | Width | Background (asset, fit, opacity, focal point, outset) | Overhang |
| --- | --- | --- | --- |
| light | compact | `{"asset":"composer-accent-compact","fit":"contain","opacity":0.34,"focalPoint":{"x":0.5,"y":0},"outset":{"left":0,"right":0,"bottom":0}}` | `{"asset":"composer-overhang","fit":"contain","opacity":0.85,"focalPoint":{"x":1,"y":0}}` |
| light | regular | `{"asset":"composer-accent-regular","fit":"contain","opacity":0.34,"focalPoint":{"x":0.5,"y":0},"outset":{"left":0,"right":0,"bottom":0}}` | `{"asset":"composer-overhang","fit":"contain","opacity":0.85,"focalPoint":{"x":1,"y":0}}` |
| dark | compact | `{"asset":"composer-accent-compact","fit":"contain","opacity":0.42,"focalPoint":{"x":0.5,"y":0},"outset":{"left":0,"right":0,"bottom":0}}` | `{"asset":"composer-overhang","fit":"contain","opacity":0.85,"focalPoint":{"x":1,"y":0}}` |
| dark | regular | `{"asset":"composer-accent-regular","fit":"contain","opacity":0.42,"focalPoint":{"x":0.5,"y":0},"outset":{"left":0,"right":0,"bottom":0}}` | `{"asset":"composer-overhang","fit":"contain","opacity":0.85,"focalPoint":{"x":1,"y":0}}` |

Omitted outset edges resolve to zero. Missing background/overhang paints nothing. Classic and Editorial share these slots. Source integrity, schema/asset validation, contrast and in-memory source packing are checked separately from visual inspection. Native phone/Pad checks in both layouts and modes (long drafts, keyboard, parameters open/closed and voice-to-text) remain unperformed; no theme was imported or auto-applied.

## Complete artwork revision, version 1.2.1

All artwork in this revision was authored for the Muqun Theme Collection and is covered by the theme's existing licence (`Tiny Workshop` LICENSE.md).

- `assets/home-scene-light.jpg` and `assets/home-scene-dark.jpg` (wide regular/desktop) and `assets/home-scene-light-compact.jpg` and `assets/home-scene-dark-compact.jpg` (portrait phone) — original AI-generated illustrations. Generated with the OpenCode built-in image generation tool, model `opencode/gemini-nano-banana-3`. Each dark scene was edited from its light scene as the sole reference image to keep the same subject, pose and composition under evening lighting. The compact portraits and the final wide regular scenes were recomposed from the same theme art; for tiny-workshop and interface-playground the regular scene was scaled down and placed on the final 3:2 canvas with mirrored background extensions, and sulfur-and-silence was scaled and cropped around the traveler. Quiet text-safe zones (and a soft oval subject protection where needed) were composited with ImageMagick from the variant background colour (`#EEF2F4` light, `#16232D` dark), fading to zero on the subject and right side. No third-party artwork or reference images were used. Prompts and transforms are recorded in PROMPTS.md.
- `assets/icon-back.png`, `icon-send.png`, `icon-attach.png`, `icon-create.png`, `icon-scan.png`, `icon-settings.png`, `icon-parameters.png`, `icon-conversation.png`, `icon-arrow.png`, `icon-search.png`, `icon-close.png`, `icon-bots.png`, `icon-bot-manage.png`, `icon-sessions.png`, `icon-terminal.png`, `icon-computer.png`, `icon-project.png`, `icon-disclosure.png`, `icon-attention.png` — original vector glyphs drawn for this theme, rasterised to 128×128 transparent PNG with rsvg-convert. They render as `template` alpha shapes; source directions are recorded in `iconDirections`. No third-party icon set or stock art was used.
- `assets/action-reply.png`, `action-bots.png`, `action-bot-manage.png`, `action-session-create.png` — original vector story illustrations drawn for this theme from the theme palette and rasterised with rsvg-convert. No third-party artwork was used.
- `assets/preview.png` — deterministic 1024×640 gallery cover composed from the theme's two wide regular scenes and palette with ImageMagick; purely visual, no App screen, controls, labels or text. For tiny-workshop the compact phone scene is a quiet workshop-wall gradient with a soft-feathered crop of the accepted repair group placed in the phone header band (between the brand and header icons, above the bots and list), so every list row stays clear; its gallery preview is composed from the two wide regular scenes and the theme palette with ImageMagick.

Earlier revision notes above describe assets that were retired in this revision; their provenance is retained for the record.
