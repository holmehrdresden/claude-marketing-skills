# Responsive search ads and assets

## RSA limits and setup

- Up to **15 headlines × 30 characters**, **4 descriptions × 90 characters**, 2 paths × 15 characters; minimum 3 headlines and 2 descriptions **[Google]** ([Help 7684791](https://support.google.com/google-ads/answer/7684791)).
- **2 RSAs per ad group** rated Good or Excellent; Google reports +6.6 % conversions from 1→2 RSAs and +3.7 % from 2→3 **[Google]** ([Help 9921843](https://support.google.com/google-ads/answer/9921843)).
- At least one keyword in the headlines; first 3 headlines should work together; legal notes in headline 1 or description 1.
- **Sentence case** beat Title Case and **shorter headlines** beat ones filled to the last character (Optmyzr, 1M+ ads, 2024) **[Independent]**. Keyword insertion and customizers barely changed performance.
- Always run `scripts/check_ads.py`.

### Headline mix (12–15 per RSA)

| Type | Count | German example | English example |
| --- | --- | --- | --- |
| Service + place (keyword) | 3–4 | Heizungsnotdienst Dresden | Emergency Plumber Leeds |
| Benefit / outcome | 2–3 | Wieder warm in 2 Stunden | Hot water back today |
| Proof | 2 | 4,9 Sterne aus 230 Bewertungen | 25 years, 4,000 repairs |
| Price / offer | 1–2 | Festpreis vor Arbeitsbeginn | Fixed price before we start |
| Risk reversal | 1–2 | Kostenloses Erstgespräch | Free quote, no obligation |
| Call to action | 2 | Jetzt Termin anfragen | Book a slot online |

Numbers, prices and proof must be true and visible on the landing page. Run every line through `human-copy.md`.

### Descriptions (4)

1. Main promise + concrete detail. 2. Proof + reason to trust. 3. Offer / process ("Anruf, Termin, Festpreis"). 4. CTA + what happens next.

### Pinning

Google: not recommended for most advertisers; if needed pin only 1–2 essential headlines with 2–3 variants per pinned slot **[Google]**. Optmyzr: partial pinning had the best CPA/ROAS, but pinning hurt conversion rate → a brand or legal decision, not a performance tactic **[Independent]**.

### Ad Strength

A checklist, not a performance metric: it doesn't affect serving, Ad Rank or Quality Score. Google claims +15 % conversions from Poor→Excellent (internal, Aug 2025) **[Google]**; Optmyzr found "Average" ads had the best CPA, CVR and ROAS **[Independent, 2024]** ([Optmyzr](https://www.optmyzr.com/blog/google-ad-strength-study/)). → Fix "Poor" (too few/similar headlines, missing keywords), never force "Excellent" at the cost of relevance.

## Assets

Use every relevant asset type, at least 4 types; account/campaign level preferred **[Google]** ([Help 7331111](https://support.google.com/google-ads/answer/7331111)).

| Asset | Recommendation |
| --- | --- |
| Sitelinks | **≥ 6 with descriptions** (link text 25 chars); +3.5 % conversions going to 6 **[Google]** ([Help 2375416](https://support.google.com/google-ads/answer/2375416)) |
| Callouts | ≥ 4 (e.g. "24/7 erreichbar", "Festpreis vorab", "Termine in 48 h") |
| Structured snippet | Header "Services/Leistungen" with ≥ 3 values |
| Call | Verified number, call reporting on; no virtual/premium/foreign numbers |
| Location | Via linked Google Business Profile |
| Images, logo, business name | ≥ 4 unique images **[Google]** |
| Price / promotion | Only with real prices/offers |
| Lead form | Option when the landing page is weak; check lead quality |

Automatically created assets can be switched off in account settings. Character limits for callouts/snippets (commonly 25) were not verified against Google's page — let `check_ads.py` warn and check in the UI.

## Editorial policies (summary)

No gimmicky capitals ("JETZT KAUFEN"), no repeated or excessive punctuation/symbols, no repetition, no odd spacing, **no phone numbers in ad text**, the ad must name what is promoted, no promotional wording in the business name **[Google]** ([Editorial policy](https://support.google.com/adspolicy/answer/6021546)). Health: restrictions on prescription drugs and experimental treatments; online pharmacies need certification ([Health policy](https://support.google.com/adspolicy/answer/176031)). National law (e.g. German HWG/UWG, professional rules for tax advisors, lawyers, doctors) must be checked separately.

## Quality Score

Diagnostic 1–10 per keyword from expected CTR, ad relevance and landing page experience, compared with the last 90 days; "not an input in the auction" **[Google]** ([Help 6167118](https://support.google.com/google-ads/answer/6167118)). Levers: tight themes and keyword in headline 1 (CTR), one service per ad group (relevance), one matching page per service with the same wording (landing page).
