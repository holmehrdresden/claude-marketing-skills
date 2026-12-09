// Reads a client's corporate design from their live website (rendered, not guessed).
// Usage: node extract_brand.js https://example.com [out-dir]
// Writes brand-raw.json (everything measured) and brand.css (a first draft of the tokens) and a
// screenshot of the site. Review the draft: pick roles by hand where the numbers are ambiguous.
const fs = require('fs'), path = require('path');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright')); }

const url = process.argv[2];
const out = path.resolve(process.argv[3] || 'brand');
if (!url) { console.error('usage: node extract_brand.js <url> [out-dir]'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 }, locale: 'de-DE' });
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
  await p.waitForTimeout(2500);
  for (const t of ['Ablehnen', 'Alle ablehnen', 'Nur notwendige', 'Nur essenzielle', 'Reject all', 'Decline']) {
    try { const bt = p.getByRole('button', { name: t }); if (await bt.count()) { await bt.first().click({ timeout: 1500 }); break; } } catch (e) {}
  }
  await p.waitForTimeout(800);
  await p.screenshot({ path: path.join(out, 'site.png') });

  const data = await p.evaluate(() => {
    const rgb = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(',').map(s => parseFloat(s)); if (v.length === 4 && v[3] === 0) return null; return '#' + v.slice(0, 3).map(x => Math.round(x).toString(16).padStart(2, '0')).join(''); };
    const pick = (sel) => { const e = document.querySelector(sel); if (!e) return null; const s = getComputedStyle(e); return { text: (e.innerText || '').trim().slice(0, 80), font: s.fontFamily, size: s.fontSize, weight: s.fontWeight, lh: s.lineHeight, ls: s.letterSpacing, tt: s.textTransform, color: rgb(s.color), bg: rgb(s.backgroundColor), radius: s.borderRadius, pad: s.padding }; };
    // CSS custom properties on :root
    const vars = {};
    for (const sh of Array.from(document.styleSheets)) { let rules; try { rules = sh.cssRules; } catch (e) { continue; } for (const r of Array.from(rules || [])) { if (r.selectorText === ':root' && r.style) { for (const n of Array.from(r.style)) if (n.startsWith('--')) vars[n] = r.style.getPropertyValue(n).trim(); } } }
    // colour weights: backgrounds by painted area, text colours by count, CTA colours separately
    const bgArea = {}, textCount = {}, ctaBg = {};
    const all = Array.from(document.querySelectorAll('body *')).slice(0, 4000);
    for (const e of all) {
      const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
      const s = getComputedStyle(e);
      const bg = rgb(s.backgroundColor); if (bg) bgArea[bg] = (bgArea[bg] || 0) + r.width * r.height;
      if (e.childNodes.length && Array.from(e.childNodes).some(n => n.nodeType === 3 && n.textContent.trim())) { const c = rgb(s.color); if (c) textCount[c] = (textCount[c] || 0) + 1; }
      const isCta = e.matches('button, a.btn, a[class*=button], a[class*=btn], [role=button], input[type=submit]');
      if (isCta && bg) ctaBg[bg] = (ctaBg[bg] || 0) + 1;
    }
    const top = (o, n) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n).map(x => x[0]);
    const sat = h => { const v = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255); return Math.max(...v) - Math.min(...v); };
    const ctaSorted = Object.entries(ctaBg).sort((a, b) => (sat(b[0]) > .25) - (sat(a[0]) > .25) || b[1] - a[1]).map(x => x[0]);
    const fonts = Array.from(document.fonts || []).filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g, '') + ' ' + f.weight);
    const logo = document.querySelector('header img, [class*=logo] img, img[alt*=logo i], a[href="/"] img, header svg');
    return {
      url: location.href, title: document.title, lang: document.documentElement.lang,
      vars, fonts: Array.from(new Set(fonts)),
      body: pick('body'), h1: pick('h1'), h2: pick('h2'), h3: pick('h3'), p: pick('main p, p'), link: pick('main a, a'),
      button: (() => { const c = Array.from(document.querySelectorAll('button, a.btn, a[class*=button], a[class*=btn], [role=button], input[type=submit]')).find(e => { const s = getComputedStyle(e); const r = e.getBoundingClientRect(); return r.width > 40 && r.height > 24 && rgb(s.backgroundColor) && (e.innerText || e.value || '').trim(); }); if (!c) return null; c.setAttribute('data-eb', '1'); return pick('[data-eb]'); })(), input: pick('input[type=text], input[type=email], input:not([type])'),
      header: pick('header'), footer: pick('footer'),
      backgrounds: top(bgArea, 6), textColors: top(textCount, 5), ctaColors: ctaSorted.slice(0, 4),
      logo: logo ? (logo.tagName === 'IMG' ? logo.currentSrc || logo.src : 'inline-svg') : null,
      sampleText: Array.from(document.querySelectorAll('h1, h2, p')).slice(0, 14).map(e => e.innerText.trim()).filter(Boolean)
    };
  });
  await b.close();
  fs.writeFileSync(path.join(out, 'brand-raw.json'), JSON.stringify(data, null, 2));

  const fam = s => (s || '').split(',')[0].replace(/["']/g, '').trim();
  const bgs = data.backgrounds, txt = data.textColors;
  const accent = data.ctaColors[0] || '#TBD';
  const css = `/* Draft generated from ${data.url}. Check every role before building. */
:root{
  --font-head:"${fam(data.h1 && data.h1.font) || fam(data.body.font)}"; --font-body:"${fam(data.body.font)}";
  --head-weight:${(data.h1 && data.h1.weight) || 700}; --head-track:${data.h1 && data.h1.ls !== 'normal' ? data.h1.ls : '-.02em'}; --head-case:${(data.h1 && data.h1.tt) || 'none'};
  --bg:${bgs[0] || '#ffffff'}; --bg-2:${bgs[1] || '#f5f5f5'}; --surface:#ffffff;
  --ink:${txt[0] || '#111111'}; --ink-2:${txt[1] || '#555555'}; --line:#dddddd;
  --dark:${bgs.find(c => parseInt(c.slice(1, 3), 16) < 60) || txt[0] || '#111111'}; --on-dark:#ffffff; --on-dark-2:#bbbbbb;
  --accent:${accent}; --accent-ink:#TBD; /* text on accent: pick the one with contrast >= 4.5 */
  --r:${(data.button && data.button.radius) || '12px'}; --r-s:10px; --r-btn:${(data.button && data.button.radius) || '999px'};
}
/* fonts seen: ${data.fonts.join(', ')} | logo: ${data.logo} */
`;
  fs.writeFileSync(path.join(out, 'brand.css'), css);
  console.log('wrote', path.join(out, 'brand-raw.json'), 'and brand.css draft');
  console.log('backgrounds', bgs.join(' '), '| text', txt.join(' '), '| cta', data.ctaColors.join(' '));
  console.log('fonts', data.fonts.slice(0, 8).join(', '));
})();
