#!/usr/bin/env python3
"""SEO check for built small-business pages (static HTML as delivered to Google).

Usage:
  python3 seo_check.py page.html            check one page
  python3 seo_check.py site-folder/         check every .html in the folder + robots.txt + sitemap.xml
  python3 seo_check.py page.html --ad       the page is an ads landing page: expect noindex, follow
  python3 seo_check.py ... --json           machine-readable output

Priorities follow references/checks.md: A = must, B = useful, C = info / myth warning.
Checks only what is in the delivered HTML (that is what matters, see rules 13-17).
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

FIND = []


def add(prio, page, rule, msg):
    FIND.append({"prio": prio, "page": page, "rule": rule, "msg": msg})


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.in_title = "", False
        self.metas, self.links, self.imgs, self.anchors = [], [], [], []
        self.h1, self.in_h1, self.cur_h1 = [], False, ""
        self.lang = None
        self.jsonld, self.in_ld, self.ld = [], False, ""
        self.text, self.skip = [], 0
        self.clickers = 0
        self.scripts = 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "a":
            self.anchors.append(a)
        elif tag == "h1":
            self.in_h1, self.cur_h1 = True, ""
        elif tag == "script":
            self.scripts += 1
            if (a.get("type") or "").lower() == "application/ld+json":
                self.in_ld, self.ld = True, ""
            else:
                self.skip += 1
        elif tag in ("style", "noscript", "template"):
            self.skip += 1
        if tag in ("div", "span", "button", "li") and "onclick" in a and not a.get("href"):
            self.clickers += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.in_h1 = False
            self.h1.append(self.cur_h1.strip())
        elif tag == "script":
            if self.in_ld:
                self.in_ld = False
                self.jsonld.append(self.ld)
            elif self.skip:
                self.skip -= 1
        elif tag in ("style", "noscript", "template") and self.skip:
            self.skip -= 1

    def handle_data(self, d):
        if self.in_title:
            self.title += d
        if self.in_h1:
            self.cur_h1 += d
        if self.in_ld:
            self.ld += d
        elif not self.skip:
            self.text.append(d)


def meta(p, key, val):
    for m in p.metas:
        if (m.get(key) or "").lower() == val:
            return m.get("content") or ""
    return None


def ld_types(blob):
    out = []
    def walk(o):
        if isinstance(o, dict):
            t = o.get("@type")
            if t:
                out.extend(t if isinstance(t, list) else [t])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    try:
        walk(json.loads(blob))
    except Exception:
        out.append("INVALID_JSON")
    return out


def check_page(path, ad=False, titles=None):
    name = os.path.basename(path)
    if re.search(r"(impressum|datenschutz|privacy|imprint|agb|danke|thank)", name, re.I):
        legal = True
    else:
        legal = False
    src = open(path, encoding="utf-8", errors="ignore").read()
    p = P()
    p.feed(src)
    words = len(re.findall(r"\w{2,}", " ".join(p.text)))

    robots = (meta(p, "name", "robots") or "").lower()
    if ad:
        if "noindex" not in robots:
            add("A", name, 46, "Ads landing page without noindex. Use <meta name=\"robots\" content=\"noindex, follow\"> unless this is the best page for the service (rule 47).")
        elif "nofollow" in robots:
            add("B", name, 46, "Ads landing page with nofollow. Use 'noindex, follow'.")
    elif "noindex" in robots and not legal:
        add("A", name, 1, f"robots meta says '{robots}', so the page can't be indexed. Remove it if the page should be found (ads landing page? run with --ad).")

    if words < 60 and p.scripts:
        add("A", name, 13, f"Only {words} words in the delivered HTML. Probably a JS shell; Google may index an empty page. Use SSR or a static export.")

    t = re.sub(r"\s+", " ", p.title).strip()
    if not t:
        add("A", name, 19, "No <title>.")
    else:
        if len(t) > 70:
            add("C", name, 19, f"Title is {len(t)} characters, so Google will likely truncate it. Fine if the start carries service + place.")
        if len(t) < 15:
            add("B", name, 19, f"Title '{t}' is very short. Use service + place + benefit.")
        if re.search(r"\b20[12]\d\b", t):
            add("B", name, 20, f"Year in the title ('{t}') goes stale and triggers rewrites.")
        if titles is not None:
            titles.setdefault(t.lower(), []).append(name)

    d = meta(p, "name", "description")
    if not legal:
        if d is None or not d.strip():
            add("B", name, 22, "No meta description. It is written for clicks: service, place, proof, next step.")
        elif len(d) > 170:
            add("C", name, 22, f"Description {len(d)} characters; it will be cut around 150–160.")

    canon = [l for l in p.links if "canonical" in (l.get("rel") or "").lower()]
    if not canon and not legal and not ad:
        add("B", name, 8, "No canonical in the delivered HTML. Add a self-referencing <link rel=\"canonical\" href=\"https://…\">.")
    elif canon and not re.match(r"https://", canon[0].get("href") or ""):
        add("B", name, 8, f"Canonical '{canon[0].get('href')}' is not an absolute https URL.")

    if not p.h1 and not legal:
        add("B", name, 21, "No visible H1. Give the page one clear main heading that matches the title (one H1 is good practice, not a ranking lever).")

    if not p.lang:
        add("B", name, 0, "<html> without lang. Use lang=\"de\".")
    if meta(p, "name", "viewport") is None:
        add("A", name, 5, "No viewport meta. The page is not mobile-ready.")

    if not legal:
        for k in ("og:title", "og:description", "og:image"):
            if meta(p, "property", k) is None:
                add("C", name, 27, f"No {k}. It matters for link previews (WhatsApp, social), not ranking.")
                break

    no_alt = [i.get("src", "?") for i in p.imgs if i.get("alt") is None]
    if no_alt:
        add("B", name, 26, f"{len(no_alt)} images without alt, e.g. {no_alt[0]}. Decorative images get alt=\"\".")
    no_dim = [i.get("src", "?") for i in p.imgs if not (i.get("width") and i.get("height"))]
    if no_dim:
        add("B", name, 10, f"{len(no_dim)} images without width/height (layout shift), e.g. {no_dim[0]}.")
    base = os.path.dirname(path)
    for i in p.imgs:
        s = i.get("src") or ""
        f = os.path.join(base, s)
        if s and not s.startswith(("http", "data:")) and os.path.exists(f) and os.path.getsize(f) > 400_000:
            add("B", name, 10, f"{s} is {os.path.getsize(f)//1024} KB. Compress it (WebP/AVIF, right size).")

    bad = [a for a in p.anchors if not a.get("href") or a.get("href", "").startswith("javascript:")]
    if bad or p.clickers:
        add("A", name, 16, f"{len(bad) + p.clickers} links without a real href (click handlers). Google can't follow them.")

    types = [t for b in p.jsonld for t in ld_types(b)]
    if "INVALID_JSON" in types:
        add("A", name, 29, "JSON-LD that doesn't parse.")
    if "FAQPage" in types:
        add("C", name, 32, "FAQPage markup: FAQ rich results were retired on 7 May 2026. Harmless, but promise nothing.")
    if "AggregateRating" in types or "Review" in types:
        add("B", name, 31, "Review/AggregateRating markup about your own business is not eligible for stars.")
    if not types and not legal and not ad:
        add("C", name, 29, "No structured data. Add LocalBusiness (right subtype) or Organization on the home or location page.")
    if re.search(r"(echte|verifizierte|geprüfte) (kunden)?bewertungen", src, re.I) and not re.search(r"5b", src):
        add("B", name, 43, "Claims about genuine or verified reviews: add the § 5b (3) UWG note on whether and how reviews are checked.")
    return p


def check_site(folder):
    rob = os.path.join(folder, "robots.txt")
    if os.path.exists(rob):
        r = open(rob, encoding="utf-8", errors="ignore").read()
        groups = re.split(r"(?im)^user-agent:", r)
        for g in groups[1:]:
            agent = g.splitlines()[0].strip().lower()
            if re.search(r"(?im)^disallow:\s*/\s*$", g):
                if agent in ("*", "googlebot", "bingbot", "oai-searchbot", "adsbot-google"):
                    add("A", "robots.txt", 2 if agent == "*" else 18, f"'Disallow: /' for {agent}.")
        if not re.search(r"(?im)^sitemap:", r):
            add("C", "robots.txt", 7, "No 'Sitemap:' line.")
    else:
        add("C", "robots.txt", 2, "No robots.txt in the folder (fine; but add one with a Sitemap line).")
    sm = os.path.join(folder, "sitemap.xml")
    if os.path.exists(sm):
        s = open(sm, encoding="utf-8", errors="ignore").read()
        for lm in re.findall(r"<lastmod>([^<]+)</lastmod>", s):
            if "T" in lm and not re.search(r"(Z|[+-]\d\d:\d\d)$", lm):
                add("B", "sitemap.xml", 7, f"lastmod '{lm}' has a time without a timezone.")
                break
    else:
        add("B", "sitemap.xml", 7, "No sitemap.xml in the folder.")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    ad = "--ad" in sys.argv
    target = args[0]
    titles = {}
    if os.path.isdir(target):
        pages = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(target) for f in fs if f.endswith(".html") and "/src/" not in os.path.join(dp, f))
        for pg in pages:
            check_page(pg, ad, titles)
        if not ad:
            check_site(target)
        for t, ps in titles.items():
            if len(ps) > 1:
                add("B", ", ".join(ps), 20, f"Same title on {len(ps)} pages: '{t}'.")
    else:
        check_page(target, ad, titles)
    order = {"A": 0, "B": 1, "C": 2}
    FIND.sort(key=lambda f: order[f["prio"]])
    if "--json" in sys.argv:
        print(json.dumps(FIND, ensure_ascii=False, indent=2))
        return
    for f in FIND:
        print(f"[{f['prio']}] {f['page']} (rule {f['rule']}): {f['msg']}")
    a = sum(1 for f in FIND if f["prio"] == "A")
    print(f"\n{a} A findings, {sum(1 for f in FIND if f['prio'] == 'B')} B, {sum(1 for f in FIND if f['prio'] == 'C')} C.")
    print("PASS (no A findings)" if a == 0 else "FIX the A findings before launch")


if __name__ == "__main__":
    main()
