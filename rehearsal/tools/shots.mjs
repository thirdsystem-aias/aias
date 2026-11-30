// Rehearsal lane B: AIAS 6.0 Preview study page (SYNTHETIC rehearsal build) at phone and desktop widths
import { chromium } from '/Users/pablou/aias/_worktrees/rehearsal-site-preview-6.0/node_modules/@playwright/test/index.mjs';
const out = '/Users/pablou/aias/_worktrees/_runner_tmp/r1129_reh/shots/';
const base = 'http://localhost:47392';
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
const res = [];
for (const [name, o] of [['1280', { viewport: { width: 1280, height: 900 } }],
                         ['390', { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }]]) {
  const ctx = await b.newContext({ reducedMotion: 'reduce', ...o });
  for (const [tag, path] of [['study', '/studies/aias-6-0-preview/'], ['studies', '/studies/'], ['methodology', '/methodology/']]) {
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', (e) => errs.push(String(e)));
    const r = await p.goto(base + path, { waitUntil: 'networkidle' });
    await p.waitForTimeout(800);
    const sideways = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    if (tag === 'studies') {
      const card = p.getByText('SYNTHETIC REHEARSAL').first();
      await card.scrollIntoViewIfNeeded().catch(() => {});
      await p.screenshot({ path: `${out}${tag}-${name}.png` });
    } else if (tag === 'methodology') {
      const g = p.getByText('All parts').first();
      await g.scrollIntoViewIfNeeded().catch(() => {});
      await p.screenshot({ path: `${out}${tag}-${name}.png` });
    } else {
      await p.screenshot({ path: `${out}${tag}-${name}-full.png`, fullPage: true });
    }
    res.push({ name, tag, status: r && r.status(), sideways, height: h, errors: errs.slice(0, 5) });
    await p.close();
  }
  await ctx.close();
}
await b.close();
console.log(JSON.stringify(res, null, 1));
