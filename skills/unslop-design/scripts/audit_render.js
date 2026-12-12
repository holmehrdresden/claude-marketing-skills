// unslop-design · audit_render.js — measured checks in a real browser.
// Usage: node audit_render.js /abs/path/page.html   (prints JSON)
// Needs Playwright (require('playwright')); set NODE_PATH to its node_modules if needed.
const { chromium } = require('playwright');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('file://' + process.argv[2]);
  await p.waitForTimeout(300);
  const res = await p.evaluate(() => {
    const out = { radius: [], contrast: [], tabular: [], primary_per_screen: 0 };
    const px = v => parseFloat(v) || 0;
    const name = el => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/)[0] : '');

    // 1. concentric radii: child radius should be about parent radius - inset
    document.querySelectorAll('*').forEach(par => {
      const cs = getComputedStyle(par), R = px(cs.borderTopLeftRadius);
      if (R < 8 || par.children.length === 0) return;
      const pr = par.getBoundingClientRect();
      [...par.children].forEach(ch => {
        const cc = getComputedStyle(ch), r = px(cc.borderTopLeftRadius);
        const cr = ch.getBoundingClientRect();
        const inset = Math.min(cr.left - pr.left, cr.top - pr.top);
        if (r < 2 || inset < 0 || inset > 40 || cr.width < 40) return;
        if (r >= Math.min(cr.width, cr.height) / 2 - 1 || /%/.test(cc.borderTopLeftRadius) || inset >= R) return; // circles, pills and floating children are fine
        const ideal = Math.max(0, R - inset);
        if (Math.abs(r - ideal) > 6 && r >= R - 1) out.radius.push(`${name(par)} r${R} > ${name(ch)} r${r} inset ${Math.round(inset)} (ideal ~${Math.round(ideal)})`);
      });
    });

    // 2. contrast of visible text (solid backgrounds only)
    const lum = c => { const m = c.match(/\d+(\.\d+)?/g); if (!m) return null; const [r, g, b] = m.slice(0, 3).map(v => { v = v / 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return { L: .2126 * r + .7152 * g + .0722 * b, a: m[3] === undefined ? 1 : +m[3] }; };
    const bgOf = el => { while (el) { const bg = getComputedStyle(el).backgroundColor; const l = lum(bg); if (getComputedStyle(el).backgroundImage !== 'none') return null; if (l && l.a > .9) return l.L; el = el.parentElement; } return 1; };
    const seen = new Set();
    document.querySelectorAll('p,li,span,a,small,td,label,h1,h2,h3,button').forEach(el => {
      if (!el.innerText || !el.innerText.trim() || el.offsetParent === null || el.closest('[aria-hidden="true"]')) return;
      const cs = getComputedStyle(el), fg = lum(cs.color), bg = bgOf(el);
      if (!fg || bg === null) return;
      const rc = el.getBoundingClientRect(), under = document.elementsFromPoint(rc.left + rc.width / 2, rc.top + rc.height / 2);
      if (under.some(u => /^(IMG|VIDEO|PICTURE|CANVAS)$/.test(u.tagName))) return; // text over media: check by eye
      const ratio = (Math.max(fg.L, bg) + .05) / (Math.min(fg.L, bg) + .05);
      const large = px(cs.fontSize) >= 24 || (px(cs.fontSize) >= 18.6 && +cs.fontWeight >= 700);
      if (ratio < (large ? 3 : 4.5)) { const k = name(el) + cs.color; if (!seen.has(k)) { seen.add(k); out.contrast.push(`${name(el)} ${ratio.toFixed(2)}:1 "${el.innerText.trim().slice(0, 30)}"`); } }
    });

    // 3. numbers that should be tabular (prices, stats, tables)
    document.querySelectorAll('td,[class*=price],[class*=stat],[class*=num],[data-count]').forEach(el => {
      if (el.children.length > 2) return;
      if (/\d/.test(el.innerText || '') && !/tabular-nums/.test(getComputedStyle(el).fontVariantNumeric)) out.tabular.push(`${name(el)} "${el.innerText.trim().slice(0, 20)}"`);
    });

    // 4. accent buttons in the first screen
    const btns = [...document.querySelectorAll('a,button')].filter(el => { const r = el.getBoundingClientRect(); return r.top < 900 && r.bottom > 0 && r.width > 60 && r.height >= 36; });
    const bgCount = {};
    btns.forEach(el => { const bg = getComputedStyle(el).backgroundColor; if (!/rgba\(0, 0, 0, 0\)|rgb\(255, 255, 255\)/.test(bg)) bgCount[bg] = (bgCount[bg] || 0) + 1; });
    out.primary_per_screen = Math.max(0, ...Object.values(bgCount));
    // 5. material on the first screen: share of the 1440x900 viewport covered by real photos/video
    const vw = innerWidth, vh = innerHeight; let photo = 0;
    [...document.querySelectorAll('img,video,picture,[style*="background-image"]')].forEach(el => {
      const r = el.getBoundingClientRect(); const src = (el.currentSrc || el.src || getComputedStyle(el).backgroundImage || '');
      if (/\.svg|data:image\/svg|gradient/.test(src) || r.width < 200 || r.height < 150) return;
      const w = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)), h = Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
      photo += w * h;
    });
    out.photo_share = Math.min(1, photo / (vw * vh));
    out.page_height = document.documentElement.scrollHeight;
    out.big_images = [...document.images].filter(i => i.getBoundingClientRect().width > 300 && !/\.svg/.test(i.currentSrc || i.src)).length;

    // 6. SaaS card kit: rounded blocks with soft shadow
    const clickable = el => el.closest('a,button,label,form,summary') || el.querySelector('input,select,textarea');
    out.card_kit = [...document.querySelectorAll('body *')].filter(el => { const c = getComputedStyle(el), r = el.getBoundingClientRect(); return !clickable(el) && r.width > 150 && r.height > 100 && px(c.borderTopLeftRadius) >= 12 && c.boxShadow !== 'none'; }).length;
    out.caps_heads = [...document.querySelectorAll('h1,h2,h3')].filter(h => getComputedStyle(h).textTransform === 'uppercase' && h.getBoundingClientRect().width > 0).length;
    const visBorder = c => ['Top','Right','Bottom','Left'].filter(s => px(c['border'+s+'Width']) > 0 && c['border'+s+'Style'] !== 'none' && !/rgba\(.*,\s*0\)$/.test(c['border'+s+'Color'])).length;
    out.bordered_cards = [...document.querySelectorAll('body *')].filter(el => { const c = getComputedStyle(el), r = el.getBoundingClientRect();
      if (/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)) return r.width > 0 && visBorder(c) >= 3;
      return r.width > 120 && r.width < 700 && r.height > 60 && r.height < 800 && visBorder(c) >= 3 && el.querySelector('img,h2,h3,h4,b,strong,svg'); }).length;
    const topEl = [...document.querySelectorAll('body *')].find(el => { const r = el.getBoundingClientRect(); return r.top >= -1 && r.top <= 2 && r.height >= 22 && r.height <= 50 && r.width > innerWidth * .9 && el.innerText.trim() && !el.querySelector('nav') && !el.closest('header,nav'); });
    out.top_bar = topEl ? topEl.innerText.trim().replace(/\s+/g, ' ').slice(0, 80) : null;

    // 7. type stack of headings and body
    const fam = el => el ? getComputedStyle(el).fontFamily.split(',')[0].replace(/["']/g, '').trim() : '';
    out.fonts = [...new Set([fam(document.querySelector('h1')), fam(document.querySelector('h2')), fam(document.querySelector('p')), fam(document.body)].filter(Boolean))];

    // 8. page colours: body background + most used button background
    out.body_bg = getComputedStyle(document.body).backgroundColor;
    out.accent = Object.entries(bgCount).sort((a, b) => b[1] - a[1]).map(x => x[0])[0] || '';

    out.radius = out.radius.slice(0, 10); out.contrast = out.contrast.slice(0, 10); out.tabular = out.tabular.slice(0, 10);
    return out;
  });
  console.log(JSON.stringify(res));
  await b.close();
})();
