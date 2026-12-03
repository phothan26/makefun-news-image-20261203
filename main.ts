// THE WORLD — Thursday 3 December 2026 (make.fun news-image-20261203).
// A front page drawn once by draw.py and shipped as entry.png beside this file.
// This program only copies that image to the grader's output directory, then
// checks the copy against the gate's limits and says so on stderr when it is past
// one of them. It takes no input, makes no network calls, and writes the same
// bytes on every run.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const DEST = join(OUT_DIR, "entry.png");

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);

// The gate refuses a picture over 1 MiB, over 1024x1024, or not a PNG at all.
// This entry is 1024x1024 and far under the cap, so these lines stay silent;
// they are here so a bad image is caught loudly before it ever reaches the gate.
const bytes = readFileSync(DEST);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngMagic.every((b, i) => bytes[i] === b);
const width = isPng ? bytes.readUInt32BE(16) : 0;
const height = isPng ? bytes.readUInt32BE(20) : 0;
if (!isPng) console.error("entry.png is not a PNG file");
if (bytes.length > 1048576) console.error(`entry.png is ${bytes.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024) console.error(`entry.png is ${width}x${height} (max 1024x1024)`);
if (!existsSync(DEST)) console.error("entry.png was not written to the output directory");
