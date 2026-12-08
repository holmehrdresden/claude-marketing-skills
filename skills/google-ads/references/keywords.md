# Keyword research, keyword map, match types

## 1. Research workflow

1. **Seeds** — services from the website, the customer's own words ("Heizung geht nicht", not only "Heizungswartung"), product names, location modifiers (city, districts, "near me" / "in der Nähe").
2. **Volumes and ideas** — Google Ads Keyword Planner ("Discover new keywords", start with keywords or with a website). If a Google Ads connector is available, query it directly; otherwise ask the user to export the Keyword Planner results as CSV. Without data: use the website, search suggestions and competitor pages and mark every volume as an estimate. A Keyword Planner export can be large (tens of thousands of rows) — process it in code, not by hand.
3. **Intent filter** — keep transactional/commercial intent (hire, book, buy, price, near me, emergency). Remove job, DIY, free, definition and pure info queries (they go to the negative list or to content/SEO).
4. **Cluster** — group by service × intent. One cluster = one ad group = one landing page.
5. **Keyword map** — a table: `theme | ad group | keyword | match type | est. monthly volume | landing page | page exists?`. Missing pages are a launch blocker or must be built first.

The same keyword map is the basis for SEO page planning (one page per keyword cluster, H1 and FAQs from the cluster) — useful when the user also works on the website.

## 2. Structure

Google explicitly recommends consolidating campaigns and ad groups to pool conversion data **[Google]** ([Help 13020501](https://support.google.com/google-ads/answer/13020501)). Single-keyword ad groups (SKAGs) conflict with that and with close-variant/AI Max matching **[Inference]**.

- SMBs: **1–3 Search campaigns** (split by service line or budget priority), 2–5 ad groups each, **5–20 closely related keywords** per ad group.
- Separate **brand vs. non-brand** if the brand gets searched: cheap brand conversions otherwise inflate non-brand results.
- Adding/removing keywords and ad groups triggers learning → get the structure right at launch.

## 3. Match types (2026 evidence)

- **Exact** is the most efficient; **broad** brings the most volume at higher CPA.
- Optmyzr (May 2026, 30,000 accounts): in lead gen **phrase** has the biggest share of spend and conversions; broad "loses ground" more than in e-commerce **[Independent]** ([Optmyzr](https://www.optmyzr.com/blog/google-ads-match-type-performance)).
- Adalysis (~Sept 2025, 16,825 campaigns): exact leads on CTR, CVR and ROAS; broad gives cheap clicks with questionable lead quality; start with exact **[Independent]** ([Search Engine Land](https://searchengineland.com/broad-match-higher-revenue-per-conversion-cost-study-462142)).
- Google: broad + Smart Bidding = +25 % conversions with Target CPA — based on **2020** data **[Google, older]** ([Help 10195720](https://support.google.com/google-ads/answer/10195720)).

**Rule for budgets under ~30 conversions/month:** core keywords (service + place) as **exact and phrase**, Maximize conversions. Broad only as an experiment once conversion volume and tracking quality (qualified leads, not page views) are there. With AI Max every top keyword needs an exact version.

## 4. Negative keywords

- Account-level negative lists: up to **1,000 per account**, apply to Search, PMax, Shopping and more **[Google]** ([Help 11396330](https://support.google.com/google-ads/answer/11396330)).
- **Negatives do not match close variants** — add plurals, misspellings and word forms yourself **[Google]**. In German especially compounds and variants (Steuerberater / Steuerberatung / Steuerbüro).
- Review search terms weekly in weeks 1–6, then every 2–4 weeks (with AI Max: every 1–2 weeks, Google's advice).

### Starter lists (adapt per industry)

**German:** job, jobs, stellenangebot, stellenangebote, stellenanzeige, ausbildung, azubi, gehalt, lohn, praktikum, karriere, bewerbung, kostenlos, gratis, umsonst, selber, selbst machen, selber machen, anleitung, diy, tutorial, youtube, definition, was ist, wikipedia, pdf, muster, vorlage, gebraucht, ebay, kleinanzeigen

**English:** job, jobs, career, careers, salary, hiring, apprenticeship, internship, free, diy, how to, tutorial, youtube, definition, what is, wikipedia, pdf, template, used, second hand, cheap (only if you're premium), ebay

Industry extras: shops add "repair" or "spare part" where irrelevant; services add competitor names only with a deliberate strategy; clinics add "erfahrungen" / "reviews" only if those searches don't convert.
