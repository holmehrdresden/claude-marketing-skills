# Message match: the page keeps talking in the ad's sentence

## Evidence

- Cleanest test: swapping one **verb** in headline and CTAs to match the visitor's search gave **+31.4 %** trial sign-ups (1,274 visitors, 77 days, Unbounce/ConversionLab) **[Study, small sample]**.
- Keywords rated "above average" on landing page experience and ad relevance had ~87 % higher CTR, ~750 % higher conversion rate and 36 % lower CPC than "below average" ones (account data, not causal) **[Practice: Search Engine Land]**.
- Google: "choose a landing page that closely matches your ad and keywords"; a 20 % discount in the ad must be on the page; mirror the ad's CTA **[Platform]**. Meta: the page must work, be accessible and represent the advertised product or service correctly **[Platform]**.

## Meta / Instagram ad → page

| Ad element | On the page |
|---|---|
| Hook on the image / first line of primary text | H1 (same sentence or a tight variant) |
| Key visual (or video still) | Hero image, or a block that continues the format (chat, myth/fact card, receipt, notes) |
| Offer and price | Word for word, in hero or first price mention |
| CTA verb ("Bewerben", "Termin sichern") | Primary button uses the same verb |
| Tone and form of address (du/Sie) | Same everywhere, including form labels and thank-you |
| Brand colours from the ad | Same tokens (`brand-kit.json` from ad-creative-generator) |

Continue the creative format on the page: the Voltwerk example shows the chat from the ad, the Corelab example shows the myth/fact cards. People recognise it in a second and keep reading.

Cold traffic: don't ask for an offer before context. Problem → proof → first question.

## Google Search ad group → page

- Service + place in the H1 ("Rohrbruch Notdienst Dresden" → "Rohrbruch? In 45 Minuten sind wir da." with "Dresden" in eyebrow and title).
- One page per ad group. Words from headlines and descriptions reappear in subline, trust bar and CTA ("Festpreis vor Arbeitsbeginn", "Keine Anfahrtskosten", "4,9 Sterne aus 230 Bewertungen").
- Sitelinks that point to sections must land on them (`#preise`, `#bewertungen`).
- Final URL on the same domain as the display URL, no redirect to another domain, page reachable for Google's AdsBot (no bot wall, not blocked in robots.txt), accepts any URL parameters (`gclid`).

## Variants

Many ads → one variant per ad group, audience or offer. Change headline and copy first. Dynamic text via URL parameter (`?utm_content=hook-a`) only for small elements (verb, city, service) with a sensible default; every variant must stay true to its ad, because Google requires tracking templates to show the same content as the final URL.

## Instant forms vs. website

Meta lead forms bring cheap leads in two taps with lower commitment; the "higher intent" option adds a review step. A landing page is a natural intent filter and suits more expensive services and complex B2B **[Practice]**. Meta publishes no lead-quality comparison.

## In-app browser

Instagram and Facebook open links in their own browser: no shared logins, sometimes old engine, injected JavaScript, slower; ~31 % of mobile sessions **[Vendor estimate]**. Build light, no login, no third-party cookies needed, no "open in browser" prompt, correct autofill attributes, **test inside the real Instagram app**.

## Hand-off files between the skills of this repo

**From ad-creative-generator** (if present in the working folder):
- `brand-kit.json`: colours, fonts, logo path, tone (see `brand-kit.md`)
- per ad: hook, primary text, headline, CTA, format, image file → copy hook to H1, image to hero, CTA verb to buttons.

**From google-ads** (`campaign-plan.json`):
- `campaigns[].ad_groups[]`: `final_url`, `keywords`, `ads[].headlines`, `descriptions`
- `assets.sitelinks[]`, `callouts`, `call`
→ one page per distinct `final_url`. H1 from the strongest keyword headline, trust bar from callouts, sections for every sitelink URL that points to this page, phone from `assets.call`.

**From meta-ads** (`meta-plan.json`):
- `campaigns[].ad_sets[].ads[]`: `url`, `concept`, `pillar`, `primary_texts`, `headlines`, `cta`, `creative.files`; `offer`, `address_form`
→ one page per distinct `url`. H1 from the strongest hook of the ads pointing there, hero from the key visual of the best concept, one section per pillar used (problem, outcome, objection, offer, proof), Sie/du as in `address_form`. The page's Lead event must fire on real submit via Pixel + Conversions API (meta-ads `tracking.md`).

**To the other skills**: write `landing-pages.json` next to the pages:
```json
{"pages":[{"path":"notdienst/index.html","final_url":"https://example.com/notdienst","goal":"call","h1":"Rohrbruch? In 45 Minuten sind wir da.","primary_cta":"Jetzt anrufen","events":["lead_call_click","lead_submit"]}]}
```
google-ads uses `final_url` and the conversion events, meta-ads uses `final_url` as ad URL and the events for website leads; ad-creative-generator can reuse the H1 as a hook test.
