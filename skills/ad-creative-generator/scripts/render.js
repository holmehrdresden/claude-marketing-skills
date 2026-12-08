// Renders every .html file in a job folder to PNG + JPG.
// Usage: node render.js <job-dir> [width] [height]
// Default 1080x1350 (feed 4:5). Stories/Reels: 1080 1920.
// The job folder contains: *.html, base.css, img/ and node_modules/@fontsource/* (see setup.sh).
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2] || '.');
  const w = +(process.argv[3] || 1080), h = +(process.argv[4] || 1350);
  const out = path.join(dir, 'out'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    await p.goto('file://' + path.join(dir, f));
    await p.addStyleTag({ content: `html,body{width:${w}px!important;height:${h}px!important}` });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const png = path.join(out, f.replace('.html', '.png'));
    await p.screenshot({ path: png });
    await p.screenshot({ path: png.replace('.png', '.jpg'), type: 'jpeg', quality: 86 });
    console.log(png);
  }
  await b.close();
})();
