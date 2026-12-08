# Campaign types: what to run when

State: December 2026. Labels: **[Google]** = Google's own statement or data, **[Independent]** = third-party study or practitioner, **[Inference]** = conclusion from the sources.

## Decision rule

Start with **one tightly built Search campaign**. Add other types only when Search delivers steady conversions and lead quality flows back into the account.

Why: at 15–50 € per day and typical German CPCs of 2–8 €, an account gets roughly 2–25 clicks per day and 6–50 leads per month **[Inference]**. Campaign types that learn mostly from conversion data (Performance Max, broad match, AI Max) struggle at that volume. Practitioners advise lead-gen accounts not to start with Performance Max: it needs conversion history, offline imports and spam protection, and it can cannibalise Search **[Independent]** ([Search Engine Land](https://searchengineland.com/paid-search-lead-gen-tips-new-accounts-limited-budgets-435647)).

| Business | Start with | Expand to | When |
| --- | --- | --- | --- |
| Trades, local services | Search (exact/phrase, service + place), call + location asset | Performance Max with offline import; pay-per-lead PMax once available in your country | Search converts steadily, spam control and qualified-lead feedback in place |
| Clinics, practices | Search + call and booking conversions | Demand Gen only for remarketing/video | ~30 conversions / 30 days and budget headroom |
| B2B services (tax, agencies, IT) | Search, brand and non-brand separated | Value-based bidding with proxy values, later PMax | ≥ 15 qualified leads / month |
| Online shops | Shopping or PMax with Merchant Center feed + Search for brand and top terms | AI Max for Shopping, Target ROAS | ≥ 15 conversions with value in 30 days (Shopping: 20 in 45) **[Google]** |
| Existing Smart or DSA campaigns | Migrate to Search (optionally AI Max) or PMax | – | DSA is auto-upgraded to AI Max from Feb 2027 |

## AI Max for Search

Not a campaign type but a switch inside Search (since May 2025) with three parts: keywordless search term matching (behaves like broad), text customisation (Google writes headlines/descriptions) and final URL expansion (Google picks the landing page) **[Google]** ([Help 15910366](https://support.google.com/google-ads/answer/15910366)). Google claims ~14 % more conversions at similar CPA (internal 2025 data, non-retail) **[Google]**. No independent SMB lead-gen study exists.

- Since April 2026 steerable via **AI Brief** (text instructions for messaging, queries, audiences); English first, other languages unconfirmed. Mandatory disclaimers now show even with URL expansion **[Google]** ([Google Blog](https://blog.google/products/ads-commerce/ai-max-new-features/)).
- From 1 Sept 2026 eligible Search campaigns were upgraded automatically **[secondary source]** ([Common Thread Co.](https://commonthreadco.com/blogs/coachs-corner/google-ads-changes-2026)). Under AI Max a broad keyword identical to the query no longer gets exact-match priority → every top keyword needs its own exact version **[Independent]**.
- For existing accounts check: which AI Max parts are on, generated headlines (old prices, unallowed claims), URL expansion exclusions (imprint, login, careers, blog), conversions vs. real lead quality.
- **New SMB accounts: AI Max off** until tracking is reliable and conversions flow; then test as an experiment **[Inference]**.

## Performance Max

Much more transparent since Aug 2025: channel reports, search term reports, campaign-level negative keywords and shared lists, 50 search themes per asset group, device and age controls, asset-level stats and goal diagnostics **[Google]** ([Help 16451273](https://support.google.com/google-ads/answer/16451273)). Search partners cannot be switched off separately. Main risk for lead gen: spam leads from Display/YouTube inventory → only run it with offline import of qualified leads or lead values **[Inference]**.

**Pay-per-lead Performance Max** (successor of Local Services Ads): pay per lead, Google Business Profile required, calls as conversion goal, Target CPA only above 15 leads/month **[Google]** ([Help 17326561](https://support.google.com/google-ads/answer/17326561)). Rollout from August 2026, first wave US only. Offer it only if it is actually available in the account.

## Demand Gen, Display, YouTube

Demand Gen runs on YouTube (incl. Shorts), Discover, Gmail, Maps and Display. Minimum 5 $/day; for Target CPA Google recommends a daily budget of **≥ 10× the target CPA** **[Google]** ([Help 13695777](https://support.google.com/google-ads/answer/13695777)) → at 50 € CPA that is 500 €/day. For SMBs: remarketing or video testimonials at most, not a primary lead source **[Inference]**. Standalone Display campaigns move into Demand Gen (migration tool from June 2026, automatic into 2027); check placement and brand-safety exclusions first **[Independent]**.

## Shopping

Standard Shopping or PMax with a clean Merchant Center feed is the core. Feed quality (titles, GTINs, attributes, images, price/availability) is the main lever **[Inference]**. New in 2026: AI Max for Shopping, Smart Bidding Exploration with ROAS tolerance, campaign total budgets **[Google]**. Not covered here: Merchant Center setup details, CSS and DMA effects in the EU — check separately for EU shops.

## Smart campaigns

No new Smart campaigns via the Google Ads API since 23 Sept 2026; existing ones keep running, Google points to PMax, Search or Demand Gen **[Google]** ([Developer Blog](https://developers.google.com/ads/blog/posts/2026/06/changes-to-support-for-smart-campaigns)). Recommend migrating to Search.
