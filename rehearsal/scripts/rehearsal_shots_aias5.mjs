// Rehearsal only (not committed): screenshots of the AIAS 5.0 study page and the Studies list, desktop and phone.
import { chromium } from '@playwright/test';
const OUT = process.argv[2];
const base = 'http://localhost:4414';
const browser = await chromium.launch({ executablePath: process.env.PW_CHROME });
const pages = [['study', '/studies/aias-5-0/'], ['studies', '/studies/'], ['methodology', '/methodology/']];
for (const [w, h, tag] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: "reduce" });
  for (const [name, url] of pages) {
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(base + url, { waitUntil: 'networkidle' });
    for (let y = 0; y < 6000; y += 300) { await p.mouse.wheel(0, 300); await p.waitForTimeout(60); } await p.waitForTimeout(400);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    await p.screenshot({ path: `${OUT}/${name}_${tag}.png`, fullPage: name === 'study' });
    console.log(name, tag, 'scrollWidth', sw, 'viewport', w, sw > w ? 'HORIZONTAL SCROLL' : 'ok', 'console errors', errs.length, errs.slice(0, 2).join(' | '));
    await p.close();
  }
  await ctx.close();
}
await browser.close();
