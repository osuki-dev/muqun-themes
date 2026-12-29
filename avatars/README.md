# Shared Bot avatar catalogue

Bot identity artwork is independent of themes. Mobile and Desktop read the same
public catalogue at `https://muqun.dev/api/bot-avatars/index.json`; its relative
portrait paths resolve under `https://muqun.dev/api/bot-avatars/`.

## Sources and publication

`catalog.json` selects one version per stable avatar ID. Each source portrait lives
at `<id>/<major.minor.patch>.png` or `.webp`. Append new identities to the catalogue;
never reorder or rename the first ten entries. Existing clients use those ten
bundled identities for their `sum(codePoint) % 10` offline fallback. The remote
catalogue must not replace that mapping or its divisor.

Change a portrait by adding a new versioned file and updating its catalogue entry.
Never replace published bytes under an existing version. Keep old source files.
The publisher checks previously published files before writing, retains older
versions, and produces `dist/bot-avatars/index.json`. CI restores prior output from
the release branch and uploads portraits to R2 before their new index. It never
deletes old portrait objects. Theme versions are unaffected.

Run from the repository root:

```sh
bun test scripts/avatars
bun scripts/avatars/build.ts
```

Generated `dist/` files are not committed to the source branch.

## Public format, version 1

```json
{
  "format": "muqun-bot-avatar-index",
  "schemaVersion": 1,
  "avatars": [
    {
      "id": "ceramic-dragon",
      "name": "Ceramic Dragon",
      "version": "1.0.0",
      "path": "ceramic-dragon/1.0.0.webp",
      "mime": "image/webp",
      "bytes": 12345,
      "sha256": "<64 lowercase hexadecimal characters>",
      "width": 512,
      "height": 512
    }
  ]
}
```

The example byte count and hash are illustrative; the builder derives these from
actual portrait bytes. IDs are lowercase ASCII letters, digits and dashes, begin
with a letter, and are at most 64 characters. Names are plain display labels, not
localized UI instructions. Versions are three nonnegative decimal components with
no leading zeroes, at most 32 characters. The path must be exactly the ID and
version with the matching format extension; clients must not accept arbitrary
URLs, query strings, fragments or traversal paths.

The index is UTF-8 JSON, at most 256 KiB, with 10–128 unique entries. Each portrait
is a static square PNG or WebP, at most 1 MiB and 2048 pixels per side. The original
ten 1254-pixel portraits are preserved byte-for-byte; new portraits use 512 pixels.
Clients verify byte count, SHA-256, MIME and decoded dimensions before selection.
The index caches for 60 seconds; versioned portraits cache immutably for one year.
Both routes permit public GET/HEAD and CORS requests without authentication.

Selecting a remote portrait changes a Bot's avatar through the existing Gateway
avatar API. App normalizes it to a 256-pixel PNG before upload. The catalogue does
not change that API or allow direct WebP uploads. A network failure leaves the ten
bundled presets and user-uploaded custom avatars usable. Cache a successfully
validated catalogue and its portraits separately from theme packages.
