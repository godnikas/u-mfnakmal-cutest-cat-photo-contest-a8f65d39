// Cutest Cat Photo Contest — "Milo says hi!"
//
// Entrypoint: the entry image is pre-rendered by draw.py (a deterministic
// PIL illustration of an original kitten, 1024x1024 PNG). This program
// copies that image into MAKEFUN_OUTPUT_DIR (default "/output") and
// validates the copy before finishing: PNG magic bytes, 1024x1024
// dimensions, and at most 1 MiB, matching the competition gate.
//
// The grading sandbox has no Python or PIL, so this entrypoint does the
// whole job in Node with no subprocesses, no network, and no randomness:
// the output is byte-identical on every run.

import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1_048_576; // 1 MiB, the gate limit
const SIDE = 1024; // the gate requires exactly 1024 by 1024 pixels

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

if (!existsSync(source)) {
  console.error(`source image missing: ${source}`);
  console.error("render it first with: python3 draw.py");
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, dest);

const bytes = readFileSync(dest);
if (bytes.length < 8 || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  console.error("output is not a PNG file: bad magic bytes");
  process.exit(1);
}
if (bytes.length > MAX_BYTES) {
  console.error(
    `output too large: ${bytes.length} bytes exceeds ${MAX_BYTES} bytes`,
  );
  process.exit(1);
}

if (bytes.length < 24) {
  console.error("output is not a complete PNG file: too short for IHDR");
  process.exit(1);
}
// PNG dimensions live in the IHDR chunk: width at bytes 16-19, height at
// bytes 20-23, both big-endian uint32. Bytes 12-15 must spell "IHDR".
if (bytes.subarray(12, 16).toString("ascii") !== "IHDR") {
  console.error("output is not a PNG file: first chunk is not IHDR");
  process.exit(1);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== SIDE || height !== SIDE) {
  console.error(`output is ${width}x${height}, expected ${SIDE}x${SIDE}`);
  process.exit(1);
}

console.log(`output: ${dest}`);
console.log(`size: ${bytes.length} bytes (${width}x${height} PNG)`);
console.log("entry: Milo says hi! — original kitten illustration");
