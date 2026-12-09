#!/usr/bin/env python3
"""Static checks for a built landing page. Usage: python3 qa.py <out-dir or index.html> [--kleinunternehmer]

Checks what a reviewer would catch: AI writing tells, missing legal links, third-party requests
before consent, unsourced star ratings, form privacy notes, image dimensions, contrast of the
brand tokens, CTA count. Exit code 1 if any ERROR. Visual checks (screenshots) are separate: shoot.js.
"""
import os, re, sys, html as H

path = sys.argv[1]
klein = "--kleinunternehmer" in sys.argv
if os.path.isdir(path):
    path = os.path.join(path, "index.html")
src = open(path, encoding="utf-8").read()
body = re.sub(r"<(script|style)\b.*?</\1>", " ", src, flags=re.S | re.I)
text = H.unescape(re.sub(r"<[^>]+>", " ", body))
text = re.sub(r"\s+", " ", text)
low = text.lower()
issues = []
def err(m): issues.append(("ERROR", m))
def warn(m): issues.append(("WARN", m))

# --- structure
h1 = re.findall(r"<h1\b", src, re.I)
if len(h1) != 1: err("exactly one <h1> expected, found %d" % len(h1))
if re.search(r"<nav\b(?![^>]*Rechtliches|[^>]*legal)", src, re.I) and re.search(r"<header", src, re.I):
    navs = re.findall(r"<nav\b[^>]*>", src, re.I)
    if any("rechtlich" not in n.lower() and "legal" not in n.lower() for n in navs):
        warn("navigation found: paid landing pages should not link away (only legal links in the footer)")
ctas = len(re.findall(r'class="btn btn--primary', src))
if ctas < 3: warn("primary CTA appears %d times; strong pages repeat it 3 to 6 times" % ctas)
if not re.search(r"<meta name=\"viewport\"", src): err("viewport meta missing")
if not re.search(r"<title>[^<]{10,}</title>", src): err("title missing or too short")

# --- legal
for word, label in [("impressum", "Impressum link"), ("datenschutz", "Datenschutz link")]:
    if not re.search(r'href="[^"]*%s' % word, src, re.I): err("%s missing in footer" % label)
if "cookie" not in low: warn("no 'Cookie-Einstellungen' link: consent must be revocable as easily as given")
for f in re.findall(r"<form\b.*?</form>", src, re.S | re.I):
    if "datenschutz" not in f.lower(): err("a form has no privacy note with link next to the submit button")
    if re.search(r'type="checkbox"[^>]*checked', f): err("pre-ticked checkbox in a form (invalid consent)")
if re.search(r"(\d[,.]\d)\s*(von 5|/5|★|sterne|stars)", low):
    if not re.search(r"(aus|from|of)\s+[\d.]+\s+[\w-]*?(bewertungen|reviews|ratings)", low):
        err("star rating without number of reviews (BGH I ZR 143/23: show count and period)")
    if not re.search(r"(stand|as of|seit)\b", low): warn("star rating without date/period ('Stand: Dez. 2026')")
if re.search(r"<figure class=\"quote", src) and not re.search(r"(geprüft|verified|nicht von uns geprüft|prüfen)", low):
    err("individual reviews shown without note on whether/how they are verified (§ 5b Abs. 3 UWG)")
if klein and re.search(r"inkl\.?\s*(mwst|ust|umsatzsteuer)|inklusive\s+\d+\s*%", low):
    err("Kleinunternehmer must not say 'inkl. MwSt.' (use the § 19 UStG note)")
if re.search(r"(m/w/d)", low) is None and re.search(r"(bewerb|stellen|job|karriere)", low):
    warn("recruiting page without '(m/w/d)' in the job title (AGG)")
if re.search(r"(garantiert|garantie)\b", low): warn("guarantee wording found: check it is real and allowed (BRAO/StBerG/HWG, UWG)")
if re.search(r"(heilt|heilung garantiert|schmerzfrei in)", low): err("healing promise (§ 3 HWG)")

# --- third parties before consent
ext = set(re.findall(r'(?:src|href)="(https?://[^/"]+)', src))
ext = {e for e in ext if not re.search(r"(wa\.me|tel:|mailto:)", e)}
for e in ext:
    if re.search(r"fonts\.googleapis|fonts\.gstatic", e): err("Google Fonts loaded from Google (self-host: fonts.sh)")
    elif re.search(r"youtube|google\.com/maps|maps\.google|recaptcha|facebook\.net|googletagmanager|doubleclick", e):
        err("third-party resource %s loads without consent (two-click or after opt-in)" % e)
    else:
        warn("external resource %s: make sure it loads only after consent or is strictly necessary" % e)

# --- images
for tag in re.findall(r"<img\b[^>]*>", src):
    if 'alt="' not in tag: err("image without alt: %s" % tag[:80])
    if "width=" not in tag or "height=" not in tag: warn("image without width/height (layout shift): %s" % tag[:70])
if re.search(r'src="img/[^"]+\.(png|jpe?g)"', src): warn("unconverted PNG/JPG images: run build.py (WebP)")

# --- copy: AI tells (EN + DE)
dash = re.findall(r"\S\s[—–]\s\S", text)
if dash: err("%d dashes used as sentence glue (—/–): use full stop, comma or colon" % len(dash))
patterns = [
    r"nicht nur\b.{0,60}\bsondern auch", r"mehr als nur", r"es ist nicht .{1,40}, es ist", r"not just .{1,40} but",
    r"\bnahtlos", r"maßgeschneidert", r"ganzheitlich", r"\binnovativ", r"entdecken sie", r"nächste[sn]? level", r"neue dimension",
    r"ihr partner für", r"in der heutigen", r"schnelllebig", r"\bunlock\b", r"\belevate\b", r"\bseamless", r"\btailored\b",
    r"\bleverage\b", r"\bdelve\b", r"game.?changer", r"\brevolution", r"\bholistic", r"look no further", r"\bempower",
    r"rundum.?sorglos", r"aus einer hand", r"\bspielend leicht", r"\bmit leichtigkeit", r"wir freuen uns auf ihre anfrage",
    r"\bfachjargon", r"\bfachchinesisch", r"lorem ipsum", r"\btbd\b", r"\[.*?einfügen.*?\]",
]
for pat in patterns:
    m = re.search(pat, low)
    if m: (err if pat in (r"lorem ipsum", r"\btbd\b", r"\[.*?einfügen.*?\]") else warn)("copy pattern '%s' found: \"%s\"" % (pat, m.group(0)))
emoji = re.findall(r"[\U0001F300-\U0001FAFF✨⭐]", text)
if emoji: warn("%d emoji in the page copy: use only if the brand voice really does" % len(emoji))
round_stats = re.findall(r"\b(100|500|1\.000|10\.000)\s*\+", text)
if round_stats: warn("round '+' numbers (%s): use exact numbers with a source" % ", ".join(round_stats))
if src.count("Absenden") or re.search(r">\s*(Senden|Submit|Mehr erfahren|Learn more)\s*<", src):
    warn("generic button text ('Absenden', 'Mehr erfahren'): name the action and the result")

# --- design tokens: contrast
def hex2rgb(h):
    h = h.lstrip("#");
    if len(h) == 3: h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def lum(c):
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in hex2rgb(c)]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)
tok = dict(re.findall(r"--([a-z0-9-]+):\s*(#[0-9a-fA-F]{3,6})\b", src))
for fg, bg, need in [("ink", "bg", 4.5), ("ink-2", "bg", 4.5), ("ink", "bg-2", 4.5), ("ink-2", "bg-2", 4.5), ("accent-ink", "accent", 4.5), ("on-dark", "dark", 4.5), ("on-dark-2", "dark", 4.5)]:
    if fg in tok and bg in tok:
        r = ratio(tok[fg], tok[bg])
        if r < need: err("contrast %s on %s is %.2f:1 (needs %.1f:1)" % (fg, bg, r, need))

words = len(text.split())
print("%s  |  %d words  |  %d primary CTAs  |  %d external hosts" % (os.path.basename(os.path.dirname(os.path.abspath(path))), words, ctas, len(ext)))
for lvl, m in issues: print("%-5s %s" % (lvl, m))
if not issues: print("OK    no issues found. Now look at the screenshots (shoot.js) and test in the Instagram browser.")
sys.exit(1 if any(l == "ERROR" for l, _ in issues) else 0)
