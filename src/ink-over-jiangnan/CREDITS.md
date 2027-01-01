## Codex artwork revision — 2027-01-01 (current files)

This section supersedes earlier authoring notes for the two compact Home scene JPEGs (light and dark). They were newly generated or edited by Codex with OpenAI's built-in image-generation tool from this theme's own original artwork. No third-party or private reference image was supplied. The original theme's licence and ownership remain unchanged. Source PNGs and prompt records are retained in the task workspace; packaged JPEGs are resized/encoded derivatives only, with no procedural repaint, white overlay or mirrored extension added in this revision.

`assets/preview.png` is a lossless PNG conversion of the previous gallery WebP. Decoded pixel difference is zero; the filename, manifest path and byte hash changed, not the displayed cover pixels.

# Ink over Jiangnan artwork provenance

## Earlier revisions

# Ink over Jiangnan

Original AI-generated artwork created for Muqun Theme Collection. All rights reserved. Generation prompts are recorded in PROMPTS.md.

Home hero (`assets/home-hero.png`): original AI-generated artwork created with the built-in image generation tool for Muqun Theme Collection. Jiangnan China, an elegant whitewashed waterside pavilion with black-tile upturned roof beside a round moon gate and tiny lotus pond, one cinnabar hanging lantern. The scene is an imaginative illustration, not a precise location reconstruction. Covered by this theme’s existing license.

## Native adaptation 1.1.4

`assets/icon-create.png`, `assets/icon-scan.png`, `assets/icon-settings.png`, and `assets/icon-arrow.png` are original vector glyphs authored for this theme and rasterized to transparent 128×128 PNG with ImageMagick. Rounded bamboo brush joints and restrained joint marks. No third-party source or reference artwork was used. Covered by the theme’s existing license. Existing illustrations are unchanged. `home.arrow` visibly points up-right; its direction metadata declares that source orientation.

`assets/preview.png` is a deterministic light/dark gallery composition of the existing foreground artwork, final palette and native control glyphs. It is a concept preview, not a device screenshot.

## Contemporary character redraw 1.1.5

The previous miniature scenery and wallpaper assets were retired. `assets/home-scene.png` and `assets/launch-traveler.png` are original built-in image_gen illustrations. Home was generated from an original authored scene brief; independent startup used that original generated Home character as its only identity reference. No third-party visual inputs were used. Both packaged PNGs preserve generated RGBA alpha and are copied without crop, painting or recoloring. Original SVG control glyphs were authored for this theme and rasterized to transparent PNG: back/send/attach/create/scan/settings/arrow. Template tint follows the palette; arrow visibly points up-right and declares that source direction. Artwork and glyphs are covered by the theme’s existing license. The 1024×640 gallery preview is fictional, composed from final assets and palette, not an App screenshot. Full image prompts are in PROMPTS.md.

## 2026-10 full-page continuity

Additional environmental wallpaper and corrected full-prop artwork generated with OpenAI imagegen from the existing theme art. Exact prompts are recorded in ENVIRONMENT-PROMPTS.md. Existing subject artwork and published icon/composer provenance are retained.

## Composer continuity

Sparse transparent theme-specific input ornaments generated with OpenAI imagegen; exact prompt is recorded in ENVIRONMENT-PROMPTS.md. No character duplication, opaque input plate, or enclosing frame.

## 2026-10-15 startup and parameter artwork repair

Pack `ink-over-jiangnan` version `1.1.10`.

`assets/icon-parameters.png` is an original transparent geometric glyph exported from a vector drawing for this theme: two adjustment rails with drop handles. It replaces the generic glyph while keeping the parameters control recognizable at small sizes. Its existing independent `chrome.parameters` declaration and `template` tinting remain; no settings fallback or other icon was changed. Light and dark tinted source previews were inspected.

Home input artwork is unchanged. Resolved mode/width declarations (responsive images replace the entire base image):

| Mode | Width | Background (asset, fit, opacity, focal point, outset) | Overhang |
| --- | --- | --- | --- |
| light | compact | `{"asset":"composer-continuity","fit":"contain","opacity":0.3,"focalPoint":{"x":0.5,"y":0}}` | none |
| light | regular | `{"asset":"composer-continuity","fit":"contain","opacity":0.3,"focalPoint":{"x":0.5,"y":0}}` | none |
| dark | compact | `{"asset":"composer-continuity","fit":"contain","opacity":0.26,"focalPoint":{"x":0.5,"y":0}}` | none |
| dark | regular | `{"asset":"composer-continuity","fit":"contain","opacity":0.26,"focalPoint":{"x":0.5,"y":0}}` | none |

Omitted outset edges resolve to zero. Missing background/overhang paints nothing. Classic and Editorial share these slots. Source integrity, schema/asset validation, contrast and in-memory source packing are checked separately from visual inspection. Native phone/Pad checks in both layouts and modes (long drafts, keyboard, parameters open/closed and voice-to-text) remain unperformed; no theme was imported or auto-applied.

## Complete artwork revision, version 1.2.1

All artwork in this revision was authored for the Muqun Theme Collection and is covered by the theme's existing licence (`Ink over Jiangnan` LICENSE.md).

- `assets/home-scene-light.jpg` and `assets/home-scene-dark.jpg` (wide regular/desktop) and `assets/home-scene-light-compact.jpg` and `assets/home-scene-dark-compact.jpg` (portrait phone) — original AI-generated illustrations. Generated with the OpenCode built-in image generation tool, model `opencode/gemini-nano-banana-3`. Each dark scene was edited from its light scene as the sole reference image to keep the same subject, pose and composition under evening lighting. The compact portraits and the final wide regular scenes were recomposed from the same theme art; for tiny-workshop and interface-playground the regular scene was scaled down and placed on the final 3:2 canvas with mirrored background extensions, and sulfur-and-silence was scaled and cropped around the traveler. Quiet text-safe zones (and a soft oval subject protection where needed) were composited with ImageMagick from the variant background colour (`#F0F5F3` light, `#142421` dark), fading to zero on the subject and right side. No third-party artwork or reference images were used. Prompts and transforms are recorded in PROMPTS.md.
- `assets/icon-back.png`, `icon-send.png`, `icon-attach.png`, `icon-create.png`, `icon-scan.png`, `icon-settings.png`, `icon-parameters.png`, `icon-conversation.png`, `icon-arrow.png`, `icon-search.png`, `icon-close.png`, `icon-bots.png`, `icon-bot-manage.png`, `icon-sessions.png`, `icon-terminal.png`, `icon-computer.png`, `icon-project.png`, `icon-disclosure.png`, `icon-attention.png` — original vector glyphs drawn for this theme, rasterised to 128×128 transparent PNG with rsvg-convert. They render as `template` alpha shapes; source directions are recorded in `iconDirections`. No third-party icon set or stock art was used.
- `assets/action-reply.png`, `action-bots.png`, `action-bot-manage.png`, `action-session-create.png` — original vector story illustrations drawn for this theme from the theme palette and rasterised with rsvg-convert. No third-party artwork was used.
- `assets/preview.png` — deterministic 1024×640 gallery cover composed from the theme's own scene assets and palette by `scripts/generate-preview-covers.py`. Purely visual: no App screen, controls, labels or text.

Earlier revision notes above describe assets that were retired in this revision; their provenance is retained for the record.


## Immersive28 portrait artwork (2027-01-01)

`assets/home-scene-light-compact.jpg` and `assets/home-scene-dark-compact.jpg`: new original images generated directly with OpenAI built-in image generation by a Codex child agent, using only this theme's previously authored regular scene as style/identity reference. Night image is a lighting edit of the new day painting. No third-party/private reference uploaded. ImageMagick only resized/encoded selected originals to <=1024px JPEG95; it did not draw, blur, fade, paint or reconstruct the artwork. `assets/preview.png` is a deterministic browser layout of this theme's own day/night artwork. Original PNGs retained outside source in theme-previews/immersive28/b/originals.


## Background readability revision

Latest user decision: characters remain in the background; text crossing a character is expected, and overlap alone is not a rejection. Built-in OpenAI image generation edited local material lighting only: bright diffuse light lifts dark clothing/tires/rocks in light mode; coloured night shadow restrains skin, white fabric, lamps and bright foreground materials in dark mode. Large characters, expressions, interaction and continuous lower scenery are preserved. No App/CLI/site or control-layout changes, no separate hero added. Existing Pad and19+4assets unchanged. Current browser readability review supersedes the earlier overlap-only rejection; native states remain untested.


## Fixed toolbar background refinement

A pale coral-red sunlit umbrella panel and reduced rib detail separate the dark search/settings glyphs; the umbrella remains red. OpenAI built-in image generation edited the existing compact light illustration only. Character scale, expression, interaction and lower scenery remain unchanged; dark and regular art, icons and controls are unchanged. The gallery preview remains the preceding full-scene composition because this is a small material-lighting refinement.
