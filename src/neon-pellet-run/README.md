# After Hours

Rain-slick city corner, cyan vending glow and warm shop reflections. The theme keeps its id, palette and identity, and upgrades to a complete illustrated set.

- Separate transparent hero foreground and character-free scene for light and dark on tablets, so Home never repeats the subject.
- Phone compact wallpaper is a purpose-composed vertical key visual (not a blurred colour field): a vertical night/day street-corner key visual: the left and centre are a calm wet street with soft reflection streaks for readable list text, while the right edge carries the glass storefront, cyan vending panel, warm lantern and the complete roller skater at a clear size; pale sky/leaves at the top and amber reflections at the bottom. The separate compact hero is disabled (`null`) so there is no faint duplicate or list-crossed figure.
- Regular tablet art keeps the detailed scene and a padded hero placed clear of the title and solid cards.
- 19 distinct template glyphs covering every icon slot, including separate bot-management, stacked-session and right-chevron disclosure shapes, with declared source directions.
- Four independent story illustrations for the Home action slots, sized with `homeActionSizes`:
- `home.bots.artwork`: a small original wheeled robot helper with one cyan eye rolls beside a parcel.
- `home.reply.artwork`: the skater crouches to hand a warm canned drink to the little robot.
- `home.bot-manage.artwork`: the skater kneels and tunes the robot with a wrench on a glowing wheel axle.
- `home.session-create.artwork`: the skater waits at a street-corner starting line, ready to push off.
- 1024×640 gallery preview, light left and dark right, purely visual.

Validated with `muqun-theme` CLI 2.5.0. Contract checked against the App theme schema at origin/main commit `8de71f20`; the App `v4.0.0` tag is separate and was not tested here. Older apps ignore `homeActionSizes`, `homeComposition`, unknown icon names and the four action slots, keeping built-in glyphs and layout. Native App screenshots were not captured; see DESIGN.md.
