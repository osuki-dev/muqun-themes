# Artwork provenance and credits

Theme: **三阳开泰** (`sanyang-kaitai`), version `1.0.0`.

All artwork in this theme is original and was created for this theme on
2027-01-01. No external stock images, third-party character art, fonts, SVG,
screenshots or reference images were bundled. The theme source and generated
artwork are dedicated under **CC0-1.0** to the extent permitted by applicable
rights.

## Generated static artwork

The three source illustrations were generated with the built-in Muqun image
generation tool (`generate_image`) using the model
`openrouter/sourceful/riverflow-v2.7-pro` on 2027-01-01. No reference images
were supplied. The gallery preview is a deterministic composition of these
same assets and the theme palette.

| Asset | Final size | Generation job | Notes |
| --- | --- | --- | --- |
| `assets/wallpaper-light.webp` | 1248 × 832 | `image_2cfd742d8001MfoZmgvsmu3ogt` | Light-mode cream paper-cut wallpaper |
| `assets/wallpaper-dark.webp` | 1248 × 832 | `image_2cfd74ecf001DgsyEWvSBx5vf6` | Dark-mode ink and gold paper-cut wallpaper |
| `assets/character.webp` | 1024 × 1536 RGBA | `image_2cfd8ba8a001rMCrUbaxe1nzUs` | Generated at 832 × 1248 on magenta; chroma-keyed, despilled, cropped with margin and padded to a transparent 2:3 canvas |

The first character job (`image_2cfd74ecb001JN61aboZ831tRn`) failed at the
provider with a key limit error and produced no file. The final character was
created by the successful retry listed above.

### Wallpaper light prompt

> Original horizontal 3:2 Chinese New Year paper-cut collage illustration, purely decorative background scene with NO characters and NO text. Warm cream handmade rice-paper field (#F8F1E4) with generous quiet open negative space across the center and left for interface text. Modern editorial cut-paper and torn-paper collage aesthetic: layered vermilion-red paper-cut lanterns with tassels hanging in the upper right corner and softly near the lower right edge, delicate auspicious swirling clouds in muted vermilion, soft coral and tiny brushed-gold foil layers along the top and bottom borders, one elegant dark plum branch with a few red plum blossoms entering from the upper left corner, small restrained gold-foil flecks and paper fibers, subtle soft drop shadows between paper layers. Balanced, refined, restrained, lots of cream whitespace, not a full red screen. Flat graphic shapes with tactile handmade paper grain, elegant contemporary Chinese folk-modern illustration. No sheep, no ram, no people, no animals, no calligraphy, no Chinese characters, no letters, no numbers, no seals, no logos, no interface, no buttons, no frames, no device mockup, no photo.

### Wallpaper dark prompt

> Original horizontal 3:2 Chinese New Year paper-cut collage background illustration, purely decorative scene with NO characters and NO text. Warm near-black ink and deep burgundy handmade paper field (#171210 with subtle #2A1715 fibers) with generous quiet dark open negative space across the center and left for interface text. Modern editorial cut-paper and torn-paper collage aesthetic: layered dark vermilion and glowing amber-gold paper-cut lanterns with tassels in the upper right corner and softly near the lower right edge, delicate auspicious swirling clouds in muted dark red and brushed antique-gold foil layers along the top and bottom edges, one elegant dark plum branch with a few warm red plum blossoms entering from the upper left corner, restrained tiny gold-foil flecks and paper fibers, subtle soft shadows between paper layers. Balanced, refined, restrained, lots of dark quiet space, not a cluttered full-red screen. Flat graphic shapes with tactile handmade paper grain, elegant contemporary Chinese folk-modern illustration. No sheep, no ram, no people, no animals, no calligraphy, no Chinese characters, no letters, no numbers, no seals, no logos, no interface, no buttons, no frames, no device mockup, no photo.

### Character prompt

> Original cute but refined ram sheep character, full body standing upright, modern Chinese paper-cut and handmade paper collage illustration for an editorial theme. Clear large curled ram horns built from layered ochre-gold and warm brown paper rings with subtle ink ridges; fluffy cream-white wool silhouette with scalloped cut-paper edges; warm ivory face, rosy vermilion cheeks, expressive dark ink eyes, small confident playful smile, charming personality; one front hoof lifted in a friendly greeting; wearing a small vermilion paper-cut scarf with a tiny gold bell, and a subtle red-and-gold auspicious cloud motif on its wool. Flat layered cut-paper shapes with tactile handmade paper grain, soft cut-paper shadows, dark warm ink outlines, refined children's-book editorial character, not chibi, not photorealistic. NO text, no letters, no Chinese characters, no numbers, no seals, no logos, no interface, no props, no background scene. Isolated full body with generous margin on a perfectly flat solid #FF00FF magenta chroma-key background, no gradient, no texture, no ground shadow.

The magenta chroma background was removed locally with a colour-key and despill
pass; the final `character.webp` is a static transparent WebP. No authoring
script or SVG is included in the theme package.

## Gallery preview

`assets/preview.png` is a 1024 × 640, purely visual gallery cover generated on
2027-01-01 by the repository's `scripts/generate-preview-covers.py` from this
theme's own `wallpaper-light`, `wallpaper-dark`, `character` and palette colours.
It shows the light treatment on the left half and the dark treatment on the
right half, with six flat palette samples and no simulated app controls, text,
icons, cards or device frames. The gallery cover uses the regular/full-strength
artwork treatment; the phone compact overrides are intentionally quieter for
list readability.

## License

CC0-1.0. See the repository `LICENSE` and the manifest `license` field.
