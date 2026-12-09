# Anatomy of a landing page that converts

Evidence labels: **[Study]** primary research, law or standard · **[Vendor]** a tool vendor's own data · **[Practice]** agencies and practitioners without controlled data · **[Screenshot]** our analysis of 20 live pages (Dec 2026, see `examples-analysis.md`) · **[Inference]** conclusion from the sources. Research date: 8–9 Dec 2026. Full report with sources: the research summary in this skill's README section and `examples-analysis.md`.

## The one-sentence version

One page per ad or ad group, one conversion goal, H1 = the ad's sentence, and the first mobile screen holds the offer, one full-width CTA and one checkable proof ("4,8 ★ aus 127 Google-Bewertungen, Stand Dez. 2026"). Length follows price, how much explaining the offer needs, and how cold the traffic is.

## Every section answers one of four questions

CXL: a visitor wants to know (1) is what I'm looking for here, (2) is the information enough, (3) can I trust this page, (4) how long will it take **[Practice]**. If a section answers none of them, delete it.

No controlled study tests section order. The default below merges sources and screenshots **[Inference]**:

| # | Section | Job | Warm search traffic | Cold social traffic |
|---|---|---|---|---|
| 1 | Slim header | Logo, phone if calls matter, **no navigation** | Phone visible | Logo only |
| 2 | Hero | H1 = ad / keyword, subline, one CTA, one proof, real image | Contact right away | Problem or result first, CTA below |
| 3 | Trust bar | Review platform + score + count + date, seals with origin, real logos, case count | Short | Longer |
| 4 | Problem / "for whom" | Recognition, filter out wrong leads | Often skip | Required |
| 5 | Offer and benefit | What exactly, what it changes | Short | Detailed |
| 6 | How it works, 3–5 steps | "How long does it take?", **with times** | Yes | Yes |
| 7 | Proof in detail | Testimonials, cases, before/after (where allowed) | 2–3 | More, video |
| 8 | Objections / FAQ | Price, duration, insurance, area, risk | 4–6 | 8–12 |
| 9 | Price or price anchor | Remove cost uncertainty | Where possible | Where possible |
| 10 | Final CTA | Same CTA, proof next to it | Yes | Yes |
| 11 | Minimal footer | Impressum, Datenschutz, Cookie-Einstellungen | Required | Required |

Length: as long as the offer needs, not a word more. Word count (−18.6 %) and reading time (−19.4 %) correlate negatively with conversion across industries, yet legal pages with ~600 words convert at the median **[Vendor: Unbounce 2024]**.

## Conversion goal decides the hero and the sticky bar

| Goal | Hero element | Mobile sticky bar | Typical industries |
|---|---|---|---|
| Call | click-to-call with availability | Anrufen | emergency trades, car repair |
| Project inquiry | first funnel question as image tiles | Anfrage starten | trades, solar, renovation |
| Appointment | booking button (Doctolib etc.) or calendar | Termin buchen / Anrufen | practices, salons, consulting |
| First consultation | short form, calendar right after | Erstgespräch | tax, law, B2B, agencies |
| Application | first qualifying question, pay range visible | Jetzt bewerben (2 Min.) | trades, care, gastro |
| Reservation | reservation widget, today's opening hours | Reservieren · Anrufen · Route | restaurants, cafés |
| Purchase | product image, price, reviews, add to cart | In den Warenkorb | D2C, shops |
| Valuation / calculator | preview of the result, time badge | Bewertung starten | real estate, energy |

## Navigation out

HubSpot removed all exits on 5 pages: +0–4 % on free content, **+16 % and +28 %** on committed offers (trial, sales contact) **[Vendor]**. Stripe's paid-search page shows only the logo and "Visit our full website" **[Screenshot]**. Paid traffic never goes to the homepage.

## Hero

- Must say **what, for whom, where, and the result** in one screen. Only 10 of 42 funded SaaS homepages managed what+for whom, only 4 named a concrete result **[Practice: DIXI]**.
- 57 % of viewing time is above the fold, 74 % in the first two screens **[Study: NN/g 2018]**. Avoid "false floors" that look like the end of the page.
- Plain language: grade 5–7 copy converts at 11.1 % vs 5.3 % for academic copy **[Vendor: Unbounce]**. Short sentences, everyday words, explain trade terms.
- Show the result before the question: Homeday's phone mockup with a price range and "Bewertung in nur 2 Min." **[Screenshot]**. Persona + outcome card on a real photo ("Mark, Lehrer, 1.240 €", Taxfix).
- Hero video costs load time: replace with a still on mobile.
- Swap test: if a competitor's logo fits on your hero, rewrite the H1.

## CTA

- One goal ≠ one button. Call, WhatsApp and form are three roads to the same goal (contact). A low-threshold second step (30-second quiz, calculator) is fine if it leads to the same goal **[Screenshot: Impress]**.
- Repeat the primary CTA **3–6 times**: hero, after the process, after proof, at the end, sticky bar on mobile **[Screenshot]**.
- Button names action + result ("Festpreisangebot anfordern", "Rückruf in 15 Minuten"), never "Absenden" or "Mehr erfahren". Time promises work in recruiting ("Takes 2 minutes max!") when true.
- Risk-removing micro-copy under the button, only if true: "Für immer kostenlos. Keine Kreditkarte erforderlich" (monday.com), "Keine Anfahrtskosten in Dresden".
- 83 % of landing page visits are mobile **[Vendor: Unbounce]**. Sticky bar after the hero, with safe-area padding, never covering the focused element (WCAG 2.4.11).

## Forms and funnels

- "Fewer fields" is too simple: removing fields lost 14 % in one test, better labels won 19 %, more *relevant* questions won 226 % in another **[Practice, undated]**. Each question must make the offer possible or qualify the lead.
- Qualifying questions trade volume for quality: −12 % leads, **+22 % qualified leads** **[Vendor: involve.me]**. Always offer an honest "nur Interesse" option for time frame.
- Speed: 0.1 s faster mobile load = **+21.6 %** progress from form step 1 to submit **[Study, commissioned by Google]**.
- Calendar right after the form: 66.7 % of qualified submissions book vs ~30 % without **[Vendor: Chili Piper]**.
- In-app browsers (Instagram/Facebook) have no saved logins: correct `type` and `autocomplete` on every field so autofill still works.

### When to use a multi-step funnel

| Funnel wins | Classic page wins |
|---|---|
| cold mobile social traffic | warm search traffic with clear intent (emergency: call button beats any quiz) |
| 3+ answers needed (scope, place, time) | expensive B2B decision that needs explaining first (funnel goes below the content) |
| a personal result can be promised (price range, value, match, recommendation) | only an email address is needed |
| applications | product without variants |

Honest planning range: **+15–30 %** vs a long single form **[Vendor: involve.me]**. +300 % stories are best-case anecdotes.

Rules **[Practice/Vendor, consistent]**: 1 question per screen, 3–8 screens (3–5 for recruiting and shop), harmless first question, image tiles instead of typing, progress bar, conditional logic, contact details last, phone only if you will call, 44 px+ targets, trust signals between questions, test in Meta's in-app browser. Recruiting: hardest knock-out question first.

The German ad-funnel hybrid **[Screenshot]**: short pre-sell (hero, 3 benefits, proof) and the **first funnel question as tiles in or right under the hero** (McMakler, 1KOMMA5°, Perspective). That's what `lp.css` `.funnel` does.

Risks: weak leads ("nur mal schauen") and wrong numbers. Fix with time-frame or budget question, phone validation, call back within minutes, one sentence on who it's not for. Don't store abandoned inputs in Germany without a legal basis.

## Thank-you state

Repeat the ad's offer, give the next step with a time ("Rückruf innerhalb von 24 Stunden"), name the contact person (photo if available), keep the footer links. Fire the conversion exactly once on successful submit (`lp.js` pushes `lead_submit`).

## Proof

- Five reviews make a purchase 270 % more likely than none; likelihood peaks at **4.0–4.7 stars** and drops toward 5.0 **[Study: Spiegel Research Center]**. A perfect 5.0 from few reviews looks suspicious.
- Best proof seen live **[Screenshot]**: platform + score + exact count (thermondo 4,3 from 23.564), customers at their own house with name and town plus a concrete number (1KOMMA5°: "rund 3.500 € pro Jahr"), project data cards on testimonials (Enpal: date, kWp), exact odd numbers (Taxfix 5.131.812.095 €), seals with origin inside benefit cards (accountable: TÜV, BaFin), rating + count on every offer card (AbenteuerWege).
- German law: individual reviews need a note on **whether and how** they are verified (§ 5b Abs. 3 UWG); a star average needs **count and period** (BGH I ZR 143/23, 2024). Safe badge: "4,8 ★ aus 127 Google-Bewertungen (Stand: Dez. 2026)".
- Trust bar right under the hero; proof next to every CTA.

## Benchmarks (orientation only)

Median landing page 6.6 %, industries 3.8–12.3 % **[Vendor: Unbounce 2024]**. Google Search median conversion rate 8.18 % (US, Apr 2025–Mar 2026) **[Vendor: WordStream 2026]**. Rough rule for paid search SMB lead pages **[Inference]**: under 3 % = problem (except finance, real estate), 5–10 % normal, over 10 % strong. No reliable German benchmarks exist, and strict consent banners lower measured numbers.
