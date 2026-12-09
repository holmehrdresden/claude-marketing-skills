# German / EU must-haves (fact base, not legal advice)

Enforced mostly through warning letters (Abmahnungen) from competitors and associations. Since 14 May 2024 the Impressum duty is § 5 DDG (formerly § 5 TMG, same content); TTDSG is now TDDDG. Output anything industry-specific as a **review point for the client**, never decide it yourself.

| Duty | Basis | On the landing page |
|---|---|---|
| Impressum | § 5 DDG | Name, address, legal form and representative, email + a fast contact route, register, VAT ID; regulated professions: chamber, title, professional rules. Footer link on every page incl. thank-you. |
| Privacy policy | Art. 13 GDPR | Footer link and link at the form; name every service (pixel, form backend, booking widget). |
| Cookie consent | § 25 TDDDG | Non-essential cookies, pixels and embeds only after opt-in; "Ablehnen" on the first layer, equal to "Akzeptieren"; nothing pre-ticked; withdrawing as easy as giving (permanent "Cookie-Einstellungen" link). A reject link without equal visual weight is invalid (EDPB); "Einstellungen" as the only alternative is invalid (BayLDA). |
| Fonts | GDPR, LG München I 3 O 17493/20 | Self-host. Google Fonts from Google: 100 € damages + cease-and-desist. |
| Video, maps | § 25 TDDDG | Two-click or preview image with link; youtube-nocookie is "friendlier but still not compliant". |
| Spam protection | § 25 TDDDG | reCAPTCHA only with consent; use honeypot (`.hp` in the kit), time check or a cookieless captcha. |
| Marketing contact after an inquiry | § 7 UWG, Art. 7 GDPR | Separate, unticked consent per channel (phone, email, WhatsApp), logged with time and route. The inquiry itself: privacy note, no mandatory checkbox (common practice). |
| Newsletter | § 7 UWG, Art. 6/7 GDPR | Double opt-in, confirmation mail without advertising, withdrawal note before consent, no coupling. |
| Customer reviews | § 5b Abs. 3 UWG (since 28 May 2022) | Next to individual reviews: whether and how authenticity is checked (also for quoted Google reviews). "Echte Bewertungen" only with a real check (UWG Annex no. 23b). |
| Star rating | BGH I ZR 143/23 (25 Jul 2024) | Average allowed, but with **total count and period**: "4,8 ★ aus 127 Google-Bewertungen (Stand: Dez. 2026)". |
| Prices | PAngV, § 19 UStG | B2C final prices incl. VAT; B2B may say "zzgl. MwSt."; **Kleinunternehmer never "inkl. MwSt."**, add the § 19 UStG note; unit price regardless of VAT status. |
| Health advertising | §§ 3, 11 HWG | No healing promises; no misleading before/after or thank-you letters; no before/after for operative cosmetic procedures (fillers count). |
| Lawyers, tax advisors | § 43b BRAO, § 57a StBerG | Factual information only, not aimed at an individual mandate, no vague guarantees or fee waivers. |
| Job ads | §§ 7, 11, 15 AGG | "(m/w/d)", no age/origin traits, no photo, only job-related questions; up to 3 monthly salaries compensation. |
| Accessibility | BFSG since 28 Jun 2025 | Online services aimed at consumer contracts (shop, booking; contact forms are named by IHK Stuttgart); EN 301 549 / WCAG 2.1 AA; accessibility statement; fines up to 100.000 €. Service micro-enterprises (<10 staff **and** ≤ 2 Mio. €) exempt. Build to WCAG 2.2 AA anyway. |

## Measurement and consent

- Google: auto-tagging appends `gclid`; the page must accept arbitrary parameters. EEA traffic needs Consent Mode v2 with `ad_user_data` and `ad_personalization`. In Germany **Basic mode with a certified CMP** is the safer route (Advanced sends data even after rejection). Saxony's DPA cites VG Hannover: Google Tag Manager itself needs consent (Jan 2026).
- Meta Pixel needs prior consent in Germany; a note in the privacy policy is not enough. Pixel + Conversions API deduplicate via the same `event_name` + `event_id` within 48 h. Whether CAPI may run without consent was **not** resolved: flag it.
- Conversion fires exactly once on successful submit, only after consent.

## Open points the skill must flag, not decide

§ 34c GewO details and energy certificate data for estate agents · "zahlungspflichtig bestellen" button and Omnibus reference price for discounts in shops · FernUSG approval for online courses · dentists' professional rules on "Spezialist" and price advertising · CAPI without consent · official DPAs of Formspree, Netlify, Brevo.

## Legal page templates

`assets/starter/impressum.html` and `datenschutz.html` are structure only, with TBD fields. Text must come from the client or a generator they trust (e.g. eRecht24, IT-Recht Kanzlei) and is their responsibility. Never invent company data.
