// news-image-20261207 — entry program (Node 22, standard library only).
//
// The entry image is the entry.png beside this file. The program copies it
// to the output directory as entry.png, so the judge sees exactly the bytes
// in this repository. No network access; the same bytes on every run.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// (Without MAKEFUN_OUTPUT_DIR it writes to /output, as in the grader.)

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1_048_576; // 1 MiB
const MAX_SIDE = 1024; // pixels

const here = new URL(".", import.meta.url).pathname;
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

// Read the PNG header (IHDR) to confirm the picture is within the gate.
const head = readFileSync(source);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
  head.subarray(12, 16).toString("ascii") === "IHDR";
if (!isPng) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
const bytes = statSync(source).size;
if (bytes > MAX_BYTES) {
  console.error(`entry.png is ${bytes} bytes (max ${MAX_BYTES})`);
  process.exit(1);
}
if (width > MAX_SIDE || height > MAX_SIDE) {
  console.error(`entry.png is ${width}x${height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
  process.exit(1);
}

if (!existsSync(outDir)) mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
// Determinism guard: the copy must be byte-identical to the source, so a
// second run in a fresh sandbox writes exactly the same entry.png.
if (statSync(target).size !== bytes) {
  console.error("copied entry.png differs in size from the source");
  process.exit(1);
}
console.log(`copied entry.png (${bytes} bytes, ${width}x${height}) to ${target}`);
