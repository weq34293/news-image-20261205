// News-image entry: the front page for Saturday 5 December 2026 is drawn
// by draw.py into entry.png beside this file, and this program copies it to
// /output/entry.png. The copy is byte-for-byte, so the two sandbox runs
// always write the same bytes.
//
// Outside the sandbox, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(OUT_DIR, "entry.png");

copyFileSync(SRC, DEST);

// Local sanity check only: the gate refuses pictures over 1 MiB or over
// 1024x1024, so warn on stderr when the file is past a limit instead of
// failing silently. The gate itself still has the final word.
const bytes = statSync(DEST).size;
const head = readFileSync(DEST).subarray(0, 32);
const isPng =
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
const width = isPng ? head.readUInt32BE(16) : 0;
const height = isPng ? head.readUInt32BE(20) : 0;
if (!isPng) console.error("entry.png is not a PNG");
if (bytes > 1048576) console.error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}
// The gate also wants a whole PNG: its last 12 bytes must be the IEND chunk.
const tail = readFileSync(DEST).subarray(-12);
const isWhole =
  tail[0] === 0 && tail[1] === 0 && tail[2] === 0 && tail[3] === 0 &&
  tail[4] === 0x49 && tail[5] === 0x45 && tail[6] === 0x4e && tail[7] === 0x44;
if (!isWhole) console.error("entry.png does not end with an IEND chunk");
