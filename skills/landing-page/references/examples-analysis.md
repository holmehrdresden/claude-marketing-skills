# 20 live landing pages, analysed (8–9 Dec 2026)

Method: Playwright (Chromium), desktop 1440×900 and mobile 390×844 (iPhone user agent), cookie banner rejected or removed, full-page screenshots reviewed by eye. Several sites blocked the headless browser on desktop via Cloudflare (McMakler, Ridge, King Remodeling, Doctolib); Etepetete's lower sections didn't load. The sample leans to larger companies because small German trade, practice and tax-adviser pages couldn't be verified as good examples. Conversion rates of these pages are unknown: this shows what successful companies do, not what is proven to work. Screenshots are third-party material and are not stored in this repo.

To analyse more pages yourself: `node scripts/shoot.js` works on any URL saved as HTML; for live URLs use the same Playwright approach (reject cookies, scroll to trigger lazy loading, full-page screenshot at both sizes) and write down the pattern, not the copy.

| Page | Type | Most striking pattern | Transferable rule |
|---|---|---|---|
| thermondo.de | heat pumps, homepage as ad target | installer photo, 3-word headline, one CTA, Trustpilot 4,3 / 23.564, price anchor "ab 8.700 € nach Förderung" at the final CTA | price anchor next to the last CTA; brand colour only for highlights and CTAs |
| enpal.de | solar | timeline "Heute / Kurz danach / Wunschtermin / Woche 1 / Woche 4–6", project data on testimonials, test seal in hero; product row under hero distracts | process with times; "Alles aus einer Hand" is weak |
| drsmile.de → Impress | aligners, health | "Nr. 1" claim with footnote, "ab 99,70 €/Monat" early, 30-second quiz as second CTA level, practice finder by postcode, WhatsApp button | two CTA levels; price early; before/after only after HWG check |
| taxfix.de | tax app | deadline headline with date, persona card with result on photo, exact numbers, table of supported cases | odd exact numbers; eligibility table answers "does it work for me?" |
| homeday.de | property valuation | keyword first in H1, result inside phone mockup, "2 Min." badge; then a 39,000 px SEO article | show the result before the question; separate paid LP from SEO content |
| mcmakler.de | property valuation (mobile) | first question with 3 tiles in the hero (sell / buy / curious) | first funnel question on the page; "curious" filters weak leads |
| ottonova.de | health insurance | timely hook "JAEG 2027 beachten", stat cards with footnotes, segment picker, explained seals | timely, sourced hook; segment picker leads to separate pages |
| accountable.de | bookkeeping | full SaaS template look (centered, pill badge, coloured word, pastel) rescued by real UI, seals, review counts, "bis zu 500 €" guarantee | real proof outweighs the template look but doesn't replace own design |
| jonesroadbeauty.com | D2C beauty (US) | black/white + one red, price in the button, press band, founder quote | premium = fewer colours, more photography |
| ridge.com | D2C (mobile) | offer badge per product, named creator endorsement | named recommendation beats anonymous quote |
| linear.app | SaaS, design benchmark | left-aligned hero, real UI, one typeface, almost no colour, asymmetric columns | take the principles, not the (much copied) dark look |
| 1komma5.com/de | solar | employee photo in hero, "In 2 Minuten kostenloses Festpreisangebot" with 3 choice tiles below, customers in front of their own house | first funnel question under the hero; concrete savings in the quote |
| etepetete-bio.de | organic box | condensed caps headline, bullets with attitude ("Krumm, gerade, we don't care"), EU organic seal | tone of voice carries the brand |
| King Remodeling (Perspective) | recruiting subcontractors (US) | eyebrow "who + where", first question as photo tiles, "4.9 stars across 200+ reviews", benefits from the applicant's view | who and where above the H1; time promise in the CTA |
| Solar on Steroids | recruiting a designer (UK) | founder video, letter-style text with concrete numbers, signed by the co-founder | founder voice + numbers feels honest even unpolished |
| Working Adventures | application quiz | one question, four big cards, progress bar, privacy link | the ad sells, the funnel only qualifies |
| doctolib.de | booking platform (mobile) | search-first homepage, no LP | relevant only as booking target for practices |
| stripe.com (paid LP) | paid search | nav removed, headline = keyword, real checkout UI, logo wall | own paid page without nav; logos only if real |
| monday.com (paid LP) | paid search/social | headline describes the change, micro-copy under CTA, email field in mobile hero | remove risk under the button; inline field as first step |
| abenteuerwege.de | travel | real hiking photo, search field as CTA, 4 trust points, rating + count + price on every card | rating with count on every offer; own photo wall as proof |

## Eleven recurring patterns

1. Exactly one primary action in the first mobile screen, full-width; most repeat it 3–6 times.
2. Trust right after the hero: platform, score and count, seals with origin, press logos.
3. The first funnel question often sits on the page as tiles with icons or photos. It's the bridge between ad and form.
4. Process in 3–5 numbered steps, the best with times.
5. Testimonials feel real when they show the customer at their own house or project, with name, town, concrete number, date, platform.
6. Exact odd numbers beat round ones; claims carry footnotes.
7. Price anchors near CTAs.
8. Real people from the company (installers, coaches, doctors), real product UI or result mockups instead of stock and abstract illustrations.
9. Pages that double as homepage carry navigation and many exits; pure funnels strip everything. For ads: strip.
10. Premium comes from restraint: one accent, one or two typefaces, consistent radii, real photography, asymmetric layouts. The AI template look appears even at funded companies and is rescued only by real proof.
11. Several pages block headless browsers. Dangerous for ad landing pages: Google's AdsBot must be able to crawl.
