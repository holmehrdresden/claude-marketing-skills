#!/usr/bin/env python3
"""Audit a page for AI-design tells (references/tells.md) and craft errors.

Usage:
  python3 audit.py page.html [--render] [--json]

Static checks read the HTML and every inline/linked local CSS file.
--render also opens the page in Chromium (Playwright via scripts/audit_render.js)
and measures nested-radius mismatches, low-contrast text, numbers without
tabular-nums and primary buttons per screen.

Score: H = 3, M = 2, L = 1 per tell. Target after an unslop pass: <= 4 and no H.
"""
import json, os, re, subprocess, sys
from html.parser import HTMLParser

SEV = {"H": 3, "M": 2, "L": 1}
HITS = []


def hit(no, name, sev, detail):
    HITS.append({"tell": no, "name": name, "sev": sev, "detail": detail})


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.text, self.els, self.css_links, self.styles = [], [], [], [], []
        self._in_style = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.els.append((tag, a, len(self.text)))
        if tag == "link" and "stylesheet" in (a.get("rel") or ""):
            self.css_links.append(a.get("href", ""))
        if tag == "style":
            self._in_style = True
        if tag not in ("br", "img", "input", "meta", "link", "hr", "source", "path", "circle", "rect", "use"):
            self.stack.append((tag, a))

    def handle_endtag(self, tag):
        if tag == "style":
            self._in_style = False
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self._in_style:
            self.styles.append(data)
            return
        if self.stack and self.stack[-1][0] in ("script",):
            return
        tags = [t for t, _ in self.stack]
        self.text.append((tags, data, [a.get("class", "") for _, a in self.stack]))


def hexes(css):
    for m in re.finditer(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", css):
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        yield tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def is_cream(rgb):
    r, g, b = rgb
    return r >= 235 and g >= 225 and 200 <= b <= 236 and r - b >= 10 and r >= g >= b


def hue(rgb):
    r, g, b = [x / 255 for x in rgb]
    mx, mn = max(r, g, b), min(r, g, b)
    if mx == mn:
        return None, 0
    d = mx - mn
    if mx == r:
        h = ((g - b) / d) % 6
    elif mx == g:
        h = (b - r) / d + 2
    else:
        h = (r - g) / d + 4
    return h * 60, d / (mx + 1e-9)


def static_audit(path):
    src = open(path, encoding="utf-8", errors="ignore").read()
    p = P()
    p.feed(src)
    css = "\n".join(p.styles)
    base = os.path.dirname(os.path.abspath(path))
    for href in p.css_links:
        f = os.path.join(base, href.split("?")[0])
        if os.path.exists(f) and "tokens.css" not in f and "motion.css" not in f:
            css += "\n" + open(f, encoding="utf-8", errors="ignore").read()
    style_attrs = " ".join(a.get("style", "") for _, a, _ in p.els)
    allcss = css + "\n" + style_attrs
    body_text = " ".join(d for _, d, _ in p.text)
    low = body_text.lower()
    classes = " ".join(a.get("class", "") for _, a, _ in p.els).lower()

    # 1 everything in a card
    cards = len(re.findall(r"(?<![\w-])card(?![\w-])|(?<![\w-])card--", classes))
    # clickable teaser cards (<a class="card">) are fine (confirmed in review); count only static ones
    linked = len(re.findall(r'<a\b[^>]*class="[^"]*(?<![\w-])card(?![\w-])', src))
    cards -= linked
    if cards >= 9:
        hit(1, "Everything in a card", "H", f"{cards} card elements")
    # 2 three icon cards in a row
    three = [sel for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", allcss)
             if re.search(r"grid-template-columns:\s*repeat\(\s*(3|var\(--n,\s*3\))", body) and re.search(r"card|feature|benefit|service|usp|grid", sel, re.I)]
    if three and re.search(r"(icon|ico)\b", classes) and cards >= 3:
        hit(2, "Three icon cards in a row", "H", "3-column grid with icon cards")
    # 3 pill above headline
    for i, (tag, a, _) in enumerate(p.els):
        if tag == "h1":
            prev = [e for e in p.els[max(0, i - 6):i] if e[0] not in ("svg", "path", "br")]
            if any(re.search(r"pill|badge|chip|tag|announce", e[1].get("class", "")) for e in prev[-3:]):
                hit(3, "Pill above the headline", "M", "badge/pill right before <h1>")
            break
    # 4 eyebrows
    eb = len(re.findall(r"eyebrow|kicker|overline|pre-?title|section-label", classes))
    if eb >= 3:
        hit(4, "Eyebrows on every section", "M", f"{eb} eyebrow labels")
    # 5 numbered sections
    nums = re.findall(r"(?:^|\s)0[1-9](?:\s|/|\.|$)", body_text)
    if len(nums) >= 3:
        hit(5, "Numbered sections as decoration", "L", f"{len(nums)} labels like 01/02/03")
    # 10 one italic word in headline
    for tags, d, _ in p.text:
        if any(t in ("h1", "h2") for t in tags) and any(t in ("em", "i") for t in tags) and 0 < len(d.split()) <= 2:
            hit(10, "Italic word in the headline", "H", f"'{d.strip()}'")
            break
    # 11 trend fonts
    fonts = re.findall(r"Instrument Serif|Geist|Space Grotesk|Fraunces", allcss + src)
    if fonts:
        hit(11, "Trend font as default", "M", ", ".join(sorted(set(fonts))))
    # 12 mono as decoration
    mono_rules = len(re.findall(r"font-family:[^;]*mono", allcss, re.I))
    if mono_rules >= 3 and "<code" not in src and "<pre" not in src:
        hit(12, "Monospace as decoration", "M", f"{mono_rules} mono rules, no code on the page")
    # 15 gradient text
    if re.search(r"background-clip:\s*text", allcss):
        hit(15, "Gradient text", "M", "background-clip: text")
    # 17 cream backgrounds
    bgs = re.findall(r"background(?:-color)?:\s*([^;]+)", allcss)
    cream = [c for b in bgs for c in hexes(b) if is_cream(c)]
    if cream:
        hit(17, "Cream background", "M", "#%02X%02X%02X" % cream[0])
    # 18 purple gradients
    for g in re.findall(r"(?:linear|radial|conic)-gradient\(([^;]+)", allcss):
        hs = [hue(c) for c in hexes(g)]
        if any(h is not None and 235 <= h <= 295 and s > .3 for h, s in hs):
            hit(18, "Purple/indigo gradient", "H", g[:60])
            break
    # 19 blurry glows
    if re.search(r"filter:\s*blur\(\s*([4-9]\d|\d{3})px", allcss) or re.search(r"glow|blob|aurora|orb\b", classes):
        hit(19, "Blurry glow behind the hero", "H", "blur() >= 40px or glow/blob elements")
    # 20 glassmorphism
    if re.search(r"backdrop-filter:\s*blur", allcss):
        hit(20, "Glassmorphism", "M", "backdrop-filter: blur")
    # 21 coloured left borders
    lb = [m for m in re.findall(r"border-left:\s*([2-8])px\s+solid\s+([^;]+)", allcss)
          if not re.search(r"#(?:[cdef][0-9a-f]){3}|var\(--line", m[1], re.I)]
    if lb:
        hit(21, "Coloured left borders", "L", f"{len(lb)} rules")
    # 23 dithering
    if re.search(r"dither|noise\.(png|svg)|grain", allcss + classes):
        hit(23, "Dithering/noise texture", "L", "dither/noise/grain")
    # 24 arrows on every button
    btns = [(t, a) for t, a, _ in p.els if t == "button" or re.search(r"\bbtn\b|button", a.get("class", ""))]
    arrow_btn = 0
    for tags, d, cls in p.text:
        if re.search(r"[→↗➝⟶»›]", d) and any(re.search(r"\bbtn\b|button", c) for c in cls):
            arrow_btn += 1
    arrow_btn += len(re.findall(r"<(?:button|a)[^>]*class=\"[^\"]*btn[^\"]*\"[^>]*>(?:(?!</a>|</button>).)*?(arrow|chevron)", src, re.S | re.I))
    if btns and arrow_btn >= max(2, len(btns) // 2):
        hit(24, "Arrows on every button", "M", f"{arrow_btn} of {len(btns)} buttons")
    # 25 sparkles
    if "✨" in src or re.search(r"sparkle|lucide-sparkles|i-sparkle|stars-icon", src, re.I):
        hit(25, "Sparkle icons", "H", "✨ / sparkle icon")
    # 27 pulsing dots
    if re.search(r"@keyframes\s+\w*pulse", allcss) and re.search(r"(dot|status|live)", classes):
        hit(27, "Pulsing status dot", "M", "pulse animation on a dot")
    # 28 dots between words
    dots = len(re.findall(r"\w\s+·\s+\w", body_text))
    if dots >= 3:
        hit(28, "Little dots between words", "L", f"{dots} '·' separators")
    # 34 made-up stats
    stat_re = r"\b(99[.,]9\s?%|\d{1,3}\s?[kK]\+|\d{2,5}\+\s|\d[.,]\d\s?/\s?5|100\s?%)"
    stats = re.findall(stat_re, body_text)
    sourced = re.search(r"(quelle|stand|source|as of|laut|bewertungen auf|google-bewertungen|\(\d{4}\)|\d{2}/\d{4})", low)
    if len(stats) >= 2 and not sourced:
        hit(34, "Stats without source", "H", ", ".join(s.strip() for s in stats[:4]))
    # 35 vibe words
    vibe = [w for w in ["quiet", "seamless", "effortless", "crafted", "real ", "nahtlos", "mühelos", "maßgeschneidert", "ganzheitlich", "next level", "game changer", "gamechanger"] if w in low]
    if vibe:
        hit(35, "Vibe words", "M", ", ".join(v.strip() for v in vibe))
    # 37 "New"/version badges
    if re.search(r"\bv\d\.\d\b|\bNEW\b|\bNeu:\s", body_text):
        hit(37, "Version/New badge", "L", "v2.4 / NEW")
    # 38 fade on scroll
    if re.search(r"data-aos|fade-?up|reveal-on-scroll|animate-on-scroll|\.reveal\b", src + allcss) or \
       (re.search(r"IntersectionObserver", src) and re.search(r"classList\.add\(['\"](in|visible|show|is-visible|revealed|animate)['\"]", src)):
        hit(38, "Sections fade in on scroll", "M", "scroll reveal")
    # 14 two-word sentences
    short = [s for s in re.split(r"(?<=[.!?])\s+", body_text) if 0 < len(s.split()) <= 2 and s.strip().endswith(".") and not re.search(r"\d", s) and not re.search(r"(^|\s)\w{1,3}\.$", s.strip())]
    if len(short) >= 4:
        hit(14, "Two-word sentences", "M", f"{len(short)}: " + " ".join(short[:4]))
    # craft: text-wrap balance, tabular nums
    if not re.search(r"text-wrap:\s*balance", allcss) and "tokens.css" not in src:
        HITS.append({"tell": "craft", "name": "Headings without text-wrap: balance", "sev": "L", "detail": "add text-wrap: balance to h1–h3"})
    return src


def render_audit(path):
    js = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_render.js")
    try:
        out = subprocess.run(["node", js, os.path.abspath(path)], capture_output=True, text=True, timeout=120)
        data = json.loads(out.stdout or "{}")
    except Exception as e:
        print(f"(render checks skipped: {e})")
        return
    if data.get("radius"):
        hit(30, "Nested radii not concentric", "M", f"{len(data['radius'])} cases, e.g. {data['radius'][0]}")
    if data.get("contrast"):
        hit(16, "Low-contrast text", "H", f"{len(data['contrast'])} elements, e.g. {data['contrast'][0]}")
    if data.get("tabular"):
        HITS.append({"tell": "craft", "name": "Numbers without tabular-nums", "sev": "L", "detail": f"{len(data['tabular'])}, e.g. {data['tabular'][0]}"})
    share = data.get("photo_share")
    if share is not None and share < 0.15:
        hit(41, "No material on the first screen", "H", f"real photos cover {share:.0%} of the first screen (reference sites: usually 20–100 %); {data.get('big_images', 0)} large images on the page")
    elif share is not None:
        HITS.append({"tell": "info", "name": "Material", "sev": "L", "detail": f"photos cover {share:.0%} of the first screen, {data.get('big_images', 0)} large images on the page"})
    imgs, height = data.get("big_images", 0), data.get("page_height", 0)
    landing = "--landing" in sys.argv
    if imgs < (4 if landing else 8) or (not landing and height < 4500):
        hit(51, "Too short / too empty", "H", f"{imgs} large images, page {height/900:.1f} screens high (website: aim for 10–14 sections and one or more photos each; use --landing for ads landing pages)")
    if data.get("card_kit", 0) >= 3:
        hit(42, "SaaS card kit (rounded blocks with soft shadow)", "H", f"{data['card_kit']} blocks with radius ≥ 12 px and a shadow")
    gen_fonts = re.compile(r"^(oswald|bebas neue|anton|archivo black|barlow condensed|space grotesk|dm sans|plus jakarta sans|poppins|montserrat|playfair display|fraunces|instrument serif|geist)", re.I)
    gf = [f for f in data.get("fonts", []) if gen_fonts.match(f)]
    if gf:
        hit(56, "Generator display type", "H", ", ".join(gf) + " (only fine if it is the client's CD typeface; say so)")
    if data.get("caps_heads"):
        hit(56, "Headings in capitals", "M", f"{data['caps_heads']} headings with text-transform: uppercase; no measured brand does this")
    if data.get("bordered_cards", 0) >= 3:
        hit(55, "Outlined cards / fields", "H", f"{data['bordered_cards']} card-like blocks or inputs with a visible border; measured brands: < 4 %")
    if data.get("top_bar"):
        hit(54, "Announcement bar above the nav", "H", data["top_bar"])
    default_fonts = re.compile(r"^(system-ui|-apple-system|blinkmacsystemfont|segoe ui|roboto|inter|geist|instrument (sans|serif)|source serif|space grotesk|fraunces|dm sans|dm serif|plus jakarta sans|manrope|ui-sans-serif|helvetica neue|arial)", re.I)
    fonts = data.get("fonts", [])
    if fonts and all(default_fonts.match(f) for f in fonts):
        hit(43, "Default type stack", "M", ", ".join(fonts) + " (fine if it is the brand's typeface; say so)")
    def rgb(s):
        m = re.findall(r"[\d.]+", s or "")
        return tuple(int(float(v)) for v in m[:3]) if len(m) >= 3 else None
    bg, ac = rgb(data.get("body_bg")), rgb(data.get("accent"))
    if bg and is_cream(bg) and ac and ac[0] > 180 and 90 < ac[1] < 140 and ac[2] < 110:
        hit(46, "Cream + terracotta house style", "H", f"background {data['body_bg']}, accent {data['accent']}")
    if bg and max(bg) < 30 and ac and ac[1] > 200 and ac[0] > 150 and ac[2] < 120:
        hit(47, "Near-black + acid green", "M", f"background {data['body_bg']}, accent {data['accent']}")
    if data.get("primary_per_screen", 0) > 2:
        HITS.append({"tell": 6, "name": "Too many accent buttons in one screen", "sev": "M", "detail": f"{data['primary_per_screen']} in the first screen"})


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    static_audit(args[0])
    if "--render" in sys.argv:
        render_audit(args[0])
    score = sum(SEV[h["sev"]] for h in HITS if isinstance(h["tell"], int))
    highs = [h for h in HITS if h["sev"] == "H" and isinstance(h["tell"], int)]
    if "--json" in sys.argv:
        print(json.dumps({"score": score, "hits": HITS}, ensure_ascii=False, indent=2))
    else:
        for h in sorted(HITS, key=lambda x: -SEV[x["sev"]]):
            print(f"[{h['sev']}] #{h['tell']} {h['name']}: {h['detail']}")
        print(f"\nSlop score: {score}  (H hits: {len(highs)})  target: <= 4 and no H")
        print("PASS" if score <= 4 and not highs else "NEEDS WORK")


if __name__ == "__main__":
    main()
