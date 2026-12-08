# From empty account to scaling

Thresholds are Google's, the order is an inference from the sources (December 2026).

| Phase | Steps | Move on when |
| --- | --- | --- |
| 0 Preparation | Google Business Profile checked (reviews, categories); one landing page per service with message match, short form, GCLID field; certified CMP, Basic Consent Mode v2, GTM only after consent | Page fast on mobile, imprint and privacy present |
| 1 Tracking | Native Ads conversion tag for form (success event, "One") with enhanced conversions; call asset + website calls via forwarding number with minimum duration; booking; tel:/WhatsApp/GA4 secondary; click window 30 (B2B 60–90) days; Tag Assistant test | Test lead appears, match rate OK |
| 2 Build | 1 Search campaign (2 if brand: brand/non-brand); partners and Display off; location "Presence"; 2–5 ad groups × 5–20 exact/phrase keywords; account negative list; 2 RSAs × 12–15 headlines, 4 descriptions; ≥ 6 sitelinks, ≥ 4 callouts, snippet, call, location, images, logo; AI Max off; auto-apply mostly off; create **paused**, user enables | Ads approved, Ad Strength not "Poor" |
| 3 Launch (weeks 1–6) | Maximize conversions; search terms weekly; add negatives; judge only after 2 conversion cycles or 2 weeks; no restructuring | Steady conversions, spam share known |
| 4 Feedback | GCLID + email in CRM; daily import of "qualified" and "won"; proxy values if leads differ | ≥ 15 qualified leads / 30 days |
| 5 Scale | Target CPA = 30-day CPA at ≥ 30 conv./30 days (or value-based at ≥ 15 with ≥ 2 values); broad / AI Max as experiment (≤ 10 % budget, ~250–1,000 clicks); then PMax with negatives, brand exclusions, offline import; Demand Gen only at budget ≥ 10× target CPA | Experiment beats control on **lead quality**, not just conversions |

## Weekly routine (10 minutes)

1. Search terms: add negatives (all spellings), add converting terms as exact/phrase keywords.
2. Conversions: count vs. real inquiries in the inbox/CRM — gaps mean tracking issues.
3. Budget: "limited by budget" + good CPA → raise budget; bad CPA → fix keywords/landing page first.
4. Ads: replace headlines that never get impressions after 4+ weeks; keep 2 RSAs per ad group.
5. Never change bid strategy, structure and ads in the same week.

## Common mistakes

| Mistake | Effect | Fix |
| --- | --- | --- |
| "Presence or interest" left on | Clicks from outside the area | "Presence" |
| Partners and Display on in Search | Cheap clicks, weak leads | Off, test later |
| Page views or clicks as primary goal | Smart Bidding optimises for worthless signals | One primary lead goal |
| GA4 import and Ads tag both primary | Double counting | GA4 secondary |
| Several funnel stages optimised | Conflicting signals | One stage |
| Thank-you page without dedup | Inflated conversions | Success event or transaction ID |
| Broad match without data | Cheap clicks, poor leads | Exact + phrase, broad later as experiment |
| No negatives, variants forgotten | Job/free/DIY traffic | List from day 1, all spellings |
| Judging after a few days | Wrong decisions | 2 cycles or 2 weeks |
| Target CPA too low | Volume collapses | Start at 30-day CPA |
| Old bid adjustments under Smart Bidding | No effect, confusion | Remove |
| Blind auto-apply | Bloated account, higher budgets | Only hygiene recommendations |
| AI Max upgrade unchecked | Old prices, wrong landing pages | Review assets and URLs, set exclusions |
| Enhanced conversions badly normalised / consent too late | Silent signal loss | E.164, lowercase; "granted" before conversion |
| Too many small campaigns | Data spread thin | Consolidate, portfolio or shared budget |

## Benchmarks (only as orders of magnitude)

WordStream/LocaliQ 2026 (13,474 US search campaigns, Apr 2025–Mar 2026, medians): CTR 6.64 %, CPC $5.42, CVR 8.18 %, CPL $66.69 **[Independent]** ([WordStream](https://www.wordstream.com/blog/2026-google-ads-benchmarks)).

| Industry (US 2026) | CTR | CPC | CVR | CPL |
| --- | --- | --- | --- | --- |
| Home & home improvement | 6.47 % | $8.33 | 8.05 % | $90.92 |
| Automotive repair | 5.56 % | $4.35 | 15.51 % | $29.96 |
| Physicians & surgeons | 6.61 % | $4.76 | 12.43 % | $40.04 |
| Dentists | 5.66 % | $8.00 | 10.67 % | $72.97 |
| Health & fitness | 5.81 % | $6.17 | 6.94 % | $67.36 |
| Personal services | 7.16 % | $7.17 | 12.34 % | $54.60 |
| Business services | 6.10 % | $5.87 | 4.85 % | $93.69 |
| Attorneys & legal | 5.87 % | $9.87 | 5.55 % | $131.63 |
| Apparel | 6.64 % | $4.44 | 4.50 % | $97.51 |

No methodologically sound DACH benchmark exists. Switch to the account's own data as early as possible.

## Changelog 2025–2027

| When | Change |
| --- | --- |
| May 2025 | AI Max for Search launched |
| Aug 2025 | PMax: search terms, campaign negatives, 50 search themes, device/age controls |
| Apr 2026 | Enhanced conversions web + leads merged; AI Brief, AI Max for Shopping |
| May 2026 | GML: journey-aware bidding (beta), campaign total budgets, Ask Advisor |
| 1 Jun 2026 | New delivery rule for weekday ad schedules |
| Jun 2026 | "Maximize conversions with target CPA" renamed "Target CPA"; Display → Demand Gen migration starts |
| 15 Jun 2026 | No new users for offline import via Google Ads API → Data Manager |
| Aug 2026 | LSA → pay-per-lead PMax (US first) |
| 1 Sep 2026 | Automatic AI Max upgrade of eligible Search campaigns (secondary source) |
| 23 Sep 2026 | No new Smart campaigns via API |
| ~21 Oct 2026 | Learning status max. 7 days; budget/target changes don't trigger learning |
| Feb 2027 | DSA auto-upgraded to AI Max |

Unverified for Germany: AI Brief in German, Ask Advisor, ads in AI Mode, pay-per-lead PMax, lead messaging in Demand Gen. Re-check Google's help pages before relying on these.
