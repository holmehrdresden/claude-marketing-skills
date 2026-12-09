// Screenshots a built landing page the way visitors see it.
// Usage: node shoot.js <page.html or folder> [out-dir]
// Writes desktop-full.png (1440 wide), mobile-full.png (390 wide), mobile-first-screen.png and
// desktop-first-screen.png. Look at all four before delivering.
const path = require('path'), fs = require('fs');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright')); }
(async () => {
  let page = path.resolve(process.argv[2] || 'index.html');
  if (fs.statSync(page).isDirectory()) page = path.join(page, 'index.html');
  const out = path.resolve(process.argv[3] || path.join(path.dirname(page), 'shots'));
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const [name, vp, mobile] of [['desktop', { width: 1440, height: 900 }, false], ['mobile', { width: 390, height: 844 }, true]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: mobile ? 2 : 1, isMobile: mobile, hasTouch: mobile });
    const p = await ctx.newPage();
    await p.goto('file://' + page);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(out, name + '-first-screen.png') });
    await p.evaluate(async () => {
      document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; i.decoding = 'sync'; });
      for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 80)); }
      await Promise.all(Array.from(document.images).map(i => (i.complete ? Promise.resolve() : new Promise(r => { i.onload = i.onerror = r; })).then(() => i.decode().catch(() => {}))));
      scrollTo(0, 0);
    });
    await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(out, name + '-full.png'), fullPage: true });
    await ctx.close();
  }
  await b.close();
  console.log('screenshots in', out);
})();
