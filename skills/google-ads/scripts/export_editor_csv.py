#!/usr/bin/env python3
"""Export a campaign plan (templates/campaign-plan.json) to CSV files for Google Ads Editor.

Usage: python3 export_editor_csv.py plan.json out_dir/
Writes keywords.csv, negatives.csv and ads.csv with column headers Google Ads Editor
recognises on import (Account > Import > From file / paste). Always check the
Editor import preview before posting changes; column names can change between
Editor versions.
"""
import csv, json, os, sys

MATCH = {"broad": "Broad", "phrase": "Phrase", "exact": "Exact"}

def main(plan_path, out):
    plan = json.load(open(plan_path, encoding="utf-8"))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "keywords.csv"), "w", newline="", encoding="utf-8") as kf, \
         open(os.path.join(out, "negatives.csv"), "w", newline="", encoding="utf-8") as nf, \
         open(os.path.join(out, "ads.csv"), "w", newline="", encoding="utf-8") as af:
        kw = csv.writer(kf); neg = csv.writer(nf); ads = csv.writer(af)
        kw.writerow(["Campaign", "Ad group", "Keyword", "Criterion Type", "Final URL"])
        neg.writerow(["Campaign", "Keyword", "Criterion Type"])
        ad_head = ["Campaign", "Ad group", "Ad type", "Final URL", "Path 1", "Path 2"] + \
                  [f"Headline {i}" for i in range(1, 16)] + [f"Description {i}" for i in range(1, 5)]
        ads.writerow(ad_head)
        for c in plan["campaigns"]:
            for n in c.get("negative_keywords", []):
                neg.writerow([c["name"], n, "Campaign Negative Phrase"])
            for g in c["ad_groups"]:
                for k in g.get("keywords", []):
                    kw.writerow([c["name"], g["name"], k["text"], MATCH[k.get("match", "phrase")], g.get("final_url", "")])
                for ad in g.get("ads", []):
                    hs = (ad["headlines"] + [""] * 15)[:15]
                    ds = (ad["descriptions"] + [""] * 4)[:4]
                    ps = (ad.get("paths", []) + ["", ""])[:2]
                    ads.writerow([c["name"], g["name"], "Responsive search ad", g.get("final_url", "")] + ps + hs + ds)
    print("Wrote keywords.csv, negatives.csv, ads.csv to", out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "editor_export")
