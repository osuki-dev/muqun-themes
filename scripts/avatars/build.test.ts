import { afterEach, expect, test } from "bun:test";
import {
  cpSync,
  mkdtempSync,
  readFileSync,
  rmSync,
  symlinkSync,
  writeFileSync,
  existsSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { createHash } from "node:crypto";
import { buildAvatars } from "./build";

const roots: string[] = [];
afterEach(() => {
  for (const path of roots.splice(0))
    rmSync(path, { recursive: true, force: true });
});
function fixture() {
  const root = mkdtempSync(join(tmpdir(), "muqun-avatars-"));
  roots.push(root);
  cpSync(join(import.meta.dir, "../../avatars"), join(root, "avatars"), {
    recursive: true,
  });
  return root;
}
function update(root: string, transform: (catalog: any) => void) {
  const path = join(root, "avatars/catalog.json");
  const data = JSON.parse(readFileSync(path, "utf8"));
  transform(data);
  writeFileSync(path, JSON.stringify(data));
}

test("publishes exact portrait bytes and refuses a same-version edit before changing the index", () => {
  const root = fixture();
  const first = buildAvatars(root);
  const output = join(root, "dist/bot-avatars");
  const index = readFileSync(join(output, "index.json"));
  for (const entry of first.avatars) {
    const data = readFileSync(join(output, entry.path));
    expect(data.equals(readFileSync(join(root, "avatars", entry.path)))).toBe(
      true,
    );
    expect(createHash("sha256").update(data).digest("hex")).toBe(entry.sha256);
  }
  const source = join(root, "avatars/home/1.0.0.webp");
  writeFileSync(source, readFileSync(join(root, "avatars/work/1.0.0.webp")));
  expect(() => buildAvatars(root)).toThrow("Immutable avatar");
  expect(readFileSync(join(output, "index.json")).equals(index)).toBe(true);
});

test("new versions retain the previous immutable portrait and stable fallback identities", () => {
  const root = fixture();
  buildAvatars(root);
  const previous = readFileSync(join(root, "dist/bot-avatars/home/1.0.0.webp"));
  writeFileSync(
    join(root, "avatars/home/1.1.0.webp"),
    readFileSync(join(root, "avatars/work/1.0.0.webp")),
  );
  update(root, (c) => {
    c.avatars[0].version = "1.1.0";
    c.avatars[0].file = "home/1.1.0.webp";
  });
  expect(buildAvatars(root).avatars[0]?.version).toBe("1.1.0");
  expect(
    readFileSync(join(root, "dist/bot-avatars/home/1.0.0.webp")).equals(
      previous,
    ),
  ).toBe(true);
  update(root, (c) => c.avatars.reverse());
  expect(() => buildAvatars(root)).toThrow("fallback identities");
});

test("invalid sources and symlinks cannot produce a partial catalogue or escape its output", () => {
  for (const mode of [
    "path",
    "duplicate",
    "truncated",
    "symlink",
    "output-link",
  ]) {
    const root = fixture();
    if (mode === "path")
      update(root, (c) => {
        c.avatars[0].file = "../secret.webp";
      });
    if (mode === "duplicate") update(root, (c) => c.avatars.push(c.avatars[0]));
    if (mode === "truncated")
      writeFileSync(join(root, "avatars/home/1.0.0.webp"), "RIFF");
    if (mode === "symlink") {
      rmSync(join(root, "avatars/home/1.0.0.webp"));
      symlinkSync("../work/1.0.0.webp", join(root, "avatars/home/1.0.0.webp"));
    }
    if (mode === "output-link")
      symlinkSync(join(root, "avatars"), join(root, "dist"));
    expect(() => buildAvatars(root)).toThrow();
    expect(existsSync(join(root, "dist/bot-avatars/index.json"))).toBe(false);
  }
});
