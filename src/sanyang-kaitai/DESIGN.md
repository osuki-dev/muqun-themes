# 三阳开泰 · sanyang-kaitai

2027 丁未羊年春节主题。原创现代剪纸 / 手工纸拼贴视觉：浅色为奶油纸白与朱红，
深色为暖墨、暗红与金箔。画面无字，年份与标题由 App 原生文字承担；灯笼、金箔祥云、
梅枝和一只神气的小盘角羊构成主视觉，留出安静的阅读空间。

## Artwork

- `assets/wallpaper-light.webp` / `assets/wallpaper-dark.webp`: 1248 × 832 opaque
  paper-cut scenes, mode-specific. Lanterns sit at the right edge, plum branches at
  the upper left, cloud banks at the bottom, with the centre-left kept quiet.
- `assets/character.webp`: 1024 × 1536 transparent RGBA ram foreground, shared by
  both modes because its cream wool, ink outlines and vermilion/gold accents read
  clearly on both cream paper and warm ink.
- `assets/preview.png`: 1024 × 640 gallery cover, light left / dark right, composed
  from the theme's own artwork and palette; no simulated app controls or text. The
  gallery cover shows the richer regular/full-strength artwork treatment; phone
  compact overrides are intentionally quieter for list readability.

## Palette

Light: cream paper `#F7F0E2`, paper-white surface `#FFF9ED`, raised paper
`#EDE1CC`, warm ink text `#2A211D`, vermilion primary `#A13523`.
Dark: warm ink `#1B1614`, warm surface `#251D19`, raised `#332720`, paper-white
text `#F8EAD3`, gold primary `#E8B45E`.

Both variants include all 17 interface colours and 16 terminal ANSI colours.
`contrast` reports light interface 98% / terminal 98% with 0 ANSI colours below
4.5:1, and dark interface 98% / terminal 96% with 1 ANSI colour below 4.5:1
(dark ANSI 0 `#332720` on `#1B1614`, the intentionally dark black). The CLI does
not flag any interface colour pair as failing at full opacity; the reported
interface/terminal floors are 98% and 96%–98% respectively. Both modes keep
`surfaces.backgroundOpacity` and `terminal.backgroundOpacity` at 1.

## App v4.0.0 compatibility

The manifest deliberately uses only fields and slots recognized by the released
App v4.0.0 schema (`app@v4.0.0:src/theme/schema.ts`):

- Top level: `format`, `schemaVersion`, `id`, `name`, `version`, `author`,
  `license`, `description`, `tags`, `preview`, `homePresentation`,
  `homeIdentity`, `variants`, `materials`, `assets`, `decoration`,
  `variantDecorations`.
- No `homeComposition`, `homeActionSizes`, new icon names, new `home.*.artwork`
  action slots, `home.composer.*` artwork, `outset`, `effects` or
  `minAppVersion`.
- `homePresentation`: `header: "cover"`, `toolbarBackground: true`.
- `homeIdentity`: native name hidden, logo hidden, artwork default. The theme
  name `三阳开泰` remains the manifest/gallery name; hiding the native Home title
  keeps the Editorial/Stage cover artwork clear of the large 4-character title on
  tablet and keeps the top reading lane quiet on phone. No text is baked into any
  image.
- `materials`: `default`, `navigation`, `composer`, `actions` all `solid`.
- Both modes use `surfaces.backgroundOpacity: 1` and
  `terminal.backgroundOpacity: 1`.

## Slot resolution record

| Slot | Light | Dark | Compact (phone) | Regular (tablet) | Resolution |
| --- | --- | --- | --- | --- | --- |
| `shell.wallpaper` | null | null | inherited | inherited | Explicitly off; other screens keep theme surfaces |
| `home.wallpaper` | `wallpaper-light`, cover, opacity 0.65 | `wallpaper-dark`, cover, opacity 0.7 | same asset, opacity 0.30 / 0.35, focalPoint x 0.65, y 0.5 | same asset, opacity 0.65 / 0.7, focalPoint x 0.5, y 0.5 | Wallpaper only; no character baked in. Phone focal point keeps lanterns right and the list lane quiet; compact opacity is deliberately reduced. |
| `home.artwork` | `character`, contain, opacity 0.85 | `character`, contain, opacity 0.9 | same asset, contain, opacity 0.26 / 0.28, focalPoint 0.5/0.5 | same asset, contain, opacity 0.85 / 0.9, focalPoint 0.5/0.5 | Single transparent foreground for Classic, Editorial and Stage figure. Compact uses a quiet watermark treatment so phone list text stays readable while Stage still shows the original ram. |
| `launch.artwork` | null | null | inherited | inherited | Falls back to resolved Home artwork; no duplicate launch asset |
| `empty.artwork` | null | null | inherited | inherited | Native empty-state fallback; no extra art |
| `home.composer.background` | null | null | inherited | inherited | Omitted to preserve input readability; no image, no outset |
| `home.composer.decoration` | null | null | inherited | inherited | Omitted; no overhang |
| Other decoration slots | unset | unset | inherited | inherited | Left to native surfaces |

`variantDecorations.light` and `.dark` both repeat the resolved `home.wallpaper`
and `home.artwork` entries so mode resolution is explicit. `compact` and
`regular` overrides replace the whole image entry. No image uses `outset`; no
composer artwork is declared in either mode or width.

### Compact tradeoff

Classic, Editorial and Stage share the same compact `home.artwork` slot; there is
no layout-specific artwork selector. A smaller lower-right compact ram asset was
prototyped, but it still crossed rows 03–04 of the phone session list and made the
Stage hero very small. The chosen treatment instead keeps the full-size original
ram at a quiet compact opacity (0.26 light / 0.28 dark) with a quieter compact
wallpaper (0.30 / 0.35): phone list text sits on a calm reading field in both
modes, while Stage still shows the same original protagonist as a soft paper-cut
presence (not removed). Tablet/regular keeps the full-strength foreground and
wallpaper.

## Verification notes

- `validate sanyang-kaitai`: valid, 4/32 assets, 2.20 MiB artwork; the only asset
  warning is the character's 1536 px longest edge (same advisory class as other
  published foregrounds).
- `contrast sanyang-kaitai`: exit 0; light interface 98% / terminal 98% (0 ANSI
  below 4.5:1), dark interface 98% / terminal 96% (1 ANSI below 4.5:1: dark ANSI
  0 `#332720`); no interface full-opacity failure flagged.
- `check --sources --require-preview`: passed for all 100 source themes.
- Package: `pack sanyang-kaitai` round trip ok, 1.33 MiB compressed, 5 files
  (source preview PNG 1.04 MiB; pack optimises the in-package preview to
  161.9 KiB); far inside the 25 MiB compressed / 50 MiB expanded budget.
- Gallery preview: 1024 × 640, light left / dark right, no UI text or controls.
- Web preview QA (local source `http://127.0.0.1:4173/` via
  `muqun-theme preview`, rendered by the live `muqun.dev/themes/preview/` page in
  headless Chromium): inspected all 12 combinations — Classic / Editorial / Stage
  × phone / tablet × light / dark. Screenshots are saved outside the theme at
  `/tmp/opencode/sanyang/qa-rework-<layout>-<device>-<mode>.png`; contact sheets
  are `/tmp/opencode/sanyang/qa-rework-phone-sheet.png` and
  `/tmp/opencode/sanyang/qa-rework-tablet-sheet.png`. The headless browser needed
  `--disable-web-security` only to allow the loopback source fetch from the HTTPS
  preview page; the page loaded the real theme source.
- The website preview shows the same tablet mock for Classic / Editorial / Stage;
  native App v4.0.0 Stage is phone-only, so tablet Stage is not claimed as native
  coverage.
- Native App v4.0.0 device import/apply and keyboard/voice states were not run
  here; the theme intentionally omits composer artwork so those input states have
  no theme-owned artwork to clip or cover.
