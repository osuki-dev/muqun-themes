# City Pop Balcony 1.1.0

## Direction

Two adult keyboard and bass musicians exchange a glance on a harbor terrace. Apricot and sea-green daylight becomes indigo with local coral lamps. The group connects to a stone retaining wall rather than floating on empty sky.

## Layout

The sea and haze form the reading field; actual black-and-white piano keys, cable and reflections occupy the bottom corners.

The phone uses a dedicated environment painting, not a crop of the tablet character group. The narrative characters appear in the independent action illustrations at the established UI sizes. This protects the full scrolling text width, including numbers and disclosure arrows. The regular wallpaper places the complete interaction in the visible left column above the Create card. Existing opaque content surfaces protect text elsewhere. `home.artwork` is null, so the same group is never doubled as a foreground cutout. No home composer background or decoration was added.

## Resource contract

28 assets: 4 responsive wallpapers, 19 distinct functional template glyphs, 4 independently generated transparent action illustrations and a 1024 × 640 light-left/dark-right preview. The action narratives are: pass a blank demo cassette; musician companion portrait; adjust an amplifier; assemble a new keyboard stand. The existing reply/manage/create/bots mappings, tint behavior, directions and declared sizes are preserved. Empty state reuses the companion illustration. All metadata and visible artwork are free of Chinese lettering; artwork has no fabricated UI or text.

## Validation

Validated with CLI 2.5.0: `validate`, `contrast`, `pack`, and repository `check --sources --require-preview`. The packed theme round-trips. All five rewritten themes have 28 assets and their source image longest edges are at most 1024 px.

Current muqun.dev browser preview coverage: Classic and Editorial, phone and tablet, light and dark; first screen, middle/end scroll, long English/Chinese title DOM fixtures and a tablet multiline draft DOM fixture. Phone Conversation and Terminal were also captured. The tablet web mock shares much of its composition between layouts. The website does not render `home.bots.artwork`; its non-empty mapping and resource are verified separately.

No native Muqun App session was available. Native import/apply, desktop, real keyboard/voice/attachment/send, parameters, long draft, empty-state interaction, reduced motion, low opacity, missing-resource fallback and older-App compatibility remain unverified. Browser fixtures are not native evidence. Existing minimum-version metadata was not broadened.
