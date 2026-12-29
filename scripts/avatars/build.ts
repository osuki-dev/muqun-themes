import { createHash } from "node:crypto";
import {
  existsSync,
  lstatSync,
  mkdirSync,
  readFileSync,
  readdirSync,
  renameSync,
  writeFileSync,
} from "node:fs";
import { dirname, join, resolve, parse, relative } from "node:path";
import { inspectThemeImage } from "./image-inspection";

const ID = /^[a-z][a-z0-9-]{0,63}$/;
const VERSION = /^(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)$/;
const FILE = /^(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:webp|png)$/;
const FALLBACK_IDS = [
  "home",
  "work",
  "docs",
  "reviewer",
  "tester",
  "tape-fox",
  "jelly",
  "raven",
  "ghost",
  "satellite-rabbit",
];
const MAX_INDEX = 256 * 1024;
const sha256 = (bytes: Uint8Array) =>
  createHash("sha256").update(bytes).digest("hex");
function requireValue(condition: unknown, message: string): asserts condition {
  if (!condition) throw new Error(message);
}
function safeDirectory(path: string) {
  const full = resolve(path);
  let cursor = parse(full).root;
  for (const part of relative(cursor, full).split("/").filter(Boolean)) {
    cursor = join(cursor, part);
    if (existsSync(cursor))
      requireValue(
        lstatSync(cursor).isDirectory() && !lstatSync(cursor).isSymbolicLink(),
        "Avatar output directories cannot be symlinks",
      );
  }
}

export interface AvatarEntry {
  id: string;
  name: string;
  version: string;
  path: string;
  mime: "image/png" | "image/webp";
  bytes: number;
  sha256: string;
  width: number;
  height: number;
}

/** Validate everything before writing any object; an existing version can never change bytes. */
export function buildAvatars(
  root: string,
  output = join(root, "dist/bot-avatars"),
) {
  const sourceRoot = join(root, "avatars");
  const sourcePath = join(sourceRoot, "catalog.json");
  requireValue(
    !lstatSync(sourceRoot).isSymbolicLink() &&
      !lstatSync(sourcePath).isSymbolicLink(),
    "Avatar sources cannot be symlinks",
  );
  requireValue(
    lstatSync(sourcePath).size <= MAX_INDEX,
    "Avatar source catalogue exceeds its byte budget",
  );
  safeDirectory(output);
  const raw = readFileSync(sourcePath);
  requireValue(
    raw.byteLength <= MAX_INDEX,
    "Avatar source catalogue exceeds its byte budget",
  );
  const source = JSON.parse(
    new TextDecoder("utf-8", { fatal: true }).decode(raw),
  );
  requireValue(
    source.format === "muqun-bot-avatar-sources" &&
      source.schemaVersion === 1 &&
      Array.isArray(source.avatars),
    "Unsupported avatar source catalogue",
  );
  requireValue(
    source.avatars.length >= 10 && source.avatars.length <= 128,
    "Avatar catalogue must contain 10..128 entries",
  );
  requireValue(
    FALLBACK_IDS.every((id, i) => source.avatars[i]?.id === id),
    "The original ten fallback identities and order must remain stable",
  );
  const files = new Map<string, Uint8Array>();
  const imageInfo = new Map<string, ReturnType<typeof inspectThemeImage>>();
  for (const directory of readdirSync(sourceRoot, { withFileTypes: true })) {
    if (directory.name === "catalog.json" || directory.name.endsWith(".md"))
      continue;
    requireValue(
      directory.isDirectory() && ID.test(directory.name),
      "Unexpected avatar source directory",
    );
    for (const file of readdirSync(join(sourceRoot, directory.name), {
      withFileTypes: true,
    })) {
      requireValue(
        file.isFile() && FILE.test(file.name),
        "Avatar files must be versioned PNG or WebP regular files",
      );
      const path = `${directory.name}/${file.name}`;
      requireValue(
        path.length <= 160 && file.name.length <= 37,
        "Avatar version path is too long",
      );
      requireValue(
        lstatSync(join(sourceRoot, path)).size <= 1024 * 1024,
        "Avatar source exceeds its byte budget",
      );
      safeDirectory(dirname(join(output, path)));
      const bytes = readFileSync(join(sourceRoot, path));
      const info = inspectThemeImage(bytes);
      requireValue(
        ["png", "webp"].includes(info.format) &&
          path.endsWith(`.${info.format}`),
        "Avatar file extension must match its static image format",
      );
      requireValue(
        info.width === info.height && info.width <= 2048,
        "Avatars must be square and at most 2048px",
      );
      const publishedPath = join(output, path);
      if (existsSync(publishedPath)) {
        requireValue(
          !lstatSync(publishedPath).isSymbolicLink() &&
            readFileSync(publishedPath).equals(bytes),
          `Immutable avatar ${path} changed; publish a new version`,
        );
      }
      files.set(path, bytes);
      imageInfo.set(path, info);
    }
  }
  const seen = new Set<string>();
  const avatars: AvatarEntry[] = source.avatars.map(
    (row: Record<string, unknown>) => {
      requireValue(
        typeof row.id === "string" && ID.test(row.id) && !seen.has(row.id),
        "Invalid or duplicate avatar ID",
      );
      requireValue(
        typeof row.name === "string" &&
          row.name.length > 0 &&
          row.name.length <= 80 &&
          !/[\u0000-\u001f]/.test(row.name),
        "Invalid avatar name",
      );
      requireValue(
        typeof row.version === "string" &&
          row.version.length <= 32 &&
          VERSION.test(row.version),
        "Invalid avatar version",
      );
      requireValue(
        row.file === `${row.id}/${row.version}.png` ||
          row.file === `${row.id}/${row.version}.webp`,
        "Avatar path must match its identity and version",
      );
      const path = row.file as string;
      const bytes = files.get(path);
      const info = imageInfo.get(path);
      requireValue(bytes && info, "Declared avatar source is missing");
      seen.add(row.id);
      return {
        id: row.id,
        name: row.name,
        version: row.version,
        path,
        mime: `image/${info.format}` as AvatarEntry["mime"],
        bytes: bytes.length,
        sha256: sha256(bytes),
        width: info.width,
        height: info.height,
      };
    },
  );
  const index = Buffer.from(
    JSON.stringify(
      { format: "muqun-bot-avatar-index", schemaVersion: 1, avatars },
      null,
      2,
    ) + "\n",
  );
  requireValue(
    index.length <= MAX_INDEX,
    "Published avatar catalogue exceeds its byte budget",
  );
  // Persist old files too: older clients and selected avatars retain their immutable URL.
  for (const [path, bytes] of files) {
    const target = join(output, path);
    mkdirSync(dirname(target), { recursive: true });
    if (!existsSync(target)) writeFileSync(target, bytes, { flag: "wx" });
  }
  mkdirSync(output, { recursive: true });
  const temporary = join(output, `index.json.tmp-${process.pid}-${Date.now()}`);
  writeFileSync(temporary, index, { flag: "wx" });
  renameSync(temporary, join(output, "index.json"));
  return { avatars, files: files.size };
}

if (import.meta.main) {
  const result = buildAvatars(process.cwd());
  console.log(
    `Built ${result.avatars.length} shared Bot avatars; retained ${result.files} immutable source files`,
  );
}
