---
name: unslop-design
description: Turns AI-generated web design into pages that look made by people. Builds from real material (place, work, products, facts) instead of the generator's skeleton, then audits and fixes 50 AI-design tells. First wave covers glow, pills, icon cards, purple and scroll fades. Second wave covers the SaaS card kit, cream + terracotta, default fonts, slogan headlines and no photos on the first screen. Then finishes the craft (radii, numbers, contrast, states). Use for "unslop", "make this look less AI", "looks generic", "looks like a template", "make it high-end", a design review, or before delivering any page built with Claude.
---

# Unslop design

This skill makes pages that look designed by people, not generated. It works on anything that renders in a browser: a landing page from the landing-page skill, a site from another tool or a pasted HTML file. For a screenshot alone it produces a review only. The output is the fixed page plus a short report: material used, slop score before and after, and what the client still has to supply.

**Core idea, from our live comparison of 10 Show HN sites and 9 studio and brand sites (`references/human-vs-ai.md`):** the difference is not decoration but **material**. On human sites, real photos, products, places and facts carry the first screen, and the colours come from them. On AI sites, a headline, a subline, a button and a rounded mockup card carry the first screen, and the colour is a preset. Removing tells from a generated page gives "clean AI". You get there by starting from the material.

See `examples/before-after.jpg`, which shows four stages of the same tax advisor page:

1. The generated draft (score 52).
2. The tells removed (old score 0, still clearly AI, now flagged by #41).
3. Material first: real place, colours from the photos. **Rejected in review**: too short, too empty, photos looked generated, no people.
4. After the review: 13 sections, bright photos with people (placeholders), a consistent corporate design and teaser grids in the style of Vonovia and AOK.

## Files

- `references/baukasten.md`: **read first when building a page.** A section kit from 40 top German websites: header, hero variants A–D, quick access, teaser cards, splits, offers, image band, proof, promises, stories, news, CTA/contact, FAQ and footer. Each comes with rules, copy rules and SMB adaptation, plus page plans and measured page stats. Code: `assets/baukasten.css`. Contact sheets: `examples/research/baukasten/`.
- `references/what-good-looks-like.md`: **read first.** Rules confirmed in a yes/no review of 17 reference sites with holmehr: what counts as slop for SMB sites (empty, short, cool, no people), what is fine (real stats, labels, numbered steps), section count, image style, people as placeholders, typography from the client's corporate design.
- `references/human-vs-ai.md`: what the 19 live sites showed, measured and visual, and what transfers to small businesses. 
- `references/material-first.md`: the method. It covers collecting material, deriving colours, type and density from it, a conventional skeleton, and the swap and source tests.
- `references/tells.md`: 50 tells with severity and fixes. 1–40 are the first wave; 41–50 are the template itself ("clean AI"). Includes the scoring.
- `references/craft.md`: craft rules with values: hierarchy, type, colour, concentric radii, icons, optical alignment, tokens, states and imagery.
- `references/motion.md`: the micro-interactions worth having on websites, and which are app toys.
- `references/signature.md`: one brand signature per page, and hero ideas with cost and fit.
- `assets/tokens.css`, `assets/motion.css`, `assets/motion.js`: a small token system and dependency-free feedback animations.
- `scripts/audit.py`: static audit plus `--render` for measured checks in Chromium:
  - nested radii, contrast, tabular numbers, accent buttons
  - **photo share of the first screen, SaaS card kit, default type stack, cream/terracotta and black/acid-green palettes**
  - prints the slop score
- `scripts/audit_render.js`: the Playwright part.
- `examples/heizung/`: a heating installer site (Krause Wärmetechnik, fictional) built step by step only from the Baukasten: hero B, quick access, service cards, splits, promises, proof, project stories, suitability check, team, image band, FAQ, contact, emergency pre-footer. The corporate design is trade-like (Barlow Semi Condensed, blue + signal orange).
- `examples/kfz/` — Kfz-Werkstatt (fictional): task hero E with booking panel, offers, service grid, warranty block, jobs band, hours. Shows how to choose different sections per industry.
- `examples/steuerkanzlei/`: `before.html` (draft), `after-v1.html` (tells removed, still AI), `after.html` (material first), with screenshots. `examples/research/` holds the contact sheets of the 19 compared sites.

## Workflow

### 1. Capture
Get the page as files or a URL. Screenshot desktop at 1440×900 (first screen and full page) and mobile at 390×844.

### 2. Collect material (do not skip)
Follow `references/material-first.md` §1. List the place, work and products, people, facts and one hand-made thing that exist for this business. Ask the user once for what's missing: photos, address details, names, prices, hours, review count with date.
- Generated photos (Higgsfield) are allowed as marked placeholders, **including people** (team, consultation, at work): bright, natural, corporate style. Never present them as real customers, never fake results, never invent facts.

**Without material or facts, deliver a review and a request list, not a "finished" page.**

### 3. Audit
1. Run `python3 scripts/audit.py page.html --render`. It needs Node and Playwright; set `NODE_PATH` if `require('playwright')` fails.
2. Look at the screenshots with `tells.md` open and add what the script can't see: the swap test, uniform rhythm, slogan H1, colour without a source, missing specifics.
3. Write the findings as tell, where, severity and fix, and show the score.

### 4. Decide the direction (from the material and `what-good-looks-like.md`)
- **Sections:** list them first. A website for a service business usually has 10–14 (utility bar and header, hero, real key figures, services as photo teasers, target groups, process, prices, team, about, reviews, guides, FAQ, contact band, large footer). A landing page has fewer.
- **Images:** list them next. Aim for one or more per section, with people in most of them.
- **First screen:** which photo or object carries it (40–100 % of the first screen).
- **Colours:** 2–3 taken from the material, each with its source.
- **Type:** from the client's corporate design. If there is none, choose per industry and record it as the client's design system.
- **Density:** which section is dense on purpose, which is loose.

For ads landing pages, the material is the real photo of the job and the specific offer. Use no gimmick heroes.

### 5. Build from the Baukasten
Pick the page plan in `references/baukasten.md` and build only from its section types with `assets/baukasten.css`. Set the client's brand block (fonts, colours, radius). Don't invent new section layouts.

### 5b. Fix in this order (existing pages)
1. **Material and skeleton:**
   - Put the photo in place of mockup cards.
   - Keep a conventional header, footer and one primary action.
   - Vary the sections from the material (full-bleed photo, dense table, bleeding photo, captioned photo, facts).
   - No card frames around content.
2. **Remove** first-wave tells: badges, eyebrows, decorative icons, glow, glass, fake stats, vibe words, scroll reveals.
3. **Type:** scale, `text-wrap: balance`, ≤ 65ch, a headline that names what and where, no random italics.
4. **Colour and contrast:** the material colours, AA everywhere.
5. **Shape and details:** radius by role (small or none for content), concentric nesting, one border treatment, `tabular-nums`, optical alignment.
6. **States and motion:** hover, focus-visible, active, loading, error and success. Use the feedback animations from `assets/motion.*` and nothing on scroll.
7. **Copy:** specifics, and captions with facts. Run the human-copy guide of the landing-page or ad skill. Never invent numbers.

### 6. Verify and report
- Run the audit again: **score ≤ 4 and no H**. Then the swap test and the source test (`material-first.md` §4). A low score alone is not enough.
- Screenshot desktop and mobile and compare them with the before.
- Report: score before → after, the material used, the 5 biggest changes, anything left on purpose, and what the client must still supply (real photos to replace placeholders, facts to confirm).

## Rules
- **Material before layout.** A page made of type and boxes looks generated, however clean it is.
- **Decisions with a source.** Every colour, font and image must have a reason in this brand. Swapping cream for green is still a preset.
- **Convention in wayfinding, character in content.** Navigation, buttons and forms work like everywhere else; photos, words and colour make the page specific.
- **Tells are signals, not laws.** If the brand owns one (a bookshop in cream and serif), keep it consistently and say so.
- **Never invent proof.** Remove a fake number; don't replace it with another guess. Stats rows, labels and 01/02/03 steps are fine **with real numbers and real steps**.
- **Rich, not empty.** For SMB sites, an empty, short, cool page reads as slop even without classic tells. Fill pages with real content and photos instead of white space.
- **Accessibility and speed are part of craft:** contrast, focus, reduced motion, alt texts, 44 px tap targets, zoom allowed, mobile LCP ≤ 2.5 s.
- With the landing-page skill: use this skill's material step at the start (direction) and its audit at the end (before delivery).
