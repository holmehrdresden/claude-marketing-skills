#!/usr/bin/env python3
"""Validate Responsive Search Ad copy against Google Ads limits.

Usage: python3 check_ads.py plan.json
plan.json follows templates/campaign-plan.json. Prints every headline,
description and path with its length and flags anything over the limit,
duplicates, banned punctuation and too few assets.
"""
import json, sys, re

LIMITS = {"headline": 30, "description": 90, "path": 15}
MIN = {"headline": 10, "description": 3}

def check_text(kind, text, errors, where):
    n = len(text)
    flag = ""
    if n > LIMITS[kind]:
        flag = f"  <-- OVER by {n - LIMITS[kind]}"
        errors.append(f"{where}: {kind} too long ({n}/{LIMITS[kind]}): {text}")
    if "!!" in text or text.count("!") > (1 if kind == "description" else 0):
        errors.append(f"{where}: {kind} – too many exclamation marks: {text}")
    if re.search(r"\b[A-ZÄÖÜ]{5,}\b", text) and kind != "path":
        errors.append(f"{where}: {kind} – word in all caps (Google editorial policy): {text}")
    print(f"  {kind:<11} {n:>3}/{LIMITS[kind]}  {text}{flag}")

def main(path):
    plan = json.load(open(path, encoding="utf-8"))
    errors = []
    for c in plan.get("campaigns", []):
        for g in c.get("ad_groups", []):
            for i, ad in enumerate(g.get("ads", []), 1):
                where = f'{c["name"]} > {g["name"]} > RSA {i}'
                print(where)
                hs, ds = ad.get("headlines", []), ad.get("descriptions", [])
                for h in hs: check_text("headline", h, errors, where)
                for d in ds: check_text("description", d, errors, where)
                for p in ad.get("paths", []): check_text("path", p, errors, where)
                if len(hs) < MIN["headline"]:
                    errors.append(f"{where}: only {len(hs)} headlines (aim for 12–15)")
                if len(ds) < MIN["description"]:
                    errors.append(f"{where}: only {len(ds)} descriptions (aim for 4)")
                low = [h.lower() for h in hs]
                if len(set(low)) != len(low):
                    errors.append(f"{where}: duplicate headlines")
    a = plan.get("assets", {})
    for co in a.get("callouts", []):
        if len(co) > 25: errors.append(f"callout over 25 chars: {co}")
    for sl in a.get("sitelinks", []):
        if len(sl.get("text", "")) > 25: errors.append(f"sitelink text over 25 chars: {sl['text']}")
        for k in ("line1", "line2"):
            if len(sl.get(k, "")) > 35: errors.append(f"sitelink {k} over 35 chars: {sl[k]}")
    if len(a.get("sitelinks", [])) < 6: errors.append(f"only {len(a.get('sitelinks', []))} sitelinks (aim for 6+)")
    if len(a.get("callouts", [])) < 4: errors.append(f"only {len(a.get('callouts', []))} callouts (aim for 4+)")
    print()
    if errors:
        print(f"{len(errors)} issue(s):")
        for e in errors: print(" -", e)
        sys.exit(1)
    print("All ads within limits.")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "plan.json")
