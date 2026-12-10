#!/usr/bin/env python3
"""Check a Meta Ads plan (templates/meta-plan.json) before delivery.

Usage: python3 check_plan.py meta-plan.json

Checks structure against budget (Meta's 50-results formula), concept
diversity, copy length, risky German phrases (personal attributes, HWG, AGG,
superlatives, social-issue words), special-category conflicts, UTMs,
Advantage+ creative enhancements and the instant form.
ERROR = must be fixed. WARN = fix or explain to the user. Not legal advice.
"""
import json, math, re, sys
from collections import Counter

ERR, WARN, INFO = [], [], []

LIMITS = {"primary_first_line": 125, "headline": 40, "description": 30}
CTAS = {
    "mehr dazu", "learn more", "registrieren", "sign up", "angebot einholen", "get quote",
    "jetzt bewerben", "apply now", "jetzt anrufen", "call now", "whatsapp-nachricht senden",
    "send whatsapp message", "nachricht senden", "send message", "jetzt buchen", "book now",
    "jetzt einkaufen", "shop now", "termin buchen", "book appointment", "kontaktiere uns",
    "contact us", "anmelden", "subscribe", "angebot ansehen", "get offer", "mehr erfahren",
}
REQUIRED_OFF = {"text_improvements", "music", "background_generation", "image_animation"}

AI_WORDS = [
    "maßgeschneidert", "ganzheitlich", "nahtlos", "innovativ", "mehrwert", "gamechanger",
    "nächste level", "entfesseln", "revolutionieren", "schnelllebig", "tauchen wir ein",
    "egal ob", "synergie", "zukunftsorientiert", "mit leidenschaft", "rundum-sorglos",
    "delve", "unlock", "unleash", "elevate", "seamless", "game-changer", "cutting-edge",
    "leverage", "holistic", "tailored", "look no further", "supercharge",
]
SUPERLATIVES = [r"\bbeste[nrs]?\b", r"\bnr\.? ?1\b", r"\bnummer ?1\b", r"\bgarantiert\b",
                r"\bgarantie\b", r"\beinzigartig\b", r"\bführende[nr]?\b", r"\b100 ?%"]
PERSONAL = [
    r"\b(hast du|haben sie|leidest du|leiden sie|plagen (dich|sie))\b[^.?!]{0,40}(schmerz|schulden|übergewicht|abnehmen|krank|depress|diabet|angst|burn-?out|haarausfall|akne|inkontinenz|kredit)",
    r"\b(bist du|sind sie)\b[^.?!]{0,25}\b(über|unter|ab) \d{2}\b",
    r"\b(bist du|sind sie)\b[^.?!]{0,25}\b(single|arbeitslos|pleite|verschuldet|schwanger|übergewichtig|krank|depressiv|geschieden)\b",
    r"\b(dein|ihr) (rücken|knie|nacken|gewicht|kredit|schuldenberg)\b[^.?!]{0,30}\b(tut weh|schmerzt|ist zu hoch|ruiniert)",
]
HWG = [r"schmerzfrei", r"\bheilt\b", r"\bgeheilt\b", r"\bheilung\b", r"wunder", r"ohne risiko",
       r"risikofrei", r"\bvorher\b.*\bnachher\b", r"\bgarantiert\b"]
AGG = [r"junges team", r"\b(bis|unter) \d{2} jahre", r"muttersprachler",
       r"\bjung(e|en|er)? (leute|kollegen|menschen|talente)", r"\bdynamisch(e|es|er)? (junge|team)",
       r"\bberufseinsteiger(in)? unter", r"\bdigital native"]
SIEP = [r"klimaschutz", r"klimawende", r"klimakrise", r"fachkräftemangel", r"migration",
        r"\bpolitik", r"\bwahl(en|kampf)?\b", r"\bpartei", r"gendern", r"energiewende"]
FINANCE = [r"finanzierung", r"ratenzahlung", r"\braten\b", r"0 ?% ?(zins|finanz)", r"kredit", r"leasing"]
JOB = [r"\(m/w/d\)", r"bewerb", r"\bstelle\b", r"\bazubi", r"ausbildung", r"wir suchen", r"\bjob\b",
       r"gesell(e|in)", r"\bgehalt\b", r"quereinsteiger"]
FORM_FORBIDDEN_RECRUIT = [r"\balter\b", r"\bwie alt\b", r"jahrgang", r"geburts", r"\bfoto\b", r"herkunft", r"nationalit",
                          r"geschlecht", r"familienstand", r"religion", r"schwanger"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def low(s):
    return (s or "").lower()


def first_sentence(text):
    line = text.split("\n")[0]
    m = re.split(r"(?<=[.?!:])\s", line, maxsplit=1)
    return m[0]


def scan_copy(where, text, plan):
    t = low(text)
    if re.search(r"\s[—–]\s", text) or "—" in text:
        ERR.append(f"{where}: dash used as punctuation (use comma or full stop): {text[:70]}")
    if text.count("!") > 1:
        WARN.append(f"{where}: more than one exclamation mark")
    n_emo = len(EMOJI.findall(text))
    kind = where.rsplit("[", 1)[-1]
    if n_emo > (5 if kind.startswith("primary") else 1):
        WARN.append(f"{where}: {n_emo} emojis (primary text max. 5 as line markers, headline/description max. 1)")
    if re.search("[\U0001F680\u2728\U0001F4A1\U0001F525]", text):
        WARN.append(f"{where}: banned emoji (🚀✨💡🔥)")
    for line in text.split("\n"):
        rest = line.strip()[2:].replace("\U0001F449", "")  # 👉 may sit between hook and call to action
        if EMOJI.search(rest) and not EMOJI.match(line.strip()) and kind.startswith("primary"):
            WARN.append(f"{where}: emoji inside a sentence; use emojis only as line markers")
            break
    for w in AI_WORDS:
        if w in t:
            ERR.append(f"{where}: AI-sounding word '{w}' (see human-copy.md)")
    for p in PERSONAL:
        if re.search(p, t):
            ERR.append(f"{where}: implies the viewer's personal attributes (Meta policy): {text[:80]}")
    for p in SUPERLATIVES:
        if re.search(p, t):
            WARN.append(f"{where}: superlative/guarantee '{re.search(p, t).group(0)}' needs proof (UWG)")
    for p in SIEP:
        if re.search(p, t):
            WARN.append(f"{where}: social-issue word '{re.search(p, t).group(0)}' can trigger the EU political/social ad ban")
    if plan.get("industry") in ("health", "practice", "clinic", "physio", "dental", "medical"):
        for p in HWG:
            if re.search(p, t):
                WARN.append(f"{where}: HWG risk '{re.search(p, t).group(0)}' (legal-de.md § 4)")
    if is_recruiting(plan):
        for p in AGG:
            if re.search(p, t):
                ERR.append(f"{where}: AGG risk '{re.search(p, t).group(0)}' (legal-de.md § 3)")


def is_recruiting(plan):
    if plan.get("industry") == "recruiting" or plan.get("goal") in ("applications", "recruiting"):
        return True
    return low(plan.get("special_ad_category")) == "employment"


def all_texts(ad):
    for t in ad.get("primary_texts", []):
        yield "primary text", t
    for h in ad.get("headlines", []):
        yield "headline", h
    if ad.get("description"):
        yield "description", ad["description"]


def check_campaign(c, plan):
    name = c.get("name", "?")
    econ = plan.get("economics", {})
    cpa = econ.get("target_cpa")
    daily = c.get("daily_budget") or sum(a.get("daily_budget", 0) for a in c.get("ad_sets", []))
    adsets = c.get("ad_sets", [])
    if cpa and daily:
        weekly = daily * 7
        max_sets = max(1, math.floor(weekly / (cpa * 50)))
        exp = weekly / cpa
        INFO.append(f"{name}: {daily} €/day, target CPA {cpa} € → ~{exp:.0f} results/week, "
                    f"formula allows {weekly / (cpa * 50):.2f} → max. {max_sets} ad set(s)")
        if len(adsets) > max_sets:
            ERR.append(f"{name}: {len(adsets)} ad sets but budget supports {max_sets} (weekly budget ÷ (CPA × 50))")
        if exp < 50:
            INFO.append(f"{name}: 'Learning limited' is expected at this budget, tell the user it's normal")
        if exp < 10:
            WARN.append(f"{name}: < 10 optimisation events/week; consider a more frequent event (structure.md § 7)")
        if daily < cpa:
            WARN.append(f"{name}: daily budget below 1× target CPA; don't split or test in parallel")
    else:
        WARN.append(f"{name}: economics.target_cpa or daily_budget missing, structure can't be checked")

    obj = low(c.get("objective"))
    if plan.get("goal") in ("leads", "applications", "sales", "calls", "messages") and obj in ("traffic", "awareness"):
        ERR.append(f"{name}: objective {c.get('objective')} for goal {plan.get('goal')}; use Leads or Sales")
    if low(c.get("budget_type")) != "campaign" and len(adsets) > 1:
        WARN.append(f"{name}: several ad sets without campaign budget (Advantage+ campaign budget recommended)")
    bid = low(c.get("bid_strategy"))
    if "cap" in bid:
        WARN.append(f"{name}: bid cap chokes delivery at SMB budgets")
    if "cost per result" in bid and cpa and daily < 5 * cpa:
        WARN.append(f"{name}: cost per result goal needs daily budget ≥ 5× goal")
    vr = c.get("value_rules", [])
    if vr:
        if low(plan.get("special_ad_category")) in ("employment", "credit", "financial", "housing"):
            ERR.append(f"{name}: value rules are not allowed in special ad categories")
        if not plan.get("value_rule_evidence"):
            WARN.append(f"{name}: value rules without CRM evidence (≥ 4 weeks); add plan.value_rule_evidence or remove")
    for s in adsets:
        check_adset(s, plan, name)


CL_GOALS = {"instant_form": "leads", "website": "leads/sales", "website_and_instant_form": "leads",
            "messaging": "leads/engagement", "calls": "leads", "profile": "engagement/traffic"}


def check_adset(s, plan, cname):
    where = f"{cname} > {s.get('name', '?')}"
    cl = low(s.get("conversion_location"))
    plan["_cl"] = cl
    if cl not in CL_GOALS:
        ERR.append(f"{where}: conversion_location '{cl}' unknown (use {', '.join(CL_GOALS)})")
    if cl in ("website", "website_and_instant_form"):
        trk = plan.get("tracking", {})
        if not plan.get("identity", {}).get("dataset"):
            ERR.append(f"{where}: website conversions need identity.dataset (Pixel/dataset name)")
        if not trk.get("thank_you"):
            WARN.append(f"{where}: tracking.thank_you missing (where the {s.get('conversion_event') or 'Lead'} event fires)")
        if not trk.get("cms"):
            WARN.append(f"{where}: tracking.cms missing (shopify/woocommerce/wordpress/wix/static) for the setup steps")
    if cl == "messaging" and not s.get("messaging", {}).get("number"):
        ERR.append(f"{where}: messaging.number missing (WhatsApp number linked to the page)")
    if cl == "calls" and not s.get("phone"):
        ERR.append(f"{where}: phone missing for call ads")
    if cl == "instant_form" and not s.get("instant_form"):
        ERR.append(f"{where}: instant_form name missing")
    sac = low(plan.get("special_ad_category"))
    if s.get("advantage_audience") is False:
        WARN.append(f"{where}: Advantage+ audience off; only location, min. age, language, exclusions should be hard limits")
    loc = s.get("location", {})
    if sac == "employment":
        if loc.get("type") == "radius" and loc.get("km", 99) < 15:
            ERR.append(f"{where}: Employment category needs radius ≥ 15 km in Europe")
        if s.get("min_age") and s.get("min_age") > 18:
            ERR.append(f"{where}: Employment category fixes age 18–65+, remove min_age")
        if s.get("audience_suggestions"):
            WARN.append(f"{where}: lookalikes/detailed targeting not available in Employment category")
    if s.get("excluded_placements") and s.get("allow_spend_on_excluded_placements", True):
        WARN.append(f"{where}: untick 'Allow limited spending to excluded placements' (up to 5 % each)")
    att = low(s.get("attribution"))
    if plan.get("goal") in ("leads", "applications") and att and "no view" not in att and "view" in att:
        WARN.append(f"{where}: for leads use 7-day click, engage-through 1 day, no view-through")
    if low(s.get("conversion_location")) in ("website", "website_and_instant_form"):
        INFO.append(f"{where}: website leads → Lead event must fire on real submit via Pixel + CAPI (same event_id)")
    if low(plan.get("dataset_category")) in ("health", "finance", "restricted"):
        WARN.append(f"{where}: dataset category {plan.get('dataset_category')} → Core Setup: no URL custom conversions, standard events only (tracking.md § 4)")

    ads = s.get("ads", [])
    daily = plan.get("_daily", 0)
    if len(ads) > 50:
        ERR.append(f"{where}: {len(ads)} ads, limit is 50 per ad set")
    if len(ads) < 3:
        WARN.append(f"{where}: only {len(ads)} ads; start with 4–10 from 4–6 concepts")
    if len(ads) > 10 and daily < 100:
        WARN.append(f"{where}: {len(ads)} ads at < 100 €/day; most will get no delivery (start with 4–10)")

    concepts = {}
    for ad in ads:
        concepts.setdefault(ad.get("concept") or ad.get("name"), ad)
        check_ad(ad, plan, where)
    n = len(concepts)
    if n < 4:
        WARN.append(f"{where}: only {n} distinct concepts; start with 4–6 (creative.md § 3)")
    for key, limit in (("format", 0.5), ("tone", 0.4), ("pillar", 0.3)):
        cnt = Counter(low(a.get(key)) or "?" for a in concepts.values())
        for val, k in cnt.items():
            share = k / n if n else 0
            if n >= 3 and share > limit + 1e-9:
                WARN.append(f"{where}: {key} '{val}' is {share:.0%} of concepts (limit {limit:.0%}), diversify")
    pillars = {low(a.get("pillar")) for a in concepts.values()}
    if n >= 4 and len(pillars) < 4:
        WARN.append(f"{where}: concepts cover only {len(pillars)} pillars; aim for 4–5 of problem/outcome/objection/offer/proof")
    senders = Counter(low(a.get("sender")) for a in concepts.values())
    if n >= 3 and len(senders) < 3:
        WARN.append(f"{where}: only {len(senders)} different senders; vary owner/employee/customer/text/work")


def check_ad(ad, plan, parent):
    where = f"{parent} > {ad.get('name', '?')}"
    pts = ad.get("primary_texts", [])
    if not pts:
        ERR.append(f"{where}: no primary text")
    if len(pts) > 5:
        ERR.append(f"{where}: max. 5 primary text options")
    for t in pts:
        fs = first_sentence(t)
        if len(fs) > LIMITS["primary_first_line"]:
            WARN.append(f"{where}: first sentence {len(fs)} chars; only ~125 show before 'more'")
    for h in ad.get("headlines", []):
        if len(h) > LIMITS["headline"]:
            WARN.append(f"{where}: headline {len(h)}/{LIMITS['headline']} chars: {h}")
    if len(ad.get("headlines", [])) > 5:
        ERR.append(f"{where}: max. 5 headlines")
    d = ad.get("description", "")
    if d and len(d) > LIMITS["description"]:
        WARN.append(f"{where}: description {len(d)}/{LIMITS['description']} chars: {d}")
    cta = low(ad.get("cta"))
    if not cta:
        ERR.append(f"{where}: CTA button missing")
    elif cta not in CTAS:
        WARN.append(f"{where}: CTA '{ad.get('cta')}' not in the usual Meta button list, check it exists")
    cl = low(plan.get("_cl"))
    if cl in ("website", "website_and_instant_form", "instant_form"):
        if not ad.get("url"):
            WARN.append(f"{where}: no URL (landing page, or link on the instant form ending screen)")
        up = ad.get("url_params", "")
        if "utm_source" not in up or "{{ad.name}}" not in up:
            WARN.append(f"{where}: URL parameters without utm_source / {{{{ad.name}}}} macro")
    off = set(ad.get("enhancements_off", []))
    missing = REQUIRED_OFF - off
    if missing:
        WARN.append(f"{where}: Advantage+ creative enhancements still on: {', '.join(sorted(missing))}")
    if not ad.get("creative", {}).get("files"):
        WARN.append(f"{where}: no creative file listed")
    for key in ("format", "pillar", "sender", "tone"):
        if not ad.get(key):
            WARN.append(f"{where}: '{key}' missing, diversity check incomplete")
    for kind, t in all_texts(ad):
        scan_copy(f"{where} [{kind}]", t, plan)

    joined = low(" ".join(t for _, t in all_texts(ad)))
    if not is_recruiting(plan) and any(re.search(p, joined) for p in JOB[:5]):
        ERR.append(f"{where}: looks like a job ad → special_ad_category must be EMPLOYMENT")
    if is_recruiting(plan):
        if "(m/w/d)" not in joined and "m/w/d" not in joined:
            WARN.append(f"{where}: job ad without '(m/w/d)' or neutral title")
        if "€" not in joined and "euro" not in joined:
            WARN.append(f"{where}: no pay range in the text (recommended, mandatory likely from 2027)")
    if any(re.search(p, joined) for p in FINANCE) and low(plan.get("special_ad_category")) not in ("credit", "financial"):
        WARN.append(f"{where}: financing/credit wording → check credit special ad category")


def check_forms(plan):
    for f in plan.get("instant_forms", []):
        where = f"Form '{f.get('name', '?')}'"
        if not f.get("privacy_url"):
            ERR.append(f"{where}: privacy policy URL is mandatory")
        if low(f.get("type")) != "higher_intent":
            WARN.append(f"{where}: type '{f.get('type')}'; Higher intent recommended for service leads")
        qs = f.get("questions", [])
        if not 2 <= len(qs) <= 4:
            WARN.append(f"{where}: {len(qs)} questions; 2–4 multiple choice recommended")
        if qs and not any(q.get("close_form_on") for q in qs):
            INFO.append(f"{where}: no close-form exit; consider one for out-of-area/wrong service")
        for q in qs:
            t = low(q.get("text"))
            if is_recruiting(plan):
                for p in FORM_FORBIDDEN_RECRUIT:
                    if re.search(p, t):
                        ERR.append(f"{where}: question '{q.get('text')}' enables discrimination (AGG)")
            if plan.get("industry") in ("health", "practice", "clinic", "physio", "dental", "medical") and re.search(r"diagnos|krankheit|medikament", t):
                WARN.append(f"{where}: health question '{q.get('text')}', ask only what's needed (GDPR Art. 9)")
            scan_copy(f"{where} [question]", q.get("text", ""), plan)
        for k in ("intro_headline", "intro_text"):
            v = f.get(k)
            for t in (v if isinstance(v, list) else [v] if v else []):
                scan_copy(f"{where} [{k}]", t, plan)
        if not f.get("ending"):
            WARN.append(f"{where}: no ending screen (say what happens next and when)")


def main(path):
    plan = json.load(open(path, encoding="utf-8"))
    camps = plan.get("campaigns", [])
    if not camps:
        ERR.append("no campaigns")
    for c in camps:
        plan["_daily"] = c.get("daily_budget", 0)
        check_campaign(c, plan)
    if is_recruiting(plan) and low(plan.get("special_ad_category")) != "employment":
        ERR.append("recruiting plan without special_ad_category EMPLOYMENT")
    check_forms(plan)
    if not plan.get("next_concepts"):
        WARN.append("next_concepts empty; plan the concepts for week 3 now")

    for i in INFO:
        print("INFO ", i)
    for w in WARN:
        print("WARN ", w)
    for e in ERR:
        print("ERROR", e)
    print()
    print(f"{len(ERR)} error(s), {len(WARN)} warning(s)")
    if ERR:
        sys.exit(1)
    print("Plan OK" + (" (read the warnings)" if WARN else ""))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "meta-plan.json")
