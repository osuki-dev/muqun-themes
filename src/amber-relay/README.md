# Amber Relay

Record shop with amber pendant lamps, cool teal racks and a listening counter. The theme keeps its id, palette and identity, and upgrades to a complete illustrated set.

- Separate transparent hero foreground and character-free scene for light and dark on tablets, so Home never repeats the subject.
- Phone compact wallpaper is a purpose-composed vertical key visual (not a blurred colour field): a vertical record-shop key visual: the left and centre are a clean warm wall and wooden floor (plum wall at night) for readable list text, while the right edge carries the teal record racks, amber pendant lamp, counter corner and the two musicians exchanging a record at a clear size; hanging plant at the top-right and floor light at the bottom. The separate compact hero is disabled (`null`) so there is no faint duplicate or list-crossed figure.
- Regular tablet art keeps the detailed scene and a padded hero placed clear of the title and solid cards.
- 19 distinct template glyphs covering every icon slot, including separate bot-management, stacked-session and right-chevron disclosure shapes, with declared source directions.
- Four independent story illustrations for the Home action slots, sized with `homeActionSizes`:
- `home.bots.artwork`: a small record-shop helper robot shaped like a mini turntable with headphones.
- `home.reply.artwork`: the two musicians pass a vinyl sleeve across the counter.
- `home.bot-manage.artwork`: the two musicians clean a record together with cloth and carbon brush.
- `home.session-create.artwork`: the woman musician places a fresh record onto the turntable under the amber lamp.
- 1024×640 gallery preview, light left and dark right, purely visual.

Validated with `muqun-theme` CLI 2.5.0. Contract checked against the App theme schema at origin/main commit `8de71f20`; the App `v4.0.0` tag is separate and was not tested here. Older apps ignore `homeActionSizes`, `homeComposition`, unknown icon names and the four action slots, keeping built-in glyphs and layout. Native App screenshots were not captured; see DESIGN.md.
