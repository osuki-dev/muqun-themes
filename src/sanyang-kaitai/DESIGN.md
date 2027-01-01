# 五羊开泰 — background-only phone composition

The owner explicitly selected the existing Home layouts with all controls, avatars, list rows and scrolling intact. Characters belong to the bottom wallpaper layer; text scrolling over artwork is expected. No App, website or CLI code changes or two-state panel were made.

## Artwork

Five sheep are staggered through a tall scene: lantern basket, wheat companion, flying cloud, orange companion, and a large red-envelope foreground sheep. Red silk, golden clouds and blossoms make the lower scene continuous and substantial. The phone has no extra home.artwork layer. Four independent action props are bells, envelope, ingot/wrench and blossoms; no duplicate sheep are in them. The rejected horizontal arrangement is not used.

Day lighting raises the facing silk folds into peach-coral satin around the text route, keeping red recesses and gold accents. The two foreground sheep have honey-amber irises to avoid broad near-black discs under dark text. Night lighting shades wool and broad cloud surfaces with warm burgundy bounce light, retaining faces and narrow edge lighting rather than applying an opacity wash. Full scene opacity remains1.

Compact cover focalPoint is x0.5,y0.36 in both modes. Nineteen functional glyphs, palette, action click geometry and regular/Pad composition are preserved. Pad remains the published single-mascot regular scene; the five-sheep migration is phone-specific. Version1.2.0, original IDs unchanged.

## Verification and limits

CLI2.5.0 validate, contrast and pack round trip; full source check100themes. Palette contrast is not an image-background contrast proof. Current muqun.dev preview captured Classic/Editorial×phone/tablet×light/dark with phone first, longEN/ZH, middle/end scroll and Conversation/Terminal:36screenshots,8combinations,0capturefailures. Long-title fixtures change browser text only; no controls or CSS were moved.

Lead inspected first/long-title/end screenshots against the latest background-only criteria. Large sheep, expressions, props and lower scene remain visible; night white text is no longer lost in broad white wool and light text traverses brighter silk. Text/figure overlap remains intentionally present because the real layout is unchanged. Tiny secondary labels over isolated eye highlights or silk edges and arbitrary user text need native verification; no universal per-pixel contrast guarantee is claimed.

Native import/apply, different physical crops, keyboard, multiline composer, voice and attachments were not tested due to no usable authorized Muqun native session. Standalone layout-reference screenshots are not evidence for these. No native compatibility expansion is claimed.

Fixed graphic clearance: the wheat companion leans its face left, leaving its former right-side face position for the unchanged flower action. The day lantern front is a clean pale-apricot lit surface under dark search/settings glyphs; night lantern shading remains unchanged. Large lower sheep size, all five sheep, real controls and list remain unchanged.
