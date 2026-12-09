# Optimisation, KPIs, 30-day plan, changelog (state: December 2026)

Labels as in `structure.md`.

## 1. Ground rules

- **72 hours hands off** after launch and after every change. Collect changes per ad set and apply them **at most once a week**. [Meta; Practice]
- Judge on **cost per qualified lead / appointment / sale** from the CRM, not on Ads Manager CPL alone.
- At 10–150 €/day the difference between two ads is often not statistically measurable. Let a few clearly different concepts run, steer by qualified-lead cost and accept "Learning limited". [Derived]
- Don't auto-apply **Opportunity Score** recommendations (0–100); check each against these rules. [Derived]

## 2. KPI order

1. Cost per qualified lead / appointment / hire / sale (CRM)
2. CPL in Ads Manager (click-through only, since March 2026)
3. Landing page conversion rate (website leads)
4. Link CTR
5. CPM
6. Hook rate = 3-second video views ÷ impressions; hold rate = ThruPlays (or 15 s views) ÷ 3-second views
7. Frequency (7 days)

Compare creative KPIs to the **account's own median in the same placement group**, not to generic thresholds. [Vendor: Segwise]

Reference values (vendor data, order of magnitude only): Germany CPL median ~76.80 €, CPM ~14.80 € (Feb low ~9.81 €, Jul high ~32.28 €), CPC ~0.91 €, CTR ~1.68 % (Superads, Jul 2025–Jul 2026). US lead campaigns: CPL 27.39 $, CTR 2.70 %, CVR 8.54 % (WordStream 2026).

## 3. Decision rules

| Situation | Action |
|---|---|
| Ad spent **> 2× target CPA without a result** | Pause it. [Vendor; Practice] |
| Ad spent 1× target CPA without a result | Watch. |
| Ad gets almost no spend | Not a loser. Leave it or replace with a genuinely different concept (similarity problem). [Practice] |
| Delivery column shows **"Creative fatigue"** (cost per result ≥ 2× past level) or **"Creative limited"**, or 7-day frequency > ~3–4 **and** rising CPL | Add 2–3 new concepts / iterations of the tired winner. Start the replacement **before** pausing the winner. [Meta feature; Derived] |
| Cost per qualified lead below target for 7–14 days | Budget +20–30 % every 3–4 days, plus new concepts. No duplicating. [Practice; rule of thumb] |
| Leads cheap but bad quality | 1) form: Higher intent, more/clearer questions, close-form exits, SMS verification; 2) ad: state price/area/conditions more clearly; 3) after ≥ 4 weeks CRM data: value rule −50 % on the bad segment, later up to −90 %. [Practice; Derived] |
| CRM shows a bad placement | Account-level placement control or placement value rule. [Vendor] |
| Many leads, nobody reachable | Fix follow-up first (same day, deputy), not the ads. |
| Conversion leads requirements met (≥ 2–3 stages daily, 1–40 % target rate, 7 days) | Switch performance goal to Conversion leads in a new campaign or as a test. [Meta] |

## 4. Weekly routine (15–30 minutes)

1. Breakdown by ad: spend, results, CPL, link CTR, CPM, frequency, delivery column. Check 1/3/7/14-day trends.
2. CRM: leads of the week → reached, qualified, appointment, customer. Cost per qualified lead.
3. Apply the decision table once.
4. Diversity check of active ads (`creative.md` § 4).
5. Every second week: 2–4 new concepts from the matrix (ad-creative-generator), uploaded in one batch.
6. Note what changed and why (date, change, reason) in a change log.
7. Monthly: breakdowns by age, placement, region as **hypotheses** for value rules, not as a reason to exclude segments. [Practice]

## 5. The first 30 days

| Week | Do | Don't |
|---|---|---|
| 0 (before launch) | Tracking/legal checklist, form test, CRM routing, ads paused, user enables | launch without tested lead routing |
| 1 | Watch delivery and lead quality daily (call every lead); after 72 h first look at spend per ad | change budget, targeting or ads in the first 72 h |
| 2 | First decisions: pause > 2× CPA ads; check frequency; collect CRM feedback | judge concepts that had almost no spend |
| 3 | Upload 2–4 new concepts; check form quality; optional value-rule hypotheses | duplicate ad sets |
| 4 | Report: cost per qualified lead, best concepts, next concept wave; scale if below target 7–14 days | compare with numbers from before March 2026 without a note |

## 6. Reporting for clients

- Show click-through, engage-through and view-through separately; mark the **3 March 2026 attribution break** in any comparison. [Meta via press]
- Explain CPM seasonality (Feb low, Jul/Nov high).
- Incrementality for SMBs: region or time holdouts with CRM numbers (pause one region for two weeks, compare). Incremental attribution only for high-volume accounts. [Practice]
- One page: spend, leads, qualified leads, appointments/customers, cost per qualified lead, top 3 concepts (thumbnails), what's next.

## 7. Changelog 2025–2026

| Date | Change | Consequence |
|---|---|---|
| 15 Jan 2025 | Detailed targeting exclusions removed | interest fine-tuning is dead |
| Jan–Feb 2025 | Data source categories with restriction tiers (Core Setup for health) | practices: check dataset category |
| 2025 | Unified Advantage+ setup for Sales/Leads/App; value rules; budget sharing up to 20 % with ABO; Opportunity Score; "max. 6 ads" recommendation dropped | automation is the default |
| Sept 2025 | Lookalikes/source audiences from health and finance data restricted | no patient lists |
| 6 Oct 2025 | No political/social-issue ads in the EU | keep copy on the offer |
| 8 Oct 2025 | Up to 5 % spend per excluded placement, box ticked by default | untick |
| 30 Oct 2025 | Advantage+ leads worldwide; lead verification; CRM/CAPI expansion | leads campaigns automated by default |
| Jan 2026 | EU "less data" choice; 7/28-day view windows removed from the API | fewer signals |
| 3 Mar 2026 | Click-through = link clicks only; engage-through attribution; 5 s video threshold | break in time series |
| Mar 2026 | Stories and Reels share one 9:16 safe zone | design for 14 % top / 20–35 % bottom / 6 % sides |
| 19 May 2026 | Legacy ASC/AAC can't be created/changed via API | use unified Advantage+ campaigns |
| 29 Jul 2026 | Instagram Explore feed and Messenger Stories placements removed (API v26) | nothing to do |
| ~19 Aug 2026 | Ad-set-level placement/device/OS exclusions announced to go away | use account-level placement controls |
| 2 Aug / 2 Dec 2026 | EU AI Act Art. 50 transparency, machine-readable marking | no fake AI people |
| 13–28 Oct 2026 | GEM update; Meta's 50-results formula; next Andromeda generation | consolidate, diversify creative |
| 4 Nov 2026 | Automatic product showcase and "device reach" on by default in Sales ad sets | check defaults of new ad sets |

## 8. Popular practitioner claims, checked

| Claim | Verdict |
|---|---|
| One campaign, one ad set, broad + location only | Confirmed for SMB budgets (Meta's formula). Add min. age, customer exclusions, Employment category for jobs. |
| "Creative is the targeting", Meta needs many different ads | Direction confirmed; "different" means different sender/format/setting, not new hooks. |
| 3–6 ads per ad set | Outdated as an upper limit; 4–10 sensible at small budgets. |
| 50 conversions/week to exit learning | Confirmed (Meta). |
| Start with 30–50 $/day | Fine as a start, but then 50/week is only reachable at CPA ≤ 4–7 $. Accept "Learning limited". |
| Scale +20 % | Unproven, harmless. |
| Advantage+ creative enhancements all off | Too broad: text, music, background, animation off; visual touch-ups on. |
| Value rules: −90 % on everyone except men 35–55 | Technically possible, strategically questionable, illegal in recruiting (AGG) and not allowed in special categories. |
| Android −90 %, iOS gives better leads | No source; decide by own CRM data. |
| Website leads are better than instant forms | No independent study; compare cost per qualified lead. |
| Traffic only for followers; awareness almost never | Consistent with practitioners for performance goals. |
| Meta's engineering post tells you the account structure | Overstated: it describes infrastructure; the structure advice is in Meta's peak-season post. |
| 4 motivation pillars × 4 ads | Good briefing grid; needs visual difference per pillar; 16 ads under-funded below ~100 €/day. |
