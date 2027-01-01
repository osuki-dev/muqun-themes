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
