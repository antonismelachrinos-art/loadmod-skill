#!/usr/bin/env node
// Render an HTML file to a PNG so a layout can be looked at, not only reasoned about.
//
// Usage:
//   node screenshot.mjs page.html out.png [width] [height]
//   node screenshot.mjs page.html out.png 320 700 --grey     also writes out-grey.png
//
// Needs the "playwright" package and a Chromium or Chrome browser. If either is missing,
// the script says so and exits with code 2; carry on without a render and say that the
// result was not rendered.
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { createRequire } from 'node:module';

const args = process.argv.slice(2);
if (args.includes('--help') || args.includes('-h')) {
  console.log('Usage: node screenshot.mjs page.html out.png [width] [height] [--grey]');
  process.exit(0);
}
const grey = args.includes('--grey');
const [input, output, w = '390', h = '844'] = args.filter(a => a !== '--grey');
if (!input || !output) {
  console.error('Usage: node screenshot.mjs page.html out.png [width] [height] [--grey]');
  process.exit(2);
}

let chromium;
try {
  ({ chromium } = await import('playwright'));
} catch {
  try {
    // Falls back to a globally installed copy (NODE_PATH), which ESM import does not search.
    ({ chromium } = createRequire(import.meta.url)('playwright'));
  } catch { /* handled below */ }
}
if (!chromium) {
  console.error('Not rendered: the "playwright" package is not installed.');
  process.exit(2);
}

let browser;
try {
  browser = await chromium.launch();
} catch {
  try {
    browser = await chromium.launch({ channel: 'chrome', args: ['--no-sandbox'] });
  } catch {
    console.error('Not rendered: no Chromium or Chrome browser could be started.');
    process.exit(2);
  }
}

const page = await browser.newPage({ viewport: { width: Number(w), height: Number(h) }, deviceScaleFactor: 2 });
await page.goto(pathToFileURL(resolve(input)).href);
await page.screenshot({ path: output, fullPage: true });
console.log('Wrote ' + output);
if (grey) {
  await page.addStyleTag({ content: 'html { filter: grayscale(1); }' });
  const greyPath = output.replace(/\.png$/i, '') + '-grey.png';
  await page.screenshot({ path: greyPath, fullPage: true });
  console.log('Wrote ' + greyPath);
}
await browser.close();
