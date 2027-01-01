> Current revision: see the final **Codex image-generation revision** / **Codex built-in image_gen final prompt set** section. Earlier paragraphs record superseded draft compositions and are retained as design history.

# Brasswing Skies 1.1.0 artwork prompts

Generated in this authoring session with the OpenCode built-in image generation
tool, model `opencode/gemini-nano-banana-3`. All prompts are wordless: no text,
letters, logos, watermarks, borders or interface elements. Edits use the theme's
own earlier image as the sole reference for character consistency.

1. Regular (tablet/wide) light master: collectible miniature diorama, brushed
   brass / stitched leather / glossy enamel rivets; raccoon aviator (goggles,
   shearling jacket, cream scarf) and small brass-and-enamel maintenance drone
   with propeller looking at each other on a riveted brass ledge in the upper
   left (about x 4–36%, y 14–47%); calm top 13% reserved for the BRASSWING
   heading; centre and right calm golden-hour sky with layered cirrus; brass
   structure on the left edge; close-up miniature tarmac with glowing runway
   edge lights and brass lamp posts along the bottom edge/corners; contact
   shadows and polished rim highlights.
2. Regular dark: same composition; lantern-lit charcoal night, moonlit cirrus,
   warm amber lamp and runway glow, calm dark centre/right/top.
3. Compact (phone) light: vertical 9:16; complete raccoon + drone pair (both
   faces, propeller and ledge) compressed into a small scene inside the right
   outer strip (about x 69–92%, y 28–44%) with margin from the right edge and a
   gap from long titles; left 68% and lower-middle calm warm sky; tarmac and
   runway lights only along the bottom corners/edge with a calm bottom middle.
4. Compact dark: same composition; night lantern palette, calm dark left/centre.

Vector kit: the 19 glyphs and four action illustrations were authored as
original SVG in the authoring session and rasterised with `rsvg-convert`.

## Codex built-in image_gen final prompt set

Generation mode: built-in tool, not CLI/API fallback. Inputs were solely this theme's existing authored scene files; no private or third-party reference was uploaded. Every action was a separate generation, not a crop.

### Compact scene edits

Pale sunset sky and charcoal night retain subtle cloud depth and miniature brass runway lamps only at outer bottom corners. The projecting character balcony and bright central runway were removed from compact because scrolling arrows reached the raccoon and final rows crossed runway highlights. Regular aviator-drone scene remains byte-for-byte unchanged.

Shared constraints: preserve portrait proportions, dimensional materials at outer corners, broad central x7–93% quiet at all heights for scrolling text; no UI, lettering, logos or characters in the fixed reading region. Light and dark were generated separately, with unchanged theme palette intent. No full-screen fade.

### Action prompts

Raccoon receives a drone radio message / three different maintenance drones assemble / raccoon repairs a drone bolt / drone takes off over a flight map.

Shared constraints: premium original collectible 3D miniature; strong simple silhouette legible at declared 48–56 dp square actions or 120×48 dp reply; complete objects inside transparent margins, true alpha, no environment or typography. Preserve theme materials and character identity from the own-scene reference, but use a new gesture and story per slot.

Materials: brushed brass, cream enamel, leather, plush raccoon fur; warm amber lens eyes and restrained runway light. Reply was edited for complete ears and transparent margin. Team contains three different drones; manage is a clear wrench-on-bolt gesture; create is a departure, not a repeated standing pose.


## Immersive portrait draft 1.1.1 — January 2027

Large raccoon aviator and maintenance drone jointly repairing an enamel wing hinge; continuous lower wing ribs, repair companion, toolbox and cable within a cloud harbor. Two dedicated portrait day/night images created with built-in OpenAI image_gen from original theme vocabulary. Generated PNGs retained outside package under theme-previews/immersive28/f/source. Local image processing only resizes and encodes the generated pictures. Replaces the compact scene assets, without importing the rejected small transparent hero layer. Phone wallpaper opacity is 1. Existing regular/Pad artwork, 19 icon mappings and four action illustrations retained.

DRAFT ONLY: actual live website screenshots expose text/face and list/background interference. This does not pass visual release acceptance. Current fixed wallpaper and transparent Home content do not protect arbitrary titles or scrolling rows. No App/CLI/website modifications, fake control relocation or publication. Long title samples are labeled browser text fixtures; native rendering and keyboard/voice/input states remain unverified. Gallery preview is the prior published preview pending art/layout acceptance.


## Background-only readability revision — final local candidate

Supersedes the layout-waiting draft above. User selected unchanged existing Home layout with full-size immersive background. Built-in image_gen edited local material values: bright matte/soft-shadow day areas, colored low-key night highlights. Character scale, expressions, shared action and continuous bottom depth retained. No App/CLI/website changes or new foreground overlay. Dedicated image_gen 50/50 light-left/dark-right cover now replaces old gallery artwork, resized to1024x640. Source originals preserved outside package.

Current website evidence: ui-revision/<id>/ under theme-previews/immersive28/f; default, long EN/ZH text-only browser fixtures and real mid/end scroll for both layouts/modes. Text may cross characters intentionally; no fake layout reservation. Native App and keyboard/input/voice remain unverified. 19 icons/four actions/Pad untouched. CLI validation does not prove every image-overlaid contrast ratio. Lead visual review still required before integration/publication.
