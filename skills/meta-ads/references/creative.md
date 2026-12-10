# Creative: concepts, matrix, formats, copy (state: December 2026)

Labels as in `structure.md`: [Meta] [Practice] [Vendor] [Derived] [Law].

## 1. What counts as a new concept

**A concept = persona × problem or desire × angle × format × sender × setting.** A new concept differs from the others on **at least 2 axes, at least one of them visual** (format, sender, setting). [Derived from Foxwell, DeFazio, Loomer, CTC]

Not a new concept, only an **iteration**: a new hook on the same footage, a new voiceover, other music, other captions, a shorter cut, another headline or colour on the same image, the same script read by another person in the same setting. [Practice: Foxwell, Search Engine Land]

Two different problems:
- **Fatigue:** a winner wears off → fix with iterations of that concept.
- **Similarity:** new ads get no spend at all → fix only with genuinely new concepts. [Practice: Foxwell]

## 2. The concept matrix

Fill one row per concept. The five pillars come from the practitioner videos (problem, outcome, objection, offer) plus proof; each pillar gets its **own sender or setting** so Andromeda sees real difference.

| # | Pillar | Question it answers | Sender (pick a different one per row) | Formats | ad-creative-generator templates |
|---|---|---|---|---|---|
| 1 | **Problem / pain** | What annoys them about the current situation? | owner on camera, text-only | 9:16 talking head, text static | `warning`, `x-signs`, `notes-app`, `search-bar`, `problem-solution` |
| 2 | **Desired outcome** | What does life look like afterwards? | the work/result, customer | 9:16 result clip, carousel, 4:5 static | `day1-day30`, `split-comparison`, `recipe-howto`, `stat-headline`, `before-after` (not for practices) |
| 3 | **Objection** | Why haven't they acted yet (price, time, trust, effort)? | owner/expert, FAQ text | 4:5 static, 9:16 talking head | `calc-example`, `cost-year`, `myth-vs-fact`, `not-for-everyone`, `lets-talk-numbers`, `price-anchor`, `reasons-table`, `forum-thread` |
| 4 | **Direct offer** | Why now? (real slot, real price, real deadline) | brand/text-only | 4:5 static, 9:16 story | `fixed-price`, `deal-tag`, `push-notification`, `wanted-offer`, `story-wanted`, `coupon`, `receipt`, `dont-buy-this` |
| 5 | **Proof / trust** | Who are you, does it work? | customer, employee, team at work | 9:16 behind the scenes, testimonial, UGC photo | `behind-scenes`, `chat-feedback`, `testimonial-video`, `greenscreen`, `ugc-photo`, `same-job` |

Recruiting replaces the pillars with: day in the job (employee), facts (pay, hours, van, tools), objection ("no CV needed", "Quereinsteiger welcome"), team/boss, direct "apply in 60 seconds". Templates: `chat-dialog`, `notes-app`, `story-wanted`, `behind-scenes`, `advertorial-article`, `forum-thread`.

Cheapest really different senders for local SMBs: owner or master craftsman on camera, an employee, a customer video, a pure text static, a before/after or progress clip of the work. Each is its own concept. [Derived]

Motion's 2026 data (vendor): text-only creatives have the highest "winner" rate (11.6 %), then product image with text (8.75 %), UGC (7.56 %). Only 5–8 % of all creatives become winners; small accounts find ~0.25 winners per month. [Vendor] → plan for many misses, keep production cheap (Shackelford: simple image → motion graphic → UGC/employee → full shoot).

## 3. How many ads

| Monthly budget | Start | New concepts |
|---|---|---|
| < 1,500 € (≤ 50 €/day) | 4–6 concepts, 4–8 ads | 2–4 every 2 weeks (4–8 per month) |
| 1,500–4,500 € | 5–6 concepts, 6–10 ads | 2–4 every 2 weeks (8–12 per month) |

[Derived from CTC (< 10k $/month: 8–12 new creatives), Foxwell (< 6 concepts too thin), Motion, Loomer (20–50 at once is waste)]

- Never launch 20+ ads at once on a small budget; most get no delivery and nothing is learned. [Practice: Loomer]
- 3–5 ads per launch wave is fine. The old "max. 6 ads per ad set" rule was dropped by Meta in 2025. [Practice]
- The 4 × 4 = 16 ads grid from one video is a good briefing grid but under-funded at < 100 €/day; use 4–6 concepts with 1–2 ads each. [Derived]

## 4. Diversity check before every launch

Tag each active ad: format (static, video, carousel, flexible), tone (UGC, founder, polished, meme/native), angle (problem, outcome/demo, objection, offer, proof). Too one-sided if **a format > 50 %, a tone > 40 % or an angle > 30 %** of active concepts (iterations of one concept count once; with fewer than 4 concepts the angle limit can't be met, so cover 4–5 pillars instead). 20–30 % should be unusual concepts. [Practice: Foxwell] `check_plan.py` runs this check.

## 5. Formats and specs

- Master format **9:16**, 1080×1920 (better 1440×2560 export). Since March 2026 Stories and Reels share one safe zone: keep **top 14 %, bottom 20–35 %, sides 6 %** free of text and faces. Feed statics **4:5** (1080×1350), carousels 4:5 or 3:4; 1:1 still supported but no longer recommended. [Vendor: Billo]
- Deliver both 9:16 and 4:5 yourself instead of letting Meta crop/expand.
- **First 2 seconds:** Meta: 46 % of online-purchase conversions from Reels happen in the first 2 seconds. Show the trade, product or result in the first frame; core message in 2 s. [Meta via press]
- Captions burned in, works without sound, no licensed music (the user can add music himself). [Practice]
- Video length: no reliable 2025/26 data. Rule of thumb: 15–30 s for offers, up to 60 s for talking-head explanations, first cut within 2 s. [Derived]
- Real people (owner, team, customers) with **written consent** beat stock and studio polish. ADCOMPANY (self-reported): selfie video instead of studio video cut CPL from 40 € to 22 €. [Practice]

## 6. Copy

Meta shows ~125 characters of primary text before "… more"; headlines are cut after ~40, descriptions after ~25–30 depending on placement. These are practitioner guidelines, not verified Meta limits. [Practice] `check_plan.py` warns above them.

Per ad:
- **2–3 primary text options** (max. 5 possible). They are iterations of one concept: same message, different opening line or length. First line = the hook, readable before "more".
- **2–3 headlines** (≤ 40 chars), **1 description** (≤ 30 chars, optional).
- **CTA button** that matches the next step: *Mehr dazu / Learn more* (website), *Registrieren / Sign up* or *Angebot einholen / Get quote* (forms), *Jetzt bewerben / Apply now* (jobs), *Jetzt anrufen / Call now*, *WhatsApp-Nachricht senden / Send WhatsApp message*, *Jetzt buchen / Book now*, *Jetzt einkaufen / Shop now*.
- **Facts instead of filler:** service, place, price as total price, availability, response time; for jobs hours, area, company van, tools, training, **pay range**. Put the key facts into the image too (OMR: position, place, pay, contract type in the creative). [Practice]
- **Sie or du, consistently** (no German study exists): *du* for trade recruiting, young B2C, lifestyle; *Sie* for practices, tax/legal, B2B decision makers. Never mix inside one ad. [Derived]
- **Never state or imply the viewer's personal attributes** (health, age, finances, ethnicity, religion …): "Physiotherapie bei Rückenschmerzen in Dresden" ✓, "Hast du Rückenschmerzen?" ✗. [Meta policy] See `legal-de.md`.
- Hooks that work for SMBs (practitioner patterns, not measured): a concrete number ("41 Minuten bis zur Tür"), the customer's own words ("Wasser aus der Decke, Sonntag 22 Uhr"), a direct callout of the situation ("Neubau in Radebeul geplant?"), a myth ("Rückenschmerzen? Liegen ist meist falsch."), a promise with a limit ("Nur 6 Termine im Januar").
- Run every line through `human-copy.md`. Max. one exclamation mark, no em dashes in German copy.
- **Emojis as line markers are fine** in primary text when they structure, not decorate: ✅ in front of each option, 📍 for the place, 👉 before the call to action or link line, 🦷/🔧 as a single industry marker. One per line, max. 5 per text, max. 1 in a headline, none inside a sentence. 🚀✨💡🔥 never. Sober brands (tax, law, B2B) use none.

### Primary text structures that work (German feeds, Dec 2026)

**A. Hook + ✅ list + CTA line** (comparison sites, trades, shops). The list lets people find their own case.
```
Was kostet ein neues Bad in Dresden 2026? 👉 Unsere Spannen, ehrlich aufgeschlüsselt:
✅ Wanne gegen Dusche: meist 7.500 bis 10.000 €
✅ Komplettbad 6 m²: meist 14.000 bis 22.000 €
✅ Festpreis nach dem Termin bei Ihnen
📍 Dresden und 25 km drumherum
```
**B. Three short fact lines with markers** (chains, practices with several locations): brand · promise · proof ("12x in Süddeutschland").
**C. Plain short paragraph** (owner voice, recruiting, sensitive topics): 2–3 sentences, no markers.

The headline repeats the image claim or adds the year/place ("Garagen 2026 zum Top-Preis" pattern); the description is the second benefit or the price note.

## 7. Patterns from current German ads (Dec 2026)

Collected from the Ad Library and feeds. Take the mechanics, not the content.

| Seen | What works | What not to copy |
|---|---|---|
| Lead platform for trades: "50 € je qualifizierter Anfrage", badge "Für Handwerksbetriebe", 2 trust points, CTA button in the image, footnote "keine Auftragsgarantie" | price per result as the hero number, audience badge (job, not personal attribute), the footnote that limits the promise | the stock "smiling craftsman": use real team or the work → template `fixed-price` |
| Agency: "Rechenbeispiel: so viel darf eine Bestellung höchstens kosten" (35 € cart × 35 % margin = 12,25 €) | a calculation the viewer can check, "Beispiel mit angenommenen Werten", free check as CTA | rows that don't add up; a red single word is fine in ads, not in holmehr's own CD → template `calc-example` |
| Craft platform: "Keine Grundgebühr im ersten Jahr · Provision erst bei Auftrag" as 3 icon cards | risk reversal spelled out as 3 short cards | stock person |
| Comparison site: image "Das kosten Garagen 2026" + pill "Preise vergleichen", primary text hook + ✅ list of variants, headline with 👉 and year | price curiosity + current year, self-selection list, ran for a long time | "Top-Preis" without proof; asterisk claims need the footnote → template `cost-year` |
| DIY retail: "Super Deal 14,99*", "Solange der Vorrat reicht", footnote UVP + validity | price tag hierarchy, PAngV-compliant footnote, seasonal background | a mascot you don't own → template `deal-tag` |
| Dental chain: carousel, one card per patient group ("Angstpatienten: in deinem Tempo", 3 benefit chips), primary text 🦷/🧡/📍 lines | one ad, several motives (Andromeda picks the card), fact lines with markers | addressing a condition directly ("Hast du Angst?"); stock patients → **segment carousel** in the format library |
| Finance app, 9:16 news look: real photo of the tax office sign, red label, "ø 1.240 €, du brauchst nur deine Steuer-ID" | concrete average, minimal effort promise, native news look | "sahnen ab" clickbait and group callouts tied to finances (Meta personal-attributes and UWG risk); averages need a source |
| Local physio and dentist: owners' photo, "Du suchst eine Physiopraxis? Melde dich", phone, email, address, QR code | real owners' faces, place in the text | contact data and QR codes in the image (unreadable on mobile, the CTA button does this), no reason to choose them → give one concrete reason (wait time, evening slots, parking) |

Rule of thumb from the set: the strong ads have **one number** (price, saving, result) as the biggest element, a **footnote** that keeps them honest and a **CTA in the image** that matches the button. The weak ones are business cards.

## 8. Advantage+ creative enhancements

Reportedly all on by default for new Sales/Leads/App campaigns (early 2026), and **duplicated ads switch them back on**. Turn off per ad: Advantage+ creative → Edit (single toggles or "All optimizations"). [Vendor describing Meta UI]

| Enhancement | German SMBs | Why |
|---|---|---|
| Text improvements / text generation | **Off** | rewrites prices, claims, Sie/du, HWG-safe wording |
| Music | **Off** | rarely on-brand; add music yourself |
| Background generation, image/3D animation | **Off** | invents settings, distorts products |
| Relevant comments | Off for practices and sensitive industries, else test | privacy/negative risk |
| Visual touch-ups | On | low risk |
| Image expansion / cropping | Only after safe-zone check; better supply formats yourself | sources disagree |
| Static-to-video | Test | cheap extra format, check result |
| Site links, catalogue overlays | On if relevant (shops) | |

Practitioners disagree (Loomer and Zerker are open to enhancements, video 4 says "all off"); the table is the safe default for German copy. [Practice]

## 9. AI visuals

- AI-generated product, scene and mockup images are fine (Higgsfield).
- **No photorealistic invented employees, patients, customers or testimonials.** UWG (deception), EU AI Act Art. 50 (transparency since 2 Aug 2026, machine-readable marking from 2 Dec 2026) and HWG overlap here. [Law via vendor; Practice: Shackelford]
- Meta adds an **"AI info"** label to ad images made or substantially edited with AI (resizing/colour correction don't trigger it). Expect it; don't fight it. [Meta via vendor]

## 10. Ad Library research (before briefing)

- facebook.com/ads/library, country Germany, search by **page name**, sort by "started running".
- Ads running **30, 60, 90+ days** are almost certainly profitable; many parallel variants of one concept signal scaling. [Vendor: Billo]
- For EU-delivered ads Meta shows reach and age/gender breakdowns (DSA); what exactly appears for commercial ads is inconsistent across sources, check live. [Practice]
- Note concept, sender, format, offer, CTA. Take the **concept**, never the content, logo, people or wording.

## 11. Hand-off to the ad-creative-generator

For each concept pass: pillar, persona, sender, format(s) (4:5 and/or 9:16), template from the matrix, hook (≤ 8 words for the image), the facts that must appear, CTA, and whether real photos exist. Put the returned file names into `meta-plan.json` → `ads[].creative.files`. For video concepts with real people write a script: hook (0–2 s), 2–3 points, CTA, shot list, caption text.
