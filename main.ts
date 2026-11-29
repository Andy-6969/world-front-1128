import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

// The 28 November 2026 front page is drawn ahead of time by tools/render.ps1
// and committed as entry.png. The contest run (offline) copies those bytes, so
// both runs write the same image.
const image = readFileSync(new URL('./entry.png', import.meta.url));
const png = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
if (!image.subarray(0, 8).equals(png)) {
  throw new Error('entry.png is not a PNG');
}
const width = image.readUInt32BE(16);
const height = image.readUInt32BE(20);
if (width > 1024 || height > 1024 || image.length > 1024 * 1024) {
  throw new Error(`entry.png breaks the limits: ${width}x${height}, ${image.length} bytes`);
}

const output = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(output, { recursive: true });
writeFileSync(join(output, 'entry.png'), image);
console.log(`wrote ${join(output, 'entry.png')} (${image.length} bytes, ${width}x${height})`);
