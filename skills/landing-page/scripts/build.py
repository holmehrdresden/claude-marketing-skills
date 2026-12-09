#!/usr/bin/env python3
"""Builds a deployable landing page from a job folder.

Usage: python3 build.py <job-dir> <out-dir>

Job folder:  index.html (links lp.css, brand.css, lp.js), brand.css, fonts.css (from fonts.sh),
             fonts/, img/  (+ optional impressum.html, datenschutz.html, danke.html)
Output:      one self-contained index.html (CSS + JS inlined), img/*.webp with width/height,
             fonts/*.woff2, the extra legal pages. Upload the folder to any static host.
"""
import os, re, sys, shutil
from PIL import Image

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
job, out = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(out, "img"), exist_ok=True)

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r"\s*([{};:,>])\s*", r"\1", css).strip()

def process_page(name):
    html = read(os.path.join(job, name))
    lp_css = read(os.path.join(SKILL, "assets", "lp.css"))
    brand = read(os.path.join(job, "brand.css")) if os.path.exists(os.path.join(job, "brand.css")) else ""
    fonts = read(os.path.join(job, "fonts.css")) if os.path.exists(os.path.join(job, "fonts.css")) else ""
    style = "<style>" + minify_css(fonts + lp_css + brand) + "</style>"  # brand last: brand rules win
    html = re.sub(r'<link[^>]+href="lp\.css"[^>]*>\s*', "", html)
    html = re.sub(r'<link[^>]+href="brand\.css"[^>]*>', style, html)
    js = read(os.path.join(SKILL, "assets", "lp.js"))
    html = html.replace('<script src="lp.js"></script>', "<script>" + js + "</script>")
    icons = read(os.path.join(SKILL, "assets", "icons.svg"))
    icons = re.sub(r"<!--.*?-->\s*", "", icons, flags=re.S)
    html = html.replace("<!--ICONS-->", icons.strip())

    first = [True]
    def img(m):
        tag = m.group(0)
        src = re.search(r'src="img/([^"]+)"', tag).group(1)
        base, _ = os.path.splitext(src)
        maxw = int((re.search(r'data-w="(\d+)"', tag) or [None, 1600])[1])
        if not os.path.exists(os.path.join(job, "img", src)):
            print(f"WARN  missing image img/{src} (left as is; qa.py and screenshots will show the gap)")
            return tag
        im = Image.open(os.path.join(job, "img", src))
        if im.mode in ("P", "LA"):
            im = im.convert("RGBA")
        if im.width > maxw:
            im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
        dst = os.path.join(out, "img", base + ".webp")
        im.save(dst, "WEBP", quality=80, method=6)
        tag = tag.replace('src="img/' + src + '"', 'src="img/' + base + '.webp"')
        tag = re.sub(r'\sdata-w="\d+"', "", tag)
        if " width=" not in tag:
            tag = tag.replace("<img", '<img width="%d" height="%d"' % (im.width, im.height), 1)
        if "loading=" not in tag:
            if first[0] or "fetchpriority" in tag:
                tag = tag.replace("<img", '<img fetchpriority="high"', 1) if "fetchpriority" not in tag else tag
            else:
                tag = tag.replace("<img", '<img loading="lazy" decoding="async"', 1)
        first[0] = False
        return tag
    html = re.sub(r"<img\b[^>]*>", img, html)
    with open(os.path.join(out, name), "w", encoding="utf-8") as f:
        f.write(html)
    return len(html.encode())

size = 0
for name in os.listdir(job):
    if name.endswith(".html"):
        size += process_page(name)
if os.path.isdir(os.path.join(job, "fonts")):
    shutil.copytree(os.path.join(job, "fonts"), os.path.join(out, "fonts"), dirs_exist_ok=True)
total = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs)
print("built %s  html %.0f KB  total %.0f KB" % (out, size / 1024, total / 1024))
