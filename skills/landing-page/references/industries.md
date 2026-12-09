# Industry playbooks

Pick the row, then read the section. Legal notes are facts for a check, not legal advice; output them as a review point for the client.

| Industry | Conversion goal | Strongest proof | Main legal trap | Funnel? |
|---|---|---|---|---|
| Trades, local services | call (emergency) or project inquiry | owner photo, own before/after, Google score with count, Meisterbrief | PAngV final prices, review notes | yes for projects, no for emergencies |
| Practices (physio, dental, OT/speech) | online appointment or call | team with qualifications, insurance types, next free slot | HWG §§ 3, 11, health data | short form |
| Tax, law, B2B, agency | first consultation with calendar | titles, specialisms, cases with numbers (B2B) | § 43b BRAO, § 57a StBerG, guarantees | short, then calendar |
| Recruiting | short application, no CV | team video, real team photos, pay range | AGG | yes, 3–6 questions |
| Hospitality, salon, retail | reservation, booking, route | photos of food and room, reviews | embeds (maps), reviews | only for groups/events |
| E-commerce, D2C | purchase | reviews with photos, returns next to button | PAngV, unit price, review note | quiz if variants |
| SaaS, apps, courses | trial, freemium, demo | real UI, platform ratings, customer logos | courses: FernUSG (check) | quiz for courses/apps |
| Real estate (agents) | owner lead via valuation | local sales, agent photo, score with count | "kostenlos" claims, star ratings | yes, valuation funnel |

## Trades and local services

- A test of 500 German trade websites (top 20 Google results, 5 trades, 5 cities) scored **2.12 of 9**: 88 % show no prices, 78 % no owner photo, half no testimonials, 15 % answer typical questions, 1 % offer online booking **[Study: DHZ 2025]**. Doing the basics beats most competitors.
- Two entries on one page **[Inference]**: an emergency strip with call button, response time and area ("24/7" only if true), then a project funnel: type of work (image tiles), scope, time frame, postcode, optional photo upload, contact details last. Photo upload allows a rough price range without a site visit and qualifies at the same time.
- 1KOMMA5° replaced a complex calculator with three one-click questions, then contact details, address confirmed on a satellite map, phone validated, promise "unverbindliches Angebot in 24 h" **[Vendor: Heyflow]**.
- Owner photo instead of the company van; answers to the 8–12 most common questions per trade.
- Own before/after photos are allowed (HWG doesn't apply). A price anchor ("Badsanierung ab X € pro m²") sets you apart from 88 %. For consumers it must be a final price incl. VAT (Kleinunternehmer: § 19 UStG note, never "inkl. MwSt.").
- Example in this skill: `examples/rohrwerk-notdienst` (call-first, Google Search).

## Health practices

- 64 % of Germans have booked a doctor's appointment online (Bitkom, Dec 2025); 58 % via portals, 25 % via the practice website **[Study]**. Primary CTA "Termin online buchen", phone + hours second. Physio/OT/speech: "Rezept erhalten? Termin anfragen" with prescription type, insurance (GKV/PKV/Selbstzahler), preferred times.
- Health data is special-category data: keep fields minimal, ask people not to type diagnoses into the form.
- **HWG**: no healing promises (§ 3). § 11 bans images of body changes used in an abusive, repulsive or misleading way, third-party statements if abusive or misleading, and ads aimed mainly at children under 14. **Before/after for operative cosmetic procedures is banned outright** (courts read "operative" broadly, fillers included; fines up to 50.000 €). Physio/OT/speech: testimonials and images not banned per se if not misleading. Heilpraktiker: strictest line, no efficacy claims, no healing-related testimonials, no before/after.
- Answer: free slots, insurance types, location with parking and accessibility, who treats.
- Example: `examples/corelab-physio` (Meta myth-vs-fact ad → appointment funnel).

## Tax advisors, lawyers, B2B services

- Legal pages: ~6.3 % conversion, ~600 words, 88 % mobile **[Vendor: Unbounce]**.
- Goal: a booked first consultation, calendar right after the form (66.7 % vs ~30 % booked) **[Vendor: Chili Piper]**.
- § 43b BRAO / § 57a StBerG: advertising only if factual about the professional activity and not aimed at a mandate in an individual case. A tax advisor's "fee waiver if unhappy" guarantees were ruled unlawful (LG Köln 2011, old). Allowed proof: titles (Fachanwalt/Fachberater only if held), memberships, articles, factually described case types, reviews with UWG/BGH notes. Risky: success rates, "Spezialist" without basis, outcome guarantees.
- Agencies and other B2B are not bound by this: case studies with numbers, client logos, founder's face. German B2B buyers ask about server location and AVV: put it in the FAQ.

## Recruiting

- Perspective's 12 recruiting pages: 10–42 % conversion, ~18 % average; 15–25 % counts as good on paid social. Job difficulty matters more than design **[Vendor]**. Baseline for classic job ads: 6 % click-to-apply **[Study: CareerPlug 2024, US SMB]**.
- Recommended: ~2 minutes, one question per screen, no CV, hardest qualifying question first, a pay range, one sentence on who does *not* fit **[Vendor]**.
- German funnel for trades, care, gastro **[Inference]**: team video and real benefits (pay range, vehicle, hours), 4–6 tap questions (training, experience, driving licence, start date, hours), first name, phone, WhatsApp consent. Thank-you: call back within 24–48 h.
- **AGG**: neutral titles or "(m/w/d)", no age limits, no "jung und dynamisch", no "Deutsch als Muttersprache" ("gute Deutschkenntnisse" if the job needs it), no photo, no questions on age, pregnancy, family plans, religion, disability, party or union. One unlawful question can shift the burden of proof; compensation up to three monthly salaries.
- Example: `examples/voltwerk-jobs` (Meta chat ad → 4-question application funnel in the hero).

## Hospitality, salons, retail

- 62 % of German restaurant guests prefer booking online (71 % of 18–29), 58 % find restaurants via Google Maps, TripAdvisor or OpenTable **[Study: Lightspeed × YouGov 2024]**. The page must match the Maps profile.
- Goal: reservation, call or route. Real photos of dishes and room, sticky "Reservieren · Anrufen · Route", today's opening hours, HTML menu with prices (not only a PDF), multi-step inquiry for groups and events (date, people, occasion, budget). Salons: booking widget in the hero, prices per service.
- Embedded Google Maps loads a third party: static map image with link, or two-click.

## E-commerce, D2C

- Baymard (30,000+ product pages, 2025): 52 % desktop and 62 % mobile "mediocre or worse"; 44 % hide returns on the product page though 60 % look for them there; 67 % show no total cost near the buy button; 81 % no unit price on multi-packs **[Study]**.
- One brand tested a dedicated landing page against its product page and **the product page won** **[Practice: Intelligems]**: split the same ad 2–3 weeks over 2–3 destinations, measure profit per visitor.
- A cold-traffic product LP pre-sells (problem, how it works, proof, offer) but its buy box carries the same mandatory info: final price, unit price where required, shipping, delivery time, returns next to the button. Price in the button works (Jones Road: "SHOP NOW | $38").
- Quiz only for products with variants.

## SaaS, apps, courses

- Visitor-to-trial 8.5 % without credit card vs 2.5 % with; trial-to-paid 18.2 % vs 48.8 % **[Vendor]**.
- Rule **[Inference]**: self-serve under ~50 €/month → trial or freemium with "keine Kreditkarte nötig"; team products or over ~300 €/month → demo with instant calendar. Courses: quiz ("Welcher Kurs passt?") or a free trial lesson. Real UI, not illustrations.
- Open risk: online courses with learning-progress checks may need approval under FernUSG. Flag it.

## Real estate agents

- Standard: valuation funnel (property type, plot size, living area, condition with image choice, region), **contact form before the result**, result page shows the value and invites a conversation **[Vendor: involve.me]**. 2–4 % static vs 4–7 % multi-step on mobile **[Vendor: Heyflow, unsourced]**.
- Lead quality is the main problem. Ask selling intent and time frame ("0–6 / 6–12 / über 12 Monate / nur Interesse"), show a **range**, say it is no formal valuation (kein Verkehrswertgutachten), offer an on-site valuation by the named agent with photo. McMakler filters with "Ich bin neugierig" **[Screenshot]**.
- "Kostenlos" must be unconditional (LG Stuttgart: "für Vermieter kostenfrei" misleading). The BGH star-rating case was an estate agent's website.
- Not researched: § 34c GewO mandatory details, energy certificate data. Flag them.
