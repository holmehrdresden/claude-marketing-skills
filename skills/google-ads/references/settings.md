# Settings for maximum conversions

State: December 2026. Labels as in `campaign-types.md`.

## Bidding ladder

| Data level | Strategy | Note |
| --- | --- | --- |
| New account, tracking works from day 1 | **Maximize conversions** (no target) | Default start |
| New account, tracking not yet reliable | Short phase Manual CPC or Maximize clicks, max. until 10–15 conversions | Practitioner habit, no current Google source **[Independent]** |
| ≥ 30 conversions in 30 days | **Target CPA** = average CPA of the last 30 days (adjusted for conversion delay) | **[Google]** ([Help 6268632](https://support.google.com/google-ads/answer/6268632)); since June 2026 simply called "Target CPA" |
| Leads with different values, ≥ 15 conv./month, ≥ 2 distinct values > 0 | Maximize conversion value → Target ROAS | No 0-value conversions, ≥ 4 weeks of data **[Google]** ([Help 14792795](https://support.google.com/google-ads/answer/14792795)) |
| Shop | Maximize conversion value → Target ROAS at ≥ 15 conv. with value in 30 days (Shopping 20 in 45) | **[Google]**, undated best-practice PDF |
| Low volume across campaigns | Portfolio strategy or shared budget | **[Google]** |

A too-low Target CPA costs volume. Test new targets with "Save as experiment".

## Learning phase (rewritten by Google ~21 Oct 2026)

- Status "Learning" lasts **max. 7 days**, ads keep serving **[Google]** ([Help 13020501](https://support.google.com/google-ads/answer/13020501)).
- Triggered only by: new/reactivated bid strategy, adding/removing campaigns, ad groups or keywords, significant change of conversion goals.
- **Not** triggered by budget, target, creative or targeting changes.
- Still: evaluate over **2 conversion cycles or 2 weeks, whichever is longer**; avoid several target changes per cycle. The old "max. 20 % per change" rule is no longer Google's guidance; moderate steps remain sensible **[Inference]**.
- Structure changes cost learning time → build the structure right from the start.

## Budget

- A campaign may spend up to **2×** its daily budget on a day, max. **30.4×** per month **[Google]** ([Help 6385083](https://support.google.com/google-ads/answer/6385083)).
- Don't limit Target CPA/ROAS campaigns by budget if avoidable **[Google]**.
- Since 1 June 2026: if an ad schedule switches off whole **weekdays**, Google tries to spend the full monthly amount on the remaining days → "Mon–Fri only" raises daily spend **[Google]** ([Help 16913225](https://support.google.com/google-ads/answer/16913225)).
- Planning rule (no primary source): daily budget ≥ 1–2× target CPA; far below that, Smart Bidding gets too few signals **[Inference]**. Small budgets → one campaign, shared budget or portfolio.
- Experiments: ~1,000 clicks (min. ~250) and ≤ 10 % of budget **[Independent]**.

## Default settings for local SMBs

| Setting | Recommendation | Why |
| --- | --- | --- |
| Networks (Search) | Search partners **off**, Display **off** | Partners: cheap clicks, weak leads; test later, time-boxed **[Independent]** ([SEO-Day](https://www.seo-day.de/news/article/why-you-should-opt-out-of-google-search-partners?lang=en)) |
| Location option | **Presence** (Google default is "Presence or interest") | Only people in the area; "or interest" only for hotels, events, relocation **[Google]** definition ([Help 1722038](https://support.google.com/google-ads/answer/1722038)) |
| Location area | Real service area (city/radius/postcodes) | No sourced radius rule |
| Language | Language of the market; manual language targeting reportedly removed from Search/PMax since Sept 2026 → language comes from ad + landing page | **[secondary source]** |
| Ad schedule | 24/7 unless leads outside hours are worthless (e.g. call-only without staff) | Smart Bidding ignores schedule bid adjustments but respects on/off hours **[Google]** ([Help 2732132](https://support.google.com/google-ads/answer/2732132)) |
| Devices | No adjustments; −100 % only if a device provably never converts | Under Smart Bidding only −100 % works; with Target CPA a device adjustment changes the target **[Google]** |
| Audiences | Remarketing and customer lists as **Observation** | Not "Targeting" **[Google]** |
| Old bid adjustments | Remove | Ignored by Smart Bidding |
| AI Max, auto-created assets, text customisation | **Off** for new accounts; in health, tax, legal rather off permanently | **[Inference]** |
| Conversion goal | One primary lead goal (see `tracking.md`) | |

## Auto-apply recommendations

The Optimization Score measures how many recommendations were adopted, not business results.

| Off | On (with review) |
| --- | --- |
| Add keywords, broad match upgrade, target and budget changes, Search partner / Display opt-in, optimised targeting, automatic promotions, discount-code extraction (account setting since Oct 2026) | Remove redundant or conflicting negatives, remove non-serving keywords |

Sources: [HawkSEM](https://hawksem.com/blog/google-ads-auto-apply/) **[Independent]**; broad match recommendation can raise budget unless "keep budget" is chosen **[Google]** ([Help 10195720](https://support.google.com/google-ads/answer/10195720)).
