> Current revision: see the final **Codex image-generation revision** / **Codex built-in image_gen final prompt set** section. Earlier paragraphs record superseded draft compositions and are retained as design history.

# Rhythm of Dessau 1.1.0 artwork prompts

Generated in this authoring session with the OpenCode built-in image generation
tool, model `opencode/gemini-nano-banana-3`. All prompts are wordless: no text,
letters, logos, watermarks, borders or interface elements, no people.

1. Regular (tablet/wide) light master: abstract Bauhaus architectural maquette
   in warm white paper card, frosted glass and matte plaster; steel-tube window
   grid, cantilevered blocks with crisp cast shadows, subtle warm inner glow,
   signal-yellow accent; model in the upper-left column (about x 4–36%,
   y 14–47%); calm top 13% reserved for a heading; calm centre and right
   off-white paper backdrop; stepped paper terraces and one glossy vermilion
   ball in the bottom corners; contact shadows and edge highlights.
2. Regular dark: same composition; charcoal graphite studio, dark matte paper
   surface, warm inner window glow, vermilion ball vivid, calm dark centre/right.
3. Compact (phone) light: vertical 9:16; main model compressed into a small
   scene in the right outer strip lower down (about x 64–93%, y 50–64%), below
   the long-title zone and the Editorial action positions and above the
   bottom-right terraces; left 63% and upper-right calm off-white paper; stepped
   terraces and the single vermilion ball only in the bottom corners, calm
   bottom middle. Regular: model shrunk and moved to about x 12–35%, y 33–53%,
   leaving the top 28% calm for the Muqun wordmark/heading and staying
   completely above the Create card.
4. Compact dark: same composition; charcoal studio with warm window glow, calm
   dark left/centre.

Vector kit: the 19 glyphs and four action illustrations were authored as
original SVG in the authoring session and rasterised with `rsvg-convert`.

## Codex built-in image_gen final prompt set

Generation mode: built-in tool, not CLI/API fallback. Inputs were solely this theme's existing authored scene files; no private or third-party reference was uploaded. Every action was a separate generation, not a crop.

### Compact scene edits

Ivory paper steps and a tiny vermilion ball stay at the extreme lower edges; night uses graphite paper and restrained inner edge light. The fixed middle-right model was removed because the create control and disclosure arrows crossed its roof. Regular architecture remains byte-for-byte unchanged.

Shared constraints: preserve portrait proportions, dimensional materials at outer corners, broad central x7–93% quiet at all heights for scrolling text; no UI, lettering, logos or characters in the fixed reading region. Light and dark were generated separately, with unchanged theme palette intent. No full-screen fade.

### Action prompts

Paper speech-bubble exchange / connected abstract modules / adjustment wheel and wrench / new glass module joining a maquette.

Shared constraints: premium original collectible 3D miniature; strong simple silhouette legible at declared 48–56 dp square actions or 120×48 dp reply; complete objects inside transparent margins, true alpha, no environment or typography. Preserve theme materials and character identity from the own-scene reference, but use a new gesture and story per slot.

Materials: ivory textured paper, frosted glass, brushed steel, vermilion sphere and warm amber internal lighting. Keep abstract: no people. The create action was edited to remove a cropped crane pulley and suspension wires, leaving the glass module hovering over its matching slot. One anthropomorphic draft was rejected and is not packaged.
