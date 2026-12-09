---
name: google-ads
description: Plans and builds complete Google Ads campaigns for small and mid-sized businesses – keyword research and keyword map, campaign structure, settings, responsive search ads, assets, conversion tracking (incl. EU consent mode) and a 30-day optimisation plan – ready to import via Google Ads Editor. Use for Google Ads, Google search ads, SEA, PPC, keyword planner, "Google Werbung".
---

# Google Ads

Takes the Google Ads work off the user's hands: from "we want more inquiries from Google" to a campaign plan that can be imported into Google Ads Editor, plus tracking and launch checklists and a plan for the first 30 days. Built for SMBs (local services, trades, clinics, B2B services, small shops) with budgets of roughly 10–100 € per day. State of knowledge: December 2026.

**Core idea:** In 2026 Google automates most of the bidding and matching. The automation is only as good as its signals. So this skill keeps keywords and location tight, makes conversion tracking clean and adds automation (broad match, AI Max, Performance Max) only as experiments once real conversions flow.

## Files

- `references/campaign-types.md` – which campaign type for which business and data level; AI Max, Performance Max, Demand Gen, Shopping; 2026/27 deadlines.
- `references/settings.md` – bidding ladder, learning phase, budget, location, networks, schedule, devices, audiences, auto-apply.
- `references/keywords.md` – keyword research with Keyword Planner, keyword map, match types, structure, negative keyword starter lists (EN/DE).
- `references/ads-assets.md` – responsive search ads, headline mix, pinning, Ad Strength, assets, editorial policies.
- `references/tracking.md` – conversion actions, enhanced conversions, offline import, calls, Consent Mode v2 in the EU/Germany.
- `references/landing-page.md` – landing page checklist and Google's destination rules.
- `references/optimization.md` – phases 0–5, weekly routine, common mistakes, benchmarks, changelog 2025–2027.
- `references/human-copy.md` – removes the AI fingerprint from ad copy. Mandatory before delivery.
- `templates/campaign-plan.json` – data format of the plan.
- `scripts/check_ads.py` – checks every headline/description/path against Google's limits and editorial rules.
- `scripts/export_editor_csv.py` – exports keywords, negatives and ads as CSV for Google Ads Editor.

## Workflow

### 1. Brief

Check memory or project files first, then ask in one round (max. 4 questions, only what is still unknown):
1. Business, website and the **one** service or product line to start with.
2. Goal and what counts as a result: calls, form inquiries, bookings, sales? What is a lead worth / what may it cost?
3. Area served (city + radius or regions) and daily budget.
4. Current state: existing Google Ads account? Conversion tracking, consent banner, Google Business Profile, CRM?

Derive the industry from the website. Read `references/campaign-types.md` and decide the campaign type by business model **and** data level (conversions per 30 days). For new accounts this is almost always one Search campaign.

### 2. Keyword research and keyword map

Follow `references/keywords.md`:
1. Seed list from the website's services + the customer's own words + location.
2. Volumes and ideas: Keyword Planner via a connected Google Ads tool if available; otherwise ask the user for a Keyword Planner export (CSV) or work from the website, search suggestions and competitor pages and mark volumes as estimates.
3. Filter by intent (buy/book/hire), drop job, DIY, free and info searches.
4. Build the **keyword map**: theme → ad group → keywords (exact + phrase) → landing page. Every ad group needs a matching page; note missing pages. If the landing-page skill is installed, offer to build them from `campaign-plan.json` (one page per `final_url`, H1 from the keyword theme, trust bar from callouts).
5. Negative keyword list from the starter lists, in all spellings.

### 3. Build the campaign plan

Fill `templates/campaign-plan.json`:
- Settings from `references/settings.md` (default: Maximize conversions, location "Presence", Search partners and Display off, AI Max off, auto-apply mostly off).
- Per ad group 2 RSAs with 12–15 distinct headlines and 4 descriptions (`references/ads-assets.md`), written in the user's language.
- Run all copy through `references/human-copy.md`, then `python3 scripts/check_ads.py plan.json` until it passes.
- Assets: ≥ 6 sitelinks with descriptions, ≥ 4 callouts, structured snippet, call, location, images, logo, business name.

### 4. Tracking and landing page check

Use `references/tracking.md` and `references/landing-page.md` to produce a short checklist of what must exist **before** launch: primary conversion actions, enhanced conversions, consent setup, call tracking, one landing page per ad group. If the website is reachable, check it yourself and name concrete gaps.

### 5. Deliver

1. A readable campaign plan (doc or page): goal, structure, settings table, keyword map, ads, assets, budget logic, tracking checklist, launch checklist.
2. `python3 scripts/export_editor_csv.py plan.json out/` → `keywords.csv`, `negatives.csv`, `ads.csv` for Google Ads Editor (Import → From file; always check the import preview).
3. The 30-day plan from `references/optimization.md`: what to check in week 1, 2, 4 and when to switch bidding.

If the user has a Google Ads connector with write access, never publish campaigns or change budgets without an explicit yes; create campaigns **paused** and let the user enable them.

### 6. Optimise (when the user comes back with data)

Ask for the search terms report, campaign stats (last 30 days) and conversion counts. Apply the routine in `references/optimization.md`: add negatives, fix ad groups with low CTR, move to Target CPA at ≥ 30 conversions/30 days, test broad match / AI Max only as an experiment with ≤ 10 % budget.

## Rules

- **Tie every recommendation to the account's data level** (conversions per 30 days, budget vs. CPA), not to what Google promotes.
- **Label claims:** Google's own performance numbers are Google's internal data, not proof. Say so when you use them.
- **Never invent volumes, CPCs or results.** Estimates are marked as estimates.
- **Ads must be true:** no unverifiable superlatives, no guarantees, prices and offers must match the landing page. No phone numbers in ad text (use a call asset).
- **Regulated industries** (health, legal, tax, finance): check Google's policies and local advertising law; in Germany e.g. HWG, UWG and professional rules. Flag this to the user instead of guessing.
- **Consent first in the EU:** tags only after consent; recommend a certified CMP.
- Copy must sound like a person: `references/human-copy.md` for every line.
