// A news-image-daily entry (Node 22, standard library only): the poster
// entry.png beside this file is copied to /output/entry.png. The poster sums
// up the world news of Thursday 3 December 2026: Huang's Senate hearing on
// Nvidia chips smuggled into China, the Kyiv mall strike on its third day,
// Kim Jong Un ending his first state visit to China, the US blockade of
// Iranian ports, 500 troops deploying to Gaza, and the Senate passing the
// Epstein disclosure act.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const src = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dst = join(outDir, "entry.png");

copyFileSync(src, dst);

// The gate's limits, checked here so a local run shows a problem before the
// entry is submitted: at most 1 MiB and at most 1024 by 1024 pixels, a whole
// PNG or JPEG by its first bytes. The program copies entry.png either way
// and reports on stderr when it is past a limit.
const size = statSync(src).size;
const dims = pngOrJpegSize(readFileSync(src));
const problems: string[] = [];
if (size > 1048576) problems.push(`entry.png is ${size} bytes (max 1048576)`);
if (dims === null) problems.push("entry.png is neither a PNG nor a JPEG");
else if (dims.w > 1024 || dims.h > 1024)
  problems.push(`entry.png is ${dims.w}x${dims.h} pixels (max 1024x1024)`);
if (problems.length > 0) {
  console.error(
    `main.ts: copied entry.png (${size} bytes), but the gate refuses it:`
  );
  for (const p of problems) console.error(`  ${p}`);
}

/** A PNG's or a JPEG's width and height from its first bytes, else null. */
function pngOrJpegSize(b: Buffer): { w: number; h: number } | null {
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngSig.every((v, i) => b[i] === v))
    return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff)
    return null;
  // A JPEG: walk its segments to the first frame header (SOF0-SOF15,
  // skipping DHT, JPG and DAC).
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1];
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc)
      return { w: b.readUInt16BE(at + 7), h: b.readUInt16BE(at + 5) };
    else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + b.readUInt16BE(at + 2);
  }
  return null;
}
