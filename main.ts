// Sofia's 26 November News Front Page — entrypoint (Node 22, stdlib only).
//
// The front page is drawn by render.py and stored beside this file as
// entry.png. This program checks that the file is a whole PNG inside the
// 1 MiB limit, then copies it to the harness output directory so the
// judge sees exactly those bytes. Copying a fixed file is deterministic:
// two runs write the same bytes.
//
// Run outside the grader with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1024 * 1024;

const here = new URL("./entry.png", import.meta.url);
const bytes = readFileSync(here);

if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
// IHDR chunk: width at bytes 16-19, height at bytes 20-23, big-endian.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(here, join(outDir, "entry.png"));
console.log(`copied entry.png (${statSync(here).size} bytes) to ${outDir}`);
