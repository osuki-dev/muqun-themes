## Codex artwork revision — 2027-01-01 (current files)

This section supersedes earlier authoring notes for the two compact Home scene JPEGs (light and dark). They were newly generated or edited by Codex with OpenAI's built-in image-generation tool from this theme's own original artwork. No third-party or private reference image was supplied. The original theme's licence and ownership remain unchanged. Source PNGs and prompt records are retained in the task workspace; packaged JPEGs are resized/encoded derivatives only, with no procedural repaint, white overlay or mirrored extension added in this revision.

# Interface Playground artwork provenance

## Earlier revisions

# Asset provenance

All assets in this refreshed package are original and distributed under CC-BY-4.0.

- `assets/home-artwork.png`: generated specifically for this theme with OpenAI built-in image generation on 2026-10-10, commissioned by Muqun Theme Collection; no external reference artwork, third-party logos or source images used. Exact prompt is recorded in `ARTWORK.md`.
- `assets/launch.png`, `assets/empty.png`, seven `assets/icon-*.png`, four wallpaper resources, and six chrome decorations: original deterministic vector drawings authored for Muqun Theme Collection and rasterized with librsvg.
- `assets/preview.png`: original composition using the final package artwork and theme tokens.

Superseded third-party technology marks and previous illustrations are not included.

## Full-page environment revision

New environment illustrations are original fictional artwork generated for Muqun Theme Collection with the OpenAI built-in image generation tool, using this theme artwork as reference. No third-party imagery or marks introduced. License: All rights reserved. See generation prompts and DESIGN-REVIEW.md for review limits.

## Complete artwork revision, version 1.3.1

All artwork in this revision was authored for the Muqun Theme Collection and is covered by the theme's existing licence (`Interface Playground` LICENSE.md).

- `assets/home-scene-light.jpg` and `assets/home-scene-dark.jpg` (wide regular/desktop) and `assets/home-scene-light-compact.jpg` and `assets/home-scene-dark-compact.jpg` (portrait phone) — original AI-generated illustrations. Generated with the OpenCode built-in image generation tool, model `opencode/gemini-nano-banana-3`. Each dark scene was edited from its light scene as the sole reference image to keep the same subject, pose and composition under evening lighting. The compact portraits and the final wide regular scenes were recomposed from the same theme art; for tiny-workshop and interface-playground the regular scene was scaled down and placed on the final 3:2 canvas with mirrored background extensions, and sulfur-and-silence was scaled and cropped around the traveler. Quiet text-safe zones (and a soft oval subject protection where needed) were composited with ImageMagick from the variant background colour (`#F5F0E7` light, `#141A26` dark), fading to zero on the subject and right side. No third-party artwork or reference images were used. Prompts and transforms are recorded in PROMPTS.md.
- `assets/icon-back.png`, `icon-send.png`, `icon-attach.png`, `icon-create.png`, `icon-scan.png`, `icon-settings.png`, `icon-parameters.png`, `icon-conversation.png`, `icon-arrow.png`, `icon-search.png`, `icon-close.png`, `icon-bots.png`, `icon-bot-manage.png`, `icon-sessions.png`, `icon-terminal.png`, `icon-computer.png`, `icon-project.png`, `icon-disclosure.png`, `icon-attention.png` — original vector glyphs drawn for this theme, rasterised to 128×128 transparent PNG with rsvg-convert. They render as `template` alpha shapes; source directions are recorded in `iconDirections`. No third-party icon set or stock art was used.
- `assets/action-reply.png`, `action-bots.png`, `action-bot-manage.png`, `action-session-create.png` — original vector story illustrations drawn for this theme from the theme palette and rasterised with rsvg-convert. No third-party artwork was used.
- `assets/preview.png` — deterministic 1024×640 gallery cover composed from the theme's own scene assets and palette by `scripts/generate-preview-covers.py`. Purely visual: no App screen, controls, labels or text.

Earlier revision notes above describe assets that were retired in this revision; their provenance is retained for the record.


## Immersive28 portrait artwork (2027-01-01)

`assets/home-scene-light-compact.jpg` and `assets/home-scene-dark-compact.jpg`: new original images generated directly with OpenAI built-in image generation by a Codex child agent, using only this theme's previously authored regular scene as style/identity reference. Night image is a lighting edit of the new day painting. No third-party/private reference uploaded. ImageMagick only resized/encoded selected originals to <=1024px JPEG95; it did not draw, blur, fade, paint or reconstruct the artwork. `assets/preview.png` is a deterministic browser layout of this theme's own day/night artwork. Original PNGs retained outside source in theme-previews/immersive28/b/originals.


## Background readability revision

Latest user decision: characters remain in the background; text crossing a character is expected, and overlap alone is not a rejection. Built-in OpenAI image generation edited local material lighting only: bright diffuse light lifts dark clothing/tires/rocks in light mode; coloured night shadow restrains skin, white fabric, lamps and bright foreground materials in dark mode. Large characters, expressions, interaction and continuous lower scenery are preserved. No App/CLI/site or control-layout changes, no separate hero added. Existing Pad and19+4assets unchanged. Current browser readability review supersedes the earlier overlap-only rejection; native states remain untested.


## Fixed toolbar background refinement

Broad honey-copper highlights across the upper hair crown separate the dark search/settings glyphs while retaining auburn hair. OpenAI built-in image generation edited the existing compact light illustration only. Character scale, expression, interaction and lower scenery remain unchanged; dark and regular art, icons and controls are unchanged. The gallery preview remains the preceding full-scene composition because this is a small material-lighting refinement.
