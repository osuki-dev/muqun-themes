> Current revision: see the final **Codex image-generation revision** / **Codex built-in image_gen final prompt set** section. Earlier paragraphs record superseded draft compositions and are retained as design history.

# Reef Reverie 1.1.0 artwork prompts

Generated in this authoring session with the OpenCode built-in image generation
tool, model `opencode/gemini-nano-banana-3`. All prompts are wordless: no text,
letters, logos, watermarks, borders or interface elements. No third-party image
was used as a reference; each edit uses the theme's own earlier image as the sole
reference to keep characters, pose and props consistent.

The first draft placed the character group at the bottom and relied on a heavy
whole-image wash for readability. After Lead review the scenes were recomposed so
the interaction sits in the quiet upper water (upper-left on tablet, upper-right
on phone), leaving a calm water channel through the center/bottom-middle, and the
wallpaper opacity was restored to 0.94/0.96 so the 3D material stays crisp.

## 1. Regular (tablet/wide) light

> Edit this wide 4:3 landscape illustration keeping the exact same characters,
> props, materials, lighting, style and overall idea, but shift and scale the
> interaction group so it fits entirely inside the upper-left column of the
> image: place the complete coral-orange octopus, the pearly scallop shell and
> the complete turquoise glass-finned fish together within roughly 4% to 37% of
> the image width and 18% to 56% of the image height, both characters fully
> inside that left-hand area with clear margins and no part crossing into the
> center of the image, eyes meeting as the octopus offers the shell. Keep the
> top 15% of the image calm empty open water for a heading. Keep the entire
> center and right 55% of the wide image as calm, open, pale aqua-mint sunlit
> water with a soft gradient and very faint caustics, low contrast, quiet and
> empty. Keep sculpted coral clusters along the left edge and along the right
> edge and bottom corners, with soft blurred coral behind for depth of field,
> contact shadows and soft rim highlights on the lower edges. Photorealistic 3D
> render, macro toy photography. No text, no letters, no logos, no watermark, no
> user interface, no border, no frame.

Reference: the earlier wide light scene.

## 2. Regular (tablet/wide) dark

> Edit this wide 4:3 landscape illustration for a dark-mode tablet Home
> wallpaper. Keep the exact same composition, placement, characters, pose, props
> and framing ... Change only the lighting and palette: deep teal-navy night
> water, dimmer ambient light, localized bioluminescence — glowing mint-turquoise
> spots on the octopus suction cups and coral tips, softly glowing plankton
> specks, the pearl shell and fish fins emitting a gentle luminous cyan glow,
> subtle rim light along the lower edges, contact shadows preserved. Keep the
> center and right 55% and the top 15% of the image calm, dark, low-contrast open
> water with no bright details so interface text stays readable. Keep the
> characters fully inside the frame with clear margins. Photorealistic 3D render,
> macro toy photography, shallow depth of field. No text, no letters, no logos,
> no watermark, no user interface, no border, no frame.

Reference: the regular light scene.

## 3. Compact (phone) light

> Edit this tall 9:16 portrait illustration keeping the exact same characters,
> props, materials, lighting, style and overall idea, but move and scale the
> interaction group so it fits entirely inside the upper-right area of the image:
> place the complete coral-orange octopus on its small coral ledge, the pearly
> scallop shell and the complete turquoise glass-finned fish together within
> roughly 68% to 98% of the image width and 20% to 44% of the image height, both
> characters fully inside that right-hand area with clear margins and no part
> crossing into the left half of the image, eyes meeting as the octopus offers
> the shell. Keep the entire left 54% of the image, the center and the
> lower-middle as calm, open, pale aqua-mint sunlit water with a soft gradient
> and very faint caustics, low contrast and low detail, a quiet reading channel
> for interface text and the bottom input. Keep sculpted coral clusters only in
> the bottom-left corner and bottom-right corner as compact foreground clusters
> with contact shadows, soft rim highlights and crisp detail; keep the bottom
> middle clear as calm water and sand. Photorealistic 3D render, macro toy
> photography. No text, no letters, no logos, no watermark, no user interface,
> no border, no frame.

Reference: the earlier compact portrait. After Lead review the compact bottom-left
sharp coral was replaced (local edit) with a soft-focus dark reef rock silhouette
at the far-left edge and smooth calm sand across bottom-left/bottom-middle; the
sharp translucent coral remains only in the bottom-right corner. `action-reply`
also gained its own dark-teal plate rim and white inner line for visual
separation from the wallpaper scene in Editorial.

## 4. Compact (phone) dark

> Edit this tall 9:16 portrait illustration for a dark-mode phone Home wallpaper.
> Keep the exact same composition, placement, characters, pose, props and
> framing ... Change only the lighting and palette: deep teal-navy night water,
> dimmer ambient light, localized bioluminescence — glowing mint-turquoise spots
> on the octopus suction cups and coral tips, softly glowing plankton specks, the
> pearl shell and fish fins emitting a gentle luminous cyan glow, subtle rim
> light along the lower edges, contact shadows preserved. Keep the left half,
> center and lower-middle calm, dark, low-contrast open water with no bright
> details so interface text and the bottom input stay readable. Keep the
> characters fully inside the frame with clear margins. Photorealistic 3D render,
> macro toy photography, shallow depth of field. No text, no letters, no logos,
> no watermark, no user interface, no border, no frame.

Reference: the compact light portrait.

## Vector kit

The 19 glyphs and four action illustrations were authored as original SVG in the
authoring session and rasterised with `rsvg-convert`; no generation model was
used for them. `action-reply` was redrawn after review so the reply button shows
the fish sending a glass bubble message (chat action) instead of repeating the
wallpaper's shell handoff; `action-bots` shows the pair gesturing without the
shell. Scripts and notes live outside the package under
`theme-previews/upgrade28/f/tools/`.

## Codex built-in image_gen final prompt set

Generation mode: built-in tool, not CLI/API fallback. Inputs were solely this theme's existing authored scene files; no private or third-party reference was uploaded. Every action was a separate generation, not a crop.

### Compact scene edits

A turquoise water channel with coral material at the bottom corners replaces the fixed right-side character ledge; night keeps dark water and restrained bioluminescence. Long Chinese titles had crossed the fish face, and lower text crossed bright coral. Regular octopus-shell-fish interaction remains byte-for-byte unchanged.

Shared constraints: preserve portrait proportions, dimensional materials at outer corners, broad central x7–93% quiet at all heights for scrolling text; no UI, lettering, logos or characters in the fixed reading region. Light and dark were generated separately, with unchanged theme palette intent. No full-screen fade.

### Action prompts

Fish blows a glass speech bubble to the listening octopus / octopus and two fish study glass coral / octopus turns a glass gear with a wrench / fish enters a newly opened bubble ring.

Shared constraints: premium original collectible 3D miniature; strong simple silhouette legible at declared 48–56 dp square actions or 120×48 dp reply; complete objects inside transparent margins, true alpha, no environment or typography. Preserve theme materials and character identity from the own-scene reference, but use a new gesture and story per slot.

Materials: orange soft-vinyl octopus, turquoise water-glass fish with caustic highlights, low dark-teal pebble base. Reply has a blank glass speech bubble, not the wallpaper shell handoff; manage uses an oversized glass gear and cream wrench; create uses a glass ring and small coral-orange starfish.


## Immersive portrait draft 1.1.1 — January 2027

Large delighted soft-vinyl octopus offering a pearl shell to a water-glass fish; continuous coral, reef shelf, receding rock arch and small sea companions across the lower third. Two dedicated portrait day/night images created with built-in OpenAI image_gen from original theme vocabulary. Generated PNGs retained outside package under theme-previews/immersive28/f/source. Local image processing only resizes and encodes the generated pictures. Replaces the compact scene assets, without importing the rejected small transparent hero layer. Phone wallpaper opacity is 1. Existing regular/Pad artwork, 19 icon mappings and four action illustrations retained.

DRAFT ONLY: actual live website screenshots expose text/face and list/background interference. This does not pass visual release acceptance. Current fixed wallpaper and transparent Home content do not protect arbitrary titles or scrolling rows. No App/CLI/website modifications, fake control relocation or publication. Long title samples are labeled browser text fixtures; native rendering and keyboard/voice/input states remain unverified. Gallery preview is the prior published preview pending art/layout acceptance.


## Background-only readability revision — final local candidate

Supersedes the layout-waiting draft above. User selected unchanged existing Home layout with full-size immersive background. Built-in image_gen edited local material values: bright matte/soft-shadow day areas, colored low-key night highlights. Character scale, expressions, shared action and continuous bottom depth retained. No App/CLI/website changes or new foreground overlay. Dedicated image_gen 50/50 light-left/dark-right cover now replaces old gallery artwork, resized to1024x640. Source originals preserved outside package.

Current website evidence: ui-revision/<id>/ under theme-previews/immersive28/f; default, long EN/ZH text-only browser fixtures and real mid/end scroll for both layouts/modes. Text may cross characters intentionally; no fake layout reservation. Native App and keyboard/input/voice remain unverified. 19 icons/four actions/Pad untouched. CLI validation does not prove every image-overlaid contrast ratio. Lead visual review still required before integration/publication.
