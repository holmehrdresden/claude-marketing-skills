---
name: landing-page
description: Builds a high-converting landing page for any business that matches the Meta/Instagram or Google ad sending the traffic, adopts the client's corporate design, reads human (no AI look) and meets German/EU legal rules. Static HTML with multi-step funnel, tracking events, screenshots and QA. Use when the user wants a landing page, ad landing page, lead page, funnel page, Bewerbungsseite, Anfrage-Seite or "Landingpage".
---

# Landing Page

Builds one finished landing page per ad group or offer: polished, in the client's corporate design, matched to the ad, legally clean for Germany, fast, and ready to upload. Based on research from December 2026 (anatomy studies, 20 analysed live pages, industry playbooks, German law). Evidence labels in the references: [Study], [Vendor], [Practice], [Screenshot], [Inference].

## Files

- `references/anatomy.md` – sections and order by traffic temperature and goal, hero, CTA, forms, funnels, proof, benchmarks. **Read first.**
- `references/industries.md` – playbooks for trades, practices, tax/legal/B2B, recruiting, hospitality, e-commerce, SaaS, real estate.
- `references/message-match.md` – turning a Meta or Google ad into the page; hand-off files with the other skills.
- `references/brand-kit.md` – measuring and adopting the client's corporate design; `brand-kit.json` format.
- `references/design.md` – visual richness rules, image shot list, craft rules, the AI-look checklist, component inventory of the kit and icon sprite.
- `references/copy.md` – writing like the business, ban list (DE/EN), before/after.
- `references/legal-de.md` – Impressum, consent, reviews, prices, HWG, BRAO/StBerG, AGG, BFSG, tracking consent.
- `references/tech-tracking.md` – performance targets, Google Ads rules, form backends, events, hosting, launch tests.
- `references/examples-analysis.md` – what 20 live pages do, 11 patterns.
- `references/qa.md` – acceptance checklist.
- Related skills: **unslop-design** (material-first direction at the start, design audit before delivery) and **seo** (indexing rules for ads pages vs. organic pages, titles, Google profile; `seo_check.py` before launch).
- `assets/lp.css`, `assets/lp.js` – the kit (layout, components, funnel logic, UTM capture, events). Brand never goes here.
- `assets/icons.svg` – line icon sprite, injected by build.py.
- `assets/starter/` – image-led page skeleton with every v2 section, `brand.css` token template, legal page shells.
- `scripts/extract_brand.js` – reads colours, fonts, buttons, logo from the client's live site.
- `scripts/fonts.sh` – self-hosts fonts (GDPR). `scripts/build.py` – inlines CSS/JS, converts images to WebP with dimensions. `scripts/shoot.js` – desktop/mobile screenshots. `scripts/qa.py` – static checks (legal, copy tells, contrast, third parties).
- `examples/` – three finished pages for fictional brands (trade emergency from Google Search, physio from a Meta myth/fact ad, recruiting funnel from a Meta chat ad) with screenshots.

Setup once per job: Node with Playwright and Python with Pillow (`pip install pillow`). If Playwright is global: `NODE_PATH=$(npm root -g)`.

## Workflow

### 1. Collect before designing

Look in the working folder first: `brand-kit.json` (from ad-creative-generator or an earlier page), ad files and copy from **ad-creative-generator**, `campaign-plan.json` from **google-ads**, `meta-plan.json` from **meta-ads**. Use what is there, ask only for gaps.

Then ask at most four questions, in the user's language, in one message:
1. Which ad or ad group sends the traffic (hook, visual, offer, CTA), and from where (Meta, Google Search, other)?
2. What is the one action a visitor should take (call, inquiry, appointment, application, purchase, booking)?
3. Offer and price (or price range), and what happens after the action (who calls back, how fast)?
4. What real proof exists: review platform with score, count and date; photos of team, place, work; numbers with source; seals; testimonials with permission?

Also needed for delivery (ask at the end if missing): website/domain, Impressum data, Kleinunternehmer yes/no, form backend or email, company size (BFSG).

Measure the corporate design: `node scripts/extract_brand.js <client-url> job/brand`, then assign roles as in `brand-kit.md`. No website: ask for logo, colours, fonts, or a screenshot.

**Never invent** reviews, numbers, quotes, seals, logos, people or legal data. Missing → a visible `TBD` placeholder and a question. `qa.py` fails on TBD, so nothing slips through.

### 2. Plan the page (show it in ~8 lines, then continue)

From `anatomy.md` and `industries.md`: traffic temperature, goal, H1 (from the ad), hero type (full-bleed photo with tile card / full-bleed photo with funnel / split with product image), sections in order, the CTA and its repeats, funnel questions (or call-first), proof per section, price display, signature element, legal check points for this industry. Several ads or ad groups → one page per group, shared brand and sections. Go ahead unless the user wants to review; the plan is cheap to change later.

### 3. Images

Real material from the client beats everything (owner, team, workshop, finished projects, customers at their place with permission). If there is none yet, generate with Higgsfield (`gpt_image_2_6`, quality high, 2k; mockups with transparent background): realistic scenes of this business's work and place, no faces staring at the camera, no stock-style handshakes, no text in images. Mark generated images in the delivery notes so the client can replace them with real photos. Reuse the ad's key visual in the hero when the ad came first.

Plan the shots first with the shot list in `design.md` (hero, one photo per tile answer, company in its place, team, owner, result details, final). A page needs roughly 8–12 images; this is what makes it look like thermondo or Enpal instead of a template. Generate up to 4 at a time.

### 4. Build

1. Copy `assets/starter/*` into the job folder, plus `assets/lp.css` and `assets/lp.js` for local preview.
2. `bash scripts/fonts.sh job "<head-font>:<weights>" "<body-font>:<weights>"` and fill `brand.css` with the tokens. Signature element and brand-only blocks go into `brand.css`.
3. Write the copy following `copy.md`: H1 from the ad, plain language, facts instead of adjectives, same du/Sie and CTA verb as the ad. Run the ban-list pass, add one concrete detail per section, cut 20 %.
4. Delete sections the plan doesn't need. Keep: one H1, trust right under the hero, CTA 3–6×, legal footer, sticky mobile bar, form privacy note, review note next to individual reviews, stars with count and date.
5. Set `data-endpoint` on the form (or leave empty for preview mode) and `tel:` / `wa.me` links.

### 5. Check

```bash
python3 scripts/build.py job dist
node scripts/shoot.js dist
python3 scripts/qa.py dist [--kleinunternehmer]
python3 ../unslop-design/scripts/audit.py dist/index.html --render --landing   # score ≤ 4, no H
python3 ../seo/scripts/seo_check.py dist/index.html --ad             # ads page: noindex, follow; drop --ad for an organic page
```
Look at all four screenshots and compare them with `examples/previews/`: if your page has less imagery or less colour than the examples, it is not finished. First mobile screen: H1, subline, full-width CTA, proof or first funnel question. Fix overlaps, orphans, weak contrast, empty areas, anything that looks like a template (`design.md` checklist). Re-run until `qa.py` exits 0 and the page looks like the client made it. Then go through `references/qa.md`.

### 6. Deliver

- The `dist/` folder (zip it) ready to upload, plus `shots/` screenshots.
- `landing-pages.json` (format in `message-match.md`) and an updated `brand-kit.json`.
- A short note: what is placeholder or generated and should be replaced, legal check points for this industry (from `legal-de.md`, as points to verify, not advice), tracking setup (events → Google Ads / Meta after consent), hosting steps, and how to test in the Instagram browser.
- If an ad doesn't exist yet: offer to build matching ads with ad-creative-generator, a Search campaign with google-ads or a Meta campaign with meta-ads, using the same brand kit and H1.

### 7. Iterate

Change only what got feedback. "Looks generic" → stronger signature element, more real material, less decoration. "Too long" → cut sections that don't answer one of the four visitor questions. After launch: split traffic between variants per ad, judge on qualified leads, not on form fills.

## Rules

- One page, one goal; no navigation; paid traffic never to the homepage.
- H1 continues the ad; first mobile screen has CTA + proof.
- Real proof with source and date, or a TBD. Nothing invented, nothing "echt" without a check.
- The client's design tokens decide; the kit decides layout only. At most one AI-look pattern.
- No third-party requests before consent; fonts self-hosted; conversion fires once, after consent.
- Industry law is flagged for the client, never decided by the skill.
- Images: Higgsfield or the client's own; never draw illustrations with SVG/CSS (small UI icons are fine).
