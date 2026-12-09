#!/usr/bin/env python3
"""Export a Meta Ads plan for setup in Ads Manager.

Usage: python3 export_plan.py meta-plan.json out/

Writes:
  setup.csv        campaign and ad set settings, one row per setting (click through in Ads Manager)
  ads.csv          one row per ad: name, concept, files, primary texts, headlines, description, CTA, URL, URL parameters, enhancements to switch off
  instant-form.md  every instant form, ready to rebuild in Ads Manager (Forms library)
  concepts.md      the concept matrix for the client and the next production wave

Meta's own bulk import uses account-specific column sets; if the user wants bulk
import, export one ad from their account first (Ads Manager > Export) and map ads.csv onto it.
"""
import csv, json, os, sys


def w_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.writer(f, delimiter=";")
        wr.writerow(header)
        wr.writerows(rows)


def main(src, out):
    plan = json.load(open(src, encoding="utf-8"))
    os.makedirs(out, exist_ok=True)

    setup = []
    for c in plan.get("campaigns", []):
        cn = c.get("name")
        for k in ("objective", "advantage_plus", "budget_type", "daily_budget", "bid_strategy"):
            setup.append(["Campaign", cn, k, c.get(k)])
        setup.append(["Campaign", cn, "special_ad_category", plan.get("special_ad_category") or "none"])
        for vr in c.get("value_rules", []):
            setup.append(["Campaign", cn, "value_rule", json.dumps(vr, ensure_ascii=False)])
        for s in c.get("ad_sets", []):
            sn = s.get("name")
            for k in ("conversion_location", "performance_goal", "attribution", "advantage_audience",
                      "min_age", "language", "placements", "instant_form"):
                if s.get(k) is not None:
                    setup.append(["Ad set", sn, k, s.get(k)])
            loc = s.get("location", {})
            setup.append(["Ad set", sn, "location", f"{loc.get('center', '')} + {loc.get('km', '')} km" if loc.get("type") == "radius" else json.dumps(loc, ensure_ascii=False)])
            for a in s.get("exclude_audiences", []):
                setup.append(["Ad set", sn, "exclude_audience", a])
            if s.get("excluded_placements"):
                setup.append(["Ad set", sn, "excluded_placements", ", ".join(s["excluded_placements"])])
                setup.append(["Ad set", sn, "allow_spend_on_excluded_placements", s.get("allow_spend_on_excluded_placements", True)])
    w_csv(os.path.join(out, "setup.csv"), ["level", "name", "setting", "value"], setup)

    ads = []
    for c in plan.get("campaigns", []):
        for s in c.get("ad_sets", []):
            for a in s.get("ads", []):
                pts = a.get("primary_texts", []) + [""] * 5
                hls = a.get("headlines", []) + [""] * 5
                ads.append([
                    c.get("name"), s.get("name"), a.get("name"), a.get("concept"), a.get("pillar"),
                    a.get("sender"), a.get("format"), ", ".join(a.get("creative", {}).get("files", [])),
                    *pts[:3], *hls[:3], a.get("description", ""), a.get("cta", ""), a.get("url", ""),
                    a.get("url_params", ""), ", ".join(a.get("enhancements_off", [])),
                ])
    w_csv(os.path.join(out, "ads.csv"),
          ["campaign", "ad_set", "ad_name", "concept", "pillar", "sender", "format", "files",
           "primary_text_1", "primary_text_2", "primary_text_3", "headline_1", "headline_2", "headline_3",
           "description", "cta", "url", "url_parameters", "enhancements_off"], ads)

    md = []
    for f in plan.get("instant_forms", []):
        md += [f"# Instant form: {f.get('name')}", "", f"- **Type:** {f.get('type')}",
               f"- **Intro headline:** {f.get('intro_headline', '')}"]
        intro = f.get("intro_text", [])
        md += ["- **Intro:**"] + [f"  - {t}" for t in (intro if isinstance(intro, list) else [intro])]
        md += ["", "## Questions", ""]
        for i, q in enumerate(f.get("questions", []), 1):
            md.append(f"{i}. **{q.get('text')}** ({q.get('type')})")
            for o in q.get("options", []):
                tag = "  → close form" if o in q.get("close_form_on", []) else ""
                md.append(f"   - {o}{tag}")
        md += ["", f"- **Contact fields:** {', '.join(f.get('contact_fields', []))}",
               f"- **Autofill:** {f.get('autofill')}", f"- **SMS verification:** {f.get('sms_verification')}",
               f"- **Privacy policy:** {f.get('privacy_url')}"]
        e = f.get("ending", {})
        md += ["", "## Ending", "", f"**{e.get('headline', '')}**", "", e.get("text", ""), "", f"Button: {e.get('button', '')}"]
        ce = f.get("close_form_ending")
        if ce:
            md += ["", "## Close-form ending", "", f"**{ce.get('headline', '')}**", "", ce.get("text", "")]
        md += ["", "---", ""]
    with open(os.path.join(out, "instant-form.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) if md else "No instant forms in this plan.\n")

    cm = ["# Concept matrix", "", "| Concept | Pillar | Sender | Format | Setting | Ads |", "|---|---|---|---|---|---|"]
    seen = {}
    for c in plan.get("campaigns", []):
        for s in c.get("ad_sets", []):
            for a in s.get("ads", []):
                k = a.get("concept") or a.get("name")
                seen.setdefault(k, {"a": a, "n": 0})["n"] += 1
    for k, v in seen.items():
        a = v["a"]
        cm.append(f"| {k} | {a.get('pillar', '')} | {a.get('sender', '')} | {a.get('format', '')} | {a.get('setting', '')} | {v['n']} |")
    nxt = plan.get("next_concepts", [])
    if nxt:
        cm += ["", "## Next wave (week 3)", ""] + [f"- **{n.get('pillar')} / {n.get('sender')} / {n.get('format')}:** {n.get('idea')}" for n in nxt]
    with open(os.path.join(out, "concepts.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(cm) + "\n")

    print(f"Wrote setup.csv ({len(setup)} rows), ads.csv ({len(ads)} ads), instant-form.md, concepts.md to {out}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
