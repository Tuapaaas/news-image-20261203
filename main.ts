// news-image-20261203 — entrypoint.
// Copies the pre-rendered front page (entry.png, drawn by render.py)
// into the grader's output directory as /output/entry.png.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dest = join(outDir, "entry.png");

if (!existsSync(src)) {
  console.error(`error: ${src} not found`);
  process.exit(1);
}

// The entry must be a whole PNG: check its 8-byte signature first.
const header = readFileSync(src).subarray(0, 8);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!header.equals(pngMagic)) {
  console.error(`error: ${src} is not a PNG file`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);

const srcSize = statSync(src).size;
const destSize = statSync(dest).size;
if (destSize !== srcSize) {
  console.error(
    `error: truncated copy: ${dest} is ${destSize} bytes, expected ${srcSize}`,
  );
  process.exit(1);
}

console.log(`copied ${dest} (${destSize} bytes)`);
