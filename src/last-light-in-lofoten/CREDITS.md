# Last Light in Lofoten — artwork credits

All artwork currently declared in this theme is original work made for Muqun Theme
Collection. No third-party marks, stock images, fonts or character assets are bundled.

## 1.1.0 illustration set

Original illustrations generated with AI image generation (Gemini Nano Banana 3 through
the OpenCode image tool), then trimmed, cut out with local background removal (rembg,
ISNet general-use) and resized for this theme:

- `assets/scene-light-phone.webp`, `assets/scene-dark-phone.webp` — calm environment
  backdrops for phones, recomposed from the theme's own scenes: pale late-afternoon sky over a calm sea with a small distant beacon tower and tiny red cabins / deep navy night over the calm sea with a distant warm beacon glow and faint cyan ring
  as soft, low-contrast landscape with the landmark small and distant near the horizon,
  so no character, hand or key prop sits behind the phone's list text.
- `assets/scene-light-pad.webp`, `assets/scene-dark-pad.webp` — the wider tablet scene
  behind the left foreground column and the cards.
- `assets/hero.webp` — a hand in a burgundy fleece sleeve holding a brushed steel thermos with rising steam, transparent cutout.
- `assets/hero-dark.webp` — night relight of the same foreground with the same
  silhouette, graded darker so light text stays readable over it.
- `assets/action-bots.webp` — a small round signal buoy drone with a warm lamp and thin cyan ring.
- `assets/action-manage.webp` — a hand adjusting the lens of a coastal beacon lamp beside an open hatch.
- `assets/action-create.webp` — an orange beacon lamp planted on a dark coastal rock with a cyan signal ring.
- `assets/preview.png` — gallery cover composed from the light and dark scene with the
  foreground above; light on the left, dark on the right, no interface or text baked in.

## Template glyphs

`assets/icon-*.png` are nineteen original geometric glyphs drawn for this theme from
vector sources and rasterized to 96×96 transparent PNG (crisp rounded strokes; the bot glyph carries a beacon mast antenna). Every role has its own
drawing: `home.bot-manage` is an open-jaw wrench, `home.sessions` is a pair of stacked
bubbles and `home.disclosure` is a down chevron, all distinct from the bot head, the
conversation bubble and the diagonal `home.arrow`. They render with `render: "template"`,
so the app tints one drawing with the theme colour in both modes. Directions as drawn:
`chrome.back` left, `chrome.send` up-right, `home.arrow` up-right, `home.disclosure`
down (the app rotates it to the requested up/down direction).

## Older app versions

The palette, surfaces, materials and identity choices are unchanged from the previous
release. Fields added for this revision are ignored by older apps without failing the
pack: unknown icon names keep the built-in glyphs, `iconDirections` is ignored,
`homeActionSizes` and `homeComposition` fall back to the app's own bounds and layout,
and the four `home.*.artwork` slots simply draw nothing. No minimum app version is
claimed here; no released-version compatibility beyond the repository schema and CLI
checks was tested.

## License

All artwork declared here is original work for Muqun Theme Collection and is distributed under the theme's existing license (All rights reserved).

## Codex illustration revision

`assets/action-reply.webp` is a new original illustration created with the built-in
OpenAI image generation tool under Codex direction, replacing the former reply
asset. A burgundy-coated adult explorer with a silver thermos exchanges a coastal chart with a compact survey drone beside a steel beacon. It is not a crop of the foreground or another action.
Only proportional downsampling and WebP encoding followed generation; transparency
was supplied by the image tool. No third-party reference or private reference was
uploaded. The existing theme hero was used solely as character reference for Atlas
and Thu Bon. License remains CC BY-SA 4.0.

## Immersive phone illustration draft (2027-01-01)

Both `scene-light-phone.webp` and `scene-dark-phone.webp` are new original full-scene illustrations generated with the built-in OpenAI image generation tool under Codex direction. The night scene preserves its paired daytime characters and composition. Only proportional resizing/WebP encoding followed generation; preview is composed from these own images. Associated object action artwork replaces repeated whole-character actions. No private or third-party image was uploaded. Generation identifiers and original PNGs are retained in `theme-previews/immersive28/a/originals/`. Existing manifest license is retained.

The readability revision uses the built-in OpenAI image tool to edit local material/light planes: diffuse light materials by day, colored night shadows with restrained rim light by night. Character scale, composition and full foreground are preserved. Original and revised sources are archived locally.

Lofoten daylight hair-only readability fix: built-in imagegen edit `05b5bd28-e08a-44de-9ed7-24d8d884f3ce`, locally archived as `readable-originals/last-light-in-lofoten-light-hair-fix.png`. Light flaxen/golden hair replaces broad dark brown planes; paired night artwork is unchanged.
