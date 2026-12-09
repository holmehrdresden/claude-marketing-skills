# Lead formats, instant forms, CRM, recruiting (state: December 2026)

Labels as in `structure.md`.

## 1. Which conversion location

| Situation | Conversion location | Why |
|---|---|---|
| Service, trade, B2B, no clean website Lead event yet | **Instant form, Higher intent** | works without Pixel/CAPI; quality via questions [Practice] |
| Website with a real Lead event via Pixel + CAPI and a matching landing page | Website, or "Website and instant forms" | Meta claims −14 to −24 % CPL for the combination (Meta's own hint, untested); now the default in leads campaigns [Meta via Practice] |
| Lots of questions before buying (emergency, consultation, practice) | Messaging apps (WhatsApp) or Calls | conversation is the qualification [Practice] |
| Recruiting | Instant form, 3 questions, no CV | lowest friction on mobile [Practice] |
| Shop | Website (Sales objective) | |

- No independent study proves that website leads are better than form leads. Practitioners (video 3) often see better quality from the website; Loomer calls the form's own questions "your best tool for managing lead quality". Decide by **cost per qualified lead** in the CRM, not by CPL. [Practice]
- "Website and instant forms" only if the website Lead event fires on the **real submit** (thank-you state), via Pixel + CAPI with the same `event_id`. Otherwise pick exactly one location. [Derived]
- Whether SMS verification and the website+form combination are already available in German accounts was not confirmed; check in Ads Manager. [Gap]

## 2. Instant form setup

**Form type:** *Higher intent* (adds a review screen before submit). *More volume* only for very cheap, high-volume offers. *Rich creative* when the offer needs explanation. [Practice describing Meta]

**Intro:** headline = the offer in plain words; 1–3 short lines or bullets: what happens after sending, how fast, what it costs (if fixed).

**Questions:** 2–4 **multiple choice** (fast on mobile, filters). Short answer only for one free field if really needed. Available: multiple choice, short answer, conditional, appointment request, slider. [Practice]

**Conditional logic:** an answer can lead to a follow-up question, to submit, or to a **"Close form" ending: contact data is NOT submitted.** Use it as a filter for out-of-area, wrong service, "just curious". [Practice describing Meta]

**Contact fields:** name, phone (and/or email). Prefill is on by default; turn **autofill off** if many contact details turn out wrong. **"Require SMS verification to submit"** where available. B2B: "require work email". [Practice]

**Privacy:** link to the privacy policy is mandatory; it must cover lead ads, CRM sync and CAPI for CRM. Custom disclaimer optional. Marketing consent (newsletter etc.) only as a separate, unticked checkbox. [Meta; Law]

**Ending screen:** say what happens next and when ("Wir rufen Sie heute bis 18 Uhr an"), plus a button: call business, WhatsApp, or website.

### Question sets per industry

| Industry | Q1 | Q2 | Q3 | Close-form exit |
|---|---|---|---|---|
| Trades (bathroom, roof, heating) | What is it about? (4 options) | When should it start? (asap / 1–3 months / later / just info) | Owner or tenant? / property type | outside area, tenant without landlord OK |
| Emergency service | What happened? | Address area (towns) | – | outside area → show phone number |
| Practice (physio, speech) | Which area/therapy? | Prescription available? (yes / no / private) | Preferred time (morning/afternoon/evening) | – (never ask for diagnoses or health details beyond what's needed) |
| B2B services | Company size | What do you need? | Timeline / budget range | private persons |
| Recruiting | Which role? (Geselle / Meister / Azubi / Quereinsteiger) | Experience / qualification | When could you start? | – (no age, photo, origin, gender questions) |

## 3. Conversion leads (optimise for qualified leads)

Performance goal *Conversion leads* optimises for a later CRM stage (qualified, appointment booked) instead of the raw lead. Official requirements: [Meta developer FAQ]
- at least **2, better 3 CRM stages**, uploaded **at least daily** (via CAPI for CRM: Zapier, Make, HubSpot, Pipedrive …),
- matching via `lead_id` or personal data,
- the target stage reached by **~1–40 % of leads within 28 days**,
- at least **7 days** of data; works for instant forms and website forms,
- not with bid adjustments in special ad categories.
- The often quoted "200 leads per month minimum" is **not** in Meta's FAQ.

Small practice with 20–50 leads/month: usually fails at daily CRM discipline, not volume. If nobody updates stages daily, stay on *Leads* and use CRM data for creative and value-rule decisions. [Derived]

Zapier: free CAPI events for lead ads (up to 100,000 lead events, Meta announcement Oct 2025). [Meta via press]

## 4. Lead routing and follow-up

- Meta stores instant-form leads only **90 days**: connect them **before launch** to CRM or sheet (native integration, Zapier, Make). [Practice]
- Automatic confirmation right after submit (email/SMS/WhatsApp), a named person **with a deputy** calls the **same day**, at the latest within 24 h. [Practice: Ostend] The famous "21×/100×" speed-to-lead multipliers have no traceable source; don't quote them. [Practice]
- Track per lead: reached? qualified? appointment? customer/hire? This is the data for scaling, value rules and conversion leads.

## 5. Recruiting funnel (Germany)

1. Special ad category **Employment** (see `structure.md`), radius around the company (≥ 15 km).
2. Ad: real employees, trade visible in the first frame, facts (hours, area, van, tools, training, pay range), title with "(m/w/d)". Test two openings (site scene vs. master statement) for 2 weeks, compare cost per short application. [Practice: Ostend Digital, Nov 2026]
3. Instant form: 3 multiple-choice questions, no CV, prefilled contact data ("CV and cover letter later").
4. Call back within 24 h, then meeting in the company. Count the submitted application, not the click.
5. Alternative: mobile quiz funnels (Perspective from 47 €/month, Heyflow, Typeform) with Pixel; CAPI support of these tools not confirmed. [Vendor]
6. Economics: the only concrete case (vendor, self-reported): 700 applications, 36 hires → ~5 % application-to-hire. Ask the user what his rate is. [Vendor]

## 6. What a lead costs in Germany

- Only large-sample German numbers (Superads via Ostend, Jul 2025–Jul 2026): **CPL median ~76.80 €** (monthly range 21.84–128.55 €), CPM ~14.80 €, CPC ~0.91 €, CTR ~1.68 %. [Vendor]
- US (WordStream/LocaliQ 2026): CPL 27.39 $, dentists 61.56 $, home improvement 42.95 $, physicians 32.14 $, career/employment 12.30 $. Order of magnitude only; the report has inconsistencies. [Vendor]
- Real benchmark = the account's own median and what a **qualified** lead is worth to the business. Ask: average order value × close rate = max. sensible cost per lead.
