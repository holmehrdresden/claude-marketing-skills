---
name: meta-ads
description: Plans and builds complete Meta (Facebook & Instagram) ad campaigns for small and mid-sized businesses – objective and structure for Andromeda, a creative concept matrix, ad copy, instant forms, tracking (Pixel + Conversions API, EU consent), German legal checks and a 30-day optimisation plan. Use for Meta Ads, Facebook Ads, Instagram Ads, Werbeanzeigen, social recruiting, lead ads, "Facebook Werbung".
---

# Meta Ads

Takes the Meta Ads work off the user's hands: from "we want more inquiries from Instagram and Facebook" to a campaign plan with settings, a concept matrix, finished ads, an instant form, a tracking and legal checklist and a plan for the first 30 days. Built for SMBs (local services, trades, practices, B2B services, recruiting, small shops) with budgets of roughly 10–150 € per day. State of knowledge: December 2026.

**Core idea:** Since Andromeda (2025/26) Meta picks the ad first and finds the audience through it. Targeting knobs are mostly gone; the creative is the targeting. So this skill keeps the structure minimal (one campaign, one ad set at SMB budgets), puts the work into **genuinely different creative concepts**, and makes the feedback loop clean (Pixel + Conversions API, CRM quality, German consent rules).

## Files

- `references/structure.md` – objective per business model, the 50-results formula, Advantage+ settings, audience and location, special ad categories, placements, bidding, value rules, attribution, learning phase, scaling.
- `references/creative.md` – what counts as a new concept, the concept matrix (5 pillars × sender × format), how many ads, diversity check, formats and safe zones, copy, Advantage+ creative enhancements, AI visuals, Ad Library research, hand-off to the ad-creative-generator.
- `references/lead-gen.md` – instant form vs website vs messaging vs calls, form setup and questions per industry, conversion leads (CRM), follow-up, recruiting funnel.
- `references/tracking.md` – account and asset setup, Pixel + Conversions API, consent in Germany, health/finance dataset restrictions (Core Setup), naming conventions, UTMs, lead routing.
- `references/legal-de.md` – German/EU rules that stop Meta ads: consent, Meta's personal-attributes policy, special categories, AGG, HWG, UWG § 5b, PAngV, political/social-issue ad ban, AI Act, Ad Library transparency.
- `references/optimization.md` – 72-hour rule, kill and scale rules, fatigue, KPI order, German benchmarks, weekly routine, 30-day plan, changelog 2025–2026, practitioner claims checked.
- `references/human-copy.md` – removes the AI fingerprint from ad copy. Mandatory before delivery.
- `templates/meta-plan.json` – internal working file of the plan (campaign, ad set, ads, instant form, tracking). Only for the scripts; the user never gets it as the deliverable.
- `scripts/check_plan.py` – checks the plan: structure vs budget, concept diversity, copy length, risky phrases (personal attributes, HWG, AGG), special-category conflicts, UTMs, enhancements.
- `scripts/build_setup.py` – turns the plan into **one setup document** in Ads Manager click order: before you start → campaign (name + every setting) → ad set (name + every setting) → ad 1, 2, 3 … (name + every setting and text) → instant form → checks before publishing. `meta-ads-setup.html` has a copy button on every typed value; `meta-ads-setup.md` is the same content for a doc.

## Workflow

### 1. Brief

Check memory or project files first, and read `brand-kit.json` / `campaign-plan.json` / `landing-pages.json` if they exist in the working folder (from the other skills). Then ask in one round (max. 4 questions, only what is still unknown):
1. Business, website and the **one** offer to start with (service, job opening, product line).
2. Goal and what counts as a result: form inquiries, calls, WhatsApp chats, booked appointments, applications, sales? What may a lead / an application / a sale cost, and what share usually becomes a customer?
3. Area served (city + radius) and daily budget.
4. Current state: Business Portfolio and ad account owned by the client? Pixel/Conversions API, consent banner (CMP), CRM or where leads go today? Existing photos/videos of owner, team, work?

Derive the industry from the website. Decide objective and conversion location with the table in `references/structure.md` and `references/lead-gen.md`.

### 2. Structure from the numbers

Compute before anything else (`references/structure.md`):
- **Max. ad sets = weekly budget ÷ (target CPA × 50)**, rounded down; below 2 → exactly one ad set. At 10–150 €/day this is almost always **one campaign, one ad set**, Advantage+ campaign budget, Advantage+ audience with location (+ min. age, language, customer exclusions) as the only hard limits.
- Job ads (incl. apprenticeships) → special ad category **Employment**. Financing offers → check the credit/financial category.
- Bid strategy Highest volume, attribution for leads 7-day click / 1-day engage-through / no view-through.
- Tell the user plainly that "Learning limited" is the normal state at small budgets and not a reason to rebuild.

### 3. Research and concept matrix

1. Look at competitors in the Meta Ad Library (ads running 30+ days, concepts with many variants). Use concepts, never copy content. If no browser is available, ask the user for 3 competitor page names or skip.
2. Build the **concept matrix** in `references/creative.md`: 5 pillars (problem/pain, desired outcome, objection, direct offer, proof/trust) × a different **sender** (owner, employee, customer, text-only, work/result) × a different **format** (9:16 video, 4:5 static, carousel). Each concept differs on at least 2 axes, one of them visual.
3. Start with **4–6 concepts, 4–10 ads total**. Plan the next 2–4 concepts for week 3 right away.
4. Run the diversity check (no format > 50 %, no tone > 40 %, no angle > 30 % of active ads).

### 4. Produce ads

- **Visuals:** if the ad-creative-generator skill is installed, hand it one brief per concept (pillar, sender, format, hook, the template suggested in `creative.md`) and use its renders. Videos with real people: write a short shot list/script for the owner or team instead of generating fake people. Images with Higgsfield only for products, scenes, mockups; **never photorealistic invented employees, patients or customers**.
- **Copy per ad:** 2–3 primary text options, 2–3 headlines, 1 description, CTA button, in the user's language with consistent Sie/du (`creative.md`). Facts instead of filler: service, place, price as total price, availability; for jobs hours, area, pay range.
- Run all copy through `references/human-copy.md` and `references/legal-de.md`.
- Instant form (if used): build it from `references/lead-gen.md` (Higher intent, 2–4 multiple-choice questions, close-form exits, privacy link, end screen with call/WhatsApp).
- Landing page (if conversion location is the website): if the landing-page skill is installed, offer one page per offer built from `meta-plan.json` (hook → H1, key visual → hero, CTA verb → button). The Lead event must fire on real submit via Pixel + CAPI.

### Cases the setup document covers

Set `conversion_location` per ad set and fill the fields of that case in `meta-plan.json`; `build_setup.py` then adds the matching setup and tracking steps automatically (`check_plan.py` errors if a required field is missing).

| Goal | Objective | `conversion_location` | Required fields | Extra sections in the document |
|---|---|---|---|---|
| Leads via Meta form | Leads | `instant_form` | `instant_form` + `instant_forms[]` | Formular-Leads (CRM routing, Lead Ads Testing Tool, CRM stages), UTMs for the ending-screen link |
| Leads via landing page | Leads | `website` | `identity.dataset`, `conversion_event` (Lead/Schedule/SubmitApplication/Contact), `tracking.cms`, `tracking.thank_you`, `tracking.domain` | Pixel + Conversions API step by step (dataset, domain, consent, event code with event_id, CAPI, test events, Core Setup check), UTMs + hidden fields |
| Both | Leads | `website_and_instant_form` | both of the above | both |
| Shop sales | Sales | `website` + `conversion_event: Purchase` | as landing page, `tracking.cms` (shopify/woocommerce/…) | Shop events (Purchase with value/currency, funnel events) |
| WhatsApp chats | Leads or Engagement | `messaging` | `messaging.number`, `greeting`, `questions[]` | WhatsApp setup (number, greeting, quick questions, lead labels) |
| Calls | Leads | `calls` | `phone`, `call_hours` | Call setup (number, availability, counting real calls) |
| Followers | Engagement | `profile` | – | – |

Awareness, Traffic for leads and App promotion are not built: they don't fit SMB lead or sales goals (`structure.md` § 2). If a landing page is needed, offer the landing-page skill; its `lp.js` already writes UTMs, `event_id` and `fbp`/`fbc` into hidden fields and pushes `lead_submit` with the same `event_id` for deduplication.

### 5. Check and deliver

1. Fill `templates/meta-plan.json` and run `python3 scripts/check_plan.py meta-plan.json` until it passes (warnings must be read and either fixed or explained to the user).
2. `python3 scripts/build_setup.py meta-plan.json out/` → `meta-ads-setup.html` + `meta-ads-setup.md`.
3. **Deliver exactly one document**, not CSVs or JSON (Meta Ads is set up by hand in Ads Manager, unlike Google Ads Editor imports). The user must be able to fill in every field by copy and paste, top to bottom. Publish `meta-ads-setup.html` as a page/artifact (or as a doc from the `.md` if the environment has a document type) and add, above the setup part, a short summary: goal and numbers, why this structure (formula), the concept matrix, and the 30-day plan from `optimization.md`. Values are written exactly as typed or picked in Ads Manager; selections are marked "auswählen", typed values get a copy button.
4. Write `brand-kit.json` if it does not exist yet, and keep `meta-plan.json` in the working folder so the other skills can read it.

If the user has a Meta Ads connector with write access, never publish campaigns, change budgets or upload audiences without an explicit yes; create everything **paused** and let the user enable it.

### 6. Optimise (when the user comes back with data)

Ask for the last 7/14/30 days per ad (spend, results, CPL, link CTR, CPM, frequency, delivery column) and the CRM view (how many leads were qualified / became customers). Apply `references/optimization.md`: nothing changed for 72 h after a change, pause ads at > 2× target CPA without a result, add 2–4 new concepts every 2 weeks, scale budget 20–30 % every 3–4 days only when the cost per **qualified** lead is below target for 7–14 days. Value rules only when CRM data over ≥ 4 weeks shows a clearly worse segment.

## Rules

- **Tie every recommendation to three numbers of the account:** weekly budget vs. CPA, qualified leads per month, dataset category (health/finance restrictions). Not to what Meta promotes.
- **Label claims:** Meta's own uplift numbers (−14 % CPL with Advantage+ leads, +18.9 % conversions from GEM, −28 % cost above 50 results) are Meta averages, test hypotheses, not promises.
- **Never invent results, reviews, team members or numbers.** Estimates are marked as estimates. No stock people; real people only with written consent.
- **Don't describe the viewer's personal attributes** ("Hast du Rückenschmerzen?", "Bist du über 50?"). Talk about the offer.
- **Consent first:** Pixel and Conversions API only with marketing consent via a CMP.
- **Practices and health:** HWG check, Core Setup check, no patient lists as audiences.
- **Jobs:** Employment category, "(m/w/d)", no age/gender signals, pay range in the ad.
- Advantage+ creative enhancements that rewrite text, add music, generate backgrounds or animate images: **off**; check again after every duplication.
- Copy must sound like a person: `references/human-copy.md` for every line.
