# Structure, settings and bidding (state: December 2026)

Labels: **[Meta]** official Meta docs/posts · **[Practice]** named practitioners (Jon Loomer, Foxwell, CTC …) · **[Vendor]** tool vendors' blogs/data · **[Derived]** conclusion of this skill.

## 1. How delivery works now

- **Andromeda** (retrieval, since Dec 2024, next generation Oct 2026) picks a few thousand candidate ads per person out of millions; **GEM/Lattice** rank them. Meta reports +2.4 % conversions from Andromeda and +18.9 % from the GEM update (Oct 2026). [Meta]
- Consequence: the ad itself decides who sees it. "Creative is the targeting" is practitioner shorthand, not a Meta quote, but the direction is confirmed. [Practice]
- How Meta groups "similar" ads (often called *Entity IDs*) is **not documented** by Meta. The only official tool is the *Creative diversity* column in Ads Manager (Low/Medium/High, "in development"). [Meta via Practice]
- EU: since January 2026 users can choose "less data / less personalised ads" (DMA). Expect weaker signals, so Conversions API and CRM feedback matter more. [Meta/EU Commission]

## 2. Objective per business model

Ads Manager offers Awareness, Traffic, Engagement, Leads, App promotion, Sales. For SMBs almost only **Leads** and **Sales** count. [Practice]

| Business | Objective | Conversion location | Performance goal (start → later) | Note |
|---|---|---|---|---|
| Trades, local services | Leads | Instant forms (Higher intent) or website | Maximize number of leads → Conversion leads once CRM stages flow back | Calls for phone-heavy trades (emergency) |
| Practices (physio, speech, dental …) | Leads | Instant forms, website booking or messaging apps | Leads / Conversations | Check dataset category (Core Setup) and HWG |
| B2B services, tax advisers | Leads | Instant forms ("require work email") or website | Leads → Conversion leads | Check financial category if credit/finance |
| Recruiting incl. apprenticeships | Leads | Instant forms (short application) | Leads | Special ad category **Employment** mandatory |
| Small shops | Sales | Website | Conversions (Purchase) → value from ≥ 30 purchases with ≥ 5 different values in 14 days | Very few purchases: optimise for a higher-funnel event (Add to cart) |
| Low-ticket offers (course, voucher) | Sales | Website | Conversions | |
| Chat inquiries, keyword DMs | Leads (or Engagement) | Messaging apps | Conversations | |
| Followers | Engagement | Profile | Profile visits | Volume only, no quality |

Never use Traffic or Awareness for lead or sales goals: they buy cheap clicks, not customers. [Practice]

## 3. How many campaigns and ad sets

**Meta's formula (Oct 2026 peak-season post):** ad sets below ~50 conversions per week cost about 28 % more per result. [Meta]

```
max. ad sets = weekly budget ÷ (target CPA × 50)     (round down; < 2 → build exactly 1)
```

Examples: 150 €/day = 1,050 €/week. At 30 € CPL → 0.7 → **1 ad set**. At 15 € → 1.4 → still 1. At 10–150 €/day an SMB practically never reaches 50 per week. "Learning limited" is the **normal state**, not a bug. More ad sets make it worse. [Derived]

Default: **one campaign per business goal, one ad set, Advantage+ campaign budget (CBO).** Add a campaign only for a different goal, an offer with different economics (e.g. emergency service vs. bathroom renovation), another location or seasonal product. [Practice: Loomer, CTC; Meta]

Below ~150 €/day: no separate retargeting, interest or lookalike ad sets. Meta already spends ~20–25 % on remarketing inside a broad ad set (Loomer's audience segment data). [Practice] One German agency (LeadCaptain) still recommends funnel-stage campaigns; at SMB budgets this contradicts Meta's own formula. [Derived]

Testing: below ~100 €/day put new concepts into the same ad set; use Meta's A/B test tool only for single clear questions (video vs. static, offer A vs. B). From ~100 €/day a split of ~30 % test campaign / 70 % main campaign is possible (ADCOMPANY). [Practice]

## 4. Advantage+ and audience

- Since 2025 Sales, Leads and App campaigns are built in one flow that defaults to **Advantage+ on**. A campaign counts as Advantage+ only while Advantage+ audience, placements and campaign budget are all on. Switching one off restores manual controls. [Practice describing Meta UI]
- Advantage+ leads available worldwide since 30 Oct 2025; Meta claims −14 % cost per lead, −10 % cost per qualified lead. [Meta via press] → test hypothesis.
- With Advantage+ audience, max. age, gender, custom audiences and detailed targeting are only **suggestions**. Hard limits are only: **location, minimum age, language, excluded custom audiences**. [Practice]
- Set: location = real service area; min. age only when needed (legal/age of buyer); language only if the ad is not German and audiences differ; exclude customers, employees, applicants already in the CRM (custom audience upload, only with a legal basis).
- Do not restrict max. age or gender. Detailed targeting exclusions were removed on 15 Jan 2025. [Practice]
- Health and finance: since Sept 2025 lookalikes and source audiences built from health/financial data are restricted; never upload patient lists. [Practice; DSA Art. 26(3)]

### Location for local businesses

- Radius around the business or a list of towns that matches the real service area (e.g. Dresden + 25 km). Check in Ads Manager which location types ("people living in", "recently in") are offered in 2026; this could not be verified. [Derived]
- Small radius = small audience = frequency rises fast. Watch 7-day frequency from week 2. [Practice]

## 5. Special ad categories

| Category | When | Automatic limits |
|---|---|---|
| **Employment** | every job ad, incl. apprenticeships and "Quereinsteiger" (EU since 7 Dec 2021) | age 18–65+, all genders, no postcodes, no location exclusions, **radius ≥ 15 km in Europe**, no lookalikes, no detailed-targeting exclusions, **no value rules/bid multipliers**. Under-18s can't be targeted, so school leavers are reached via parents or 18+. [Meta] |
| Credit / financial products | financing, instalment plans, loans ("in certain parts of Europe") | same type of limits; check before advertising "0 % financing". [Meta] |
| Housing | real-estate rentals/sales | same limits. [Meta] |

Advantage+ audience is available in special categories since late 2025. [Practice] Sources disagree whether the minimum radius is 15 km or 15 miles; Ads Manager enforces the right value. [Practice]

## 6. Placements

- Default **Advantage+ placements**. [Practice: Zerker advises against restricting]
- Since 8 Oct 2025 Sales/Leads campaigns may spend **up to 5 % per excluded placement**; the box "Allow limited spending to excluded placements" is **ticked by default** → untick if you exclude anything. [Meta via press]
- From ~Aug 2026 Ads Manager announces that placement, platform, device and OS exclusions at ad set level go away. Use **Account-level Placement Controls** (Audience Network, Marketplace, Right Column; overrides ad sets, up to 48 h to apply) or placement value rules. [Vendor/Practice]
- For lead accounts: let placements run; block one only when the CRM shows bad leads from it. [Derived]

## 7. Budget

- Daily budget ideally ≥ 1× target CPA so several results happen per week. Below that, accept "Learning limited", don't split, don't test in parallel. [Derived; rule of thumb]
- If the optimisation event happens fewer than ~10 times per week at the planned budget, optimise for a more frequent event that is still close to business (Lead instead of Conversion lead; Add to cart instead of Purchase in tiny shops) and measure quality in the CRM. [Derived; rule of thumb]
- Meta can move up to 20 % of budget between ad sets even with ad set budgets (ABO). [Practice]
- German CPM is seasonal: ~9.81 € in Feb 2026, ~32.28 € in Jul 2026, ~23.74 € in Nov 2025 (Superads). Plan more budget or lower expectations in Q4/summer peaks. [Vendor]

## 8. Bidding

| Strategy | Use |
|---|---|
| **Highest volume** | Default at start. [Practice] |
| Cost per result goal | Only with stable volume and a known CPA; daily budget ≥ 5× the goal (Ostend). [Practice] |
| Bid cap | Not for SMBs; chokes delivery before data exists. [Derived] |
| ROAS / value | Shops only, from ≥ 30 conversions with ≥ 5 different values in 14 days. [Practice] |

### Value rules (bid adjustments by segment)

- Adjust bids by **age, gender, location, OS, device platform, placement, audience label**: **+1 % to +1000 %, −1 % to −90 %**. Up to 6 rule sets per account, 10 rules per set, 4 criteria per rule (only 2 editable in Ads Manager). [Meta developer docs]
- Work with Highest volume and Cost per result goal; **not** with Bid cap/ROAS goal, **not** in leads campaigns with website + calls, **not allowed in special ad categories**. Rolled out unevenly; may be missing in some accounts. [Meta; Practice]
- −90 % does not exclude anyone, it makes the segment more expensive; if Meta still finds good conversions there, it keeps buying. [Practice]
- Use only when CRM data over **≥ 4 weeks** shows a segment with clearly worse lead quality. Step down: −50 % first, then up to −90 %. Never use blanket age/gender restrictions (Loomer: "backwards"), never in recruiting (AGG). The claim "iOS users give better leads" has no source; decide by your own CRM data. [Derived; Practice]

## 9. Attribution

- Since **3 Mar 2026** click-through counts only **link clicks** (incl. click-to-call, click-to-message, opening a lead form). Other clicks and engaged views moved to **engage-through attribution**; video threshold 5 s (was 10 s). Default: 7-day click, 1-day engage-through, 1-day view. View windows > 1 day removed from the API in Jan 2026. Numbers before/after March 2026 are **not comparable**; some accounts showed up to 30 % fewer conversions without any real drop. [Meta via press; Practice]
- For leads: **7-day click** (or 1-day click for fast decisions), engage-through 1 day only in prospecting, **view-through none**. Don't change it mid-campaign (can restart learning). [Practice: Loomer]
- *Incremental attribution* (2025) is a model; in Seer's test Meta rated 87 % incremental vs. 67 % in GA4. Only for high-volume accounts, not in learning. [Practice]
- "First conversion" counting exists as an optimisation option since late 2025. [Practice]

## 10. Learning phase and edits

- Official: an ad set leaves learning after ~**50 optimisation events in the 7 days after the last significant edit**. Vendor claims of a lower threshold (10) have no Meta source. [Meta]
- Adding a new ad no longer automatically restarts learning (2025). [Practice] Which edits count as "significant" and which budget change % restarts learning is not published for 2026: bundle changes, max. one batch per ad set per week. [Meta; Vendor]
- Meta dropped its old "max. 6 ads per ad set" recommendation in 2025; the technical limit is 50 ads per ad set (not re-verified for 2026). [Practice]

## 11. Scaling

- Scale only when the cost per **qualified** lead (CRM) is below target for 7–14 days. Compare 1/3/7/14-day trends first (Shackelford). [Practice]
- Raise the budget 20–30 % every 3–4 days and add new concepts at the same time. The 20 % step is an unproven but harmless rule of thumb. [Derived]
- Don't duplicate ad sets to scale; duplicates compete with each other. [Practice]
- New location or offer with different economics → new campaign, not a new ad set. [Practice]
