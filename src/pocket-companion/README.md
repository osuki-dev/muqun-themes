# Pocket Companion

Quiet stone riverbank with willow, dock and warm lantern evening water. The theme keeps its id, palette and identity, and upgrades to a complete illustrated set.

- Separate transparent hero foreground and character-free scene for light and dark on tablets, so Home never repeats the subject.
- Phone compact wallpaper is a purpose-composed vertical key visual (not a blurred colour field): a vertical riverbank key visual: the left and centre are calm river water and mist for readable list text, while the right edge carries the wooden dock, smooth stones, glowing lantern and the complete otter at a clear size; willow branches at the top and water/stones at the bottom. The separate compact hero is disabled (`null`) so there is no faint duplicate or list-crossed figure.
- Regular tablet art keeps the detailed scene and a padded hero placed clear of the title and solid cards.
- 19 distinct template glyphs covering every icon slot, including separate bot-management, stacked-session and right-chevron disclosure shapes, with declared source directions.
- Four independent story illustrations for the Home action slots, sized with `homeActionSizes`:
- `home.bots.artwork`: a round river bird companion carries a leaf-wrapped parcel on a stone.
- `home.reply.artwork`: the otter waves a folded letter on the dock while the bird perches beside it.
- `home.bot-manage.artwork`: the otter neatly repacks acorns, map, lantern and tin into the open satchel.
- `home.session-create.artwork`: the otter sets off along the riverside path with backpack and walking stick.
- 1024×640 gallery preview, light left and dark right, purely visual.

Validated with `muqun-theme` CLI 2.5.0. Contract checked against the App theme schema at origin/main commit `8de71f20`; the App `v4.0.0` tag is separate and was not tested here. Older apps ignore `homeActionSizes`, `homeComposition`, unknown icon names and the four action slots, keeping built-in glyphs and layout. Native App screenshots were not captured; see DESIGN.md.
