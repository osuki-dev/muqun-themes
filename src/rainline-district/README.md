# Rainline District

Rainy elevated transit district with a distant track-maintenance mecha silhouette. The theme keeps its id, palette and identity, and upgrades to a complete illustrated set.

- Separate transparent hero foreground and character-free scene for light and dark on tablets, so Home never repeats the subject.
- Phone compact wallpaper is a purpose-composed vertical key visual (not a blurred colour field): a vertical rainy-platform key visual: the left and centre are a calm wet platform and overcast/night sky for readable list text, while the right edge carries the canopy, distant maintenance-mecha silhouette, umbrella commuter and blue train nose at a clear size; catenary wires at the top and platform reflections at the bottom. The separate compact hero is disabled (`null`) so there is no faint duplicate or list-crossed figure.
- Regular tablet art keeps the detailed scene and a padded hero placed clear of the title and solid cards.
- 19 distinct template glyphs covering every icon slot, including separate bot-management, stacked-session and right-chevron disclosure shapes, with declared source directions.
- Four independent story illustrations for the Home action slots, sized with `homeActionSizes`:
- `home.bots.artwork`: a small navy platform robot with an amber signal eye and umbrella antenna.
- `home.reply.artwork`: the commuter crouches to offer a warm drink to the platform robot in the rain.
- `home.bot-manage.artwork`: the commuter kneels and adjusts the robot signal lamp and wheel mount with a wrench.
- `home.session-create.artwork`: the commuter folds the blue umbrella and steps toward an open train door.
- 1024×640 gallery preview, light left and dark right, purely visual.

Validated with `muqun-theme` CLI 2.5.0. Contract checked against the App theme schema at origin/main commit `8de71f20`; the App `v4.0.0` tag is separate and was not tested here. Older apps ignore `homeActionSizes`, `homeComposition`, unknown icon names and the four action slots, keeping built-in glyphs and layout. Native App screenshots were not captured; see DESIGN.md.
