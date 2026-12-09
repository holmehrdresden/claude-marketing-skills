# German/EU rules for Meta ads (state: December 2026)

Legal information, not legal advice. When in doubt, flag it to the user and recommend a lawyer for the specific case.

## 1. Meta's advertising standards that hit SMBs most

- **Personal attributes:** ads must not state or imply the viewer's health, age, financial situation, ethnicity, religion, sexual orientation, criminal record etc. [Meta Transparency Center]
  - ✗ "Hast du Rückenschmerzen?", "Bist du über 50?", "Schulden?", "Als Mama kennst du das …"
  - ✓ "Physiotherapie bei Rückenschmerzen in Dresden: Termine diese Woche", "Für alle, die nach 50 wieder Sport machen wollen" (borderline: test wording), "Schuldnerberatung in Leipzig" (check financial category)
  - Talk about the offer, not about the person reading.
- Health & wellness: no unrealistic outcomes, no before/after that implies a body ideal, no shaming. [Meta]
- Political, electoral and **social-issue ads (SIEP) are not delivered in the EU since 6 Oct 2025** (TTPA regulation 2024/900). Meta classifies by ML + review, so commercial ads touching climate, migration, politics or "Fachkräftemangel" as a debate can be stopped by mistake. Keep copy on the offer ("Wärmepumpe mit Förderung" ✓, "Klimawende jetzt" ✗); appeal wrong rejections. [Meta]
- Financing/instalments may trigger the **credit special category**; job ads always **Employment** (see `structure.md`).

## 2. Consent and data protection

See `tracking.md` § 3: Pixel only after consent (§ 25 TDDDG), CAPI under the same consent, privacy policy covers lead ads, CRM sync, CAPI for CRM; privacy link in every instant form; no patient or other special-category data (Art. 9 GDPR) in custom audiences (DSA Art. 26(3) bans profiling with them).

## 3. Recruiting

- **AGG:** § 11 bans discriminating job ads; § 15 up to three monthly salaries compensation; § 22 a non-neutral ad is evidence of discrimination. → Title "(m/w/d)" or neutral wording; no "junges Team", "bis 30", "Muttersprachler", "belastbar und jung"; no form questions about age, photo, origin, family status. [Law]
- **Pay transparency:** the EU directive deadline (7 Jun 2026) was missed by Germany; the ministry plans implementation "by early 2027"; as of 8 Jul 2026 the legislative procedure had not started. A pay range is not yet mandatory for private employers but will likely be; recommend it now (it also performs better). [Law]
- Employment special category also applies to apprenticeship ads; under-18s can't be targeted. [Meta]

## 4. Practices and health professions (HWG)

- **§ 11 HWG** (outside professional circles) bans among other things: recommendations by celebrities/scientists, claims that health suffers without the treatment, thank-you/recommendation letters used in a misleading, abusive or repulsive way, and **before/after comparisons for operative plastic-surgical procedures**. [Law]
- OLG Frankfurt, 6 Nov 2025, 6 U 40/25 (not final): a **sequence of Instagram stories** can be prohibited before/after advertising even without side-by-side images. BGH I ZR 170/24: before/after images banned for hyaluronic treatments. [Law]
- Physio, speech and occupational therapy are generally assumed to fall under the HWG (§ 1), not finally verified. Treat patient testimonials and result images as risky. [Derived]
- Doctors/dentists: professional code allows only factual information; no praising, misleading or comparative advertising. [Law via sponsored source]
- No fear appeals, no healing promises ("schmerzfrei in 3 Wochen" ✗; "Ziel: wieder ohne Schmerzen Treppen steigen" ✓ as goal, not promise).

## 5. Everyone: UWG, PAngV, Impressum

- **Reviews (§ 5b(3) UWG):** if you show customer reviews, say whether and how you check they come from real customers. Fake reviews are always banned. Use only real reviews, with name/initials and date as permitted.
- **No misleading claims (§ 5 UWG):** "Nr. 1", "bester", "garantiert" only with proof. Numbers (response time, ratings, years) must be true and current.
- **Prices (§ 3 PAngV):** to consumers always total price incl. VAT; "ab"-prices must be realistic.
- **Impressum (§ 5 DDG)** on every landing page; page and Instagram profile link to it.
- **Testimonials/people:** real persons only with written consent (KUG/GDPR); employees too, and agree what happens when they leave.
- **AI content:** EU AI Act Art. 50 transparency since 2 Aug 2026; Meta labels AI images ("AI info"). No photorealistic AI people presented as real employees/customers/patients (UWG deception).

## 6. Transparency

Every ad delivered in the EU is public in the **Ad Library** for one year after last delivery (DSA Art. 39), incl. reach and age/gender data. Competitors and warning associations (Abmahnvereine) can check every claim. No profiling-based ads to minors (DSA Art. 28). [Law]

## 7. Copy check (run before delivery)

For every primary text, headline, image text and form text:
1. Does it describe the viewer's personal attributes? → rewrite to talk about the offer.
2. Health: fear, promise, before/after, patient story? → HWG check.
3. Job: "(m/w/d)", no age/gender signal, pay range present?
4. Superlative, guarantee, number, review? → proof exists and is current?
5. Price? → total price.
6. Social/political debate word? → remove.
7. Financing? → credit category check.

`check_plan.py` flags common German trigger phrases, but it is a helper, not a lawyer.
