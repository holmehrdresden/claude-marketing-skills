# Design: polished, on-brand, no AI look

## The AI look is measurable now

- 1,590 Show HN sites checked with fixed DOM/style rules (Apr 2026): **22 % show 4+ AI patterns**, 32 % 2–3 **[Study: Krebs]**. Most common: gradient heroes (28 %), shadcn/ui look (23.5 %), centered hero in Inter (23.5 %).
- 58 % trust content less once they suspect AI made it; 61 % judge the product by the website **[secondary survey data via DIXI]**.
- The counter-look is a cliché too: cream (#F4F1EA) + serif + terracotta, near-black + one neon/vermilion accent, newspaper layout with hairlines and zero radius **[Practice, secondary]**. "No purple" isn't enough. Derive every decision from the client's brand and content.
- Single patterns are fine (a 3-step process or a stats row are good blocks). They become tells with round unsourced numbers, generic icons and uniform treatment.

## Tell checklist (aim for at most one hit unless the CD demands it)

- Inter/Geist for everything · centered hero with a pill badge above the H1 · one word in gradient or serif italic
- purple/indigo gradients · glow blobs · frosted glass cards · dark mode with mid-grey body text
- identical cards with an icon in a circle on top · bento grid · coloured card borders
- stats row with round numbers and no source ("500+ Kunden", "99 % Zufriedenheit") · logo marquee without results
- one radius for everything · no real people, abstract 3D shapes instead of product
- emojis in headings or nav · arrows and sparkles as decoration · two hero buttons "Get started / Learn more"
- a headline that would fit any competitor (swap test)
- an eyebrow over every section: keep a small label only when it carries information (place, date, step), never when it repeats the heading
- "clean AI": no tells left but no material either – headline + rounded mockup card, a preset accent colour. Fix it with the material-first method of the **unslop-design** skill (`references/material-first.md`) and run its audit (`audit.py --render`) as the last design pass.

The kit (`assets/lp.css`) avoids these by default: left-aligned heroes on real photos, rows with real images instead of icon grids, steps with times, proof with sources, two radii plus button radius from tokens, no gradients except a photo scrim.

## Visual richness: what separates a 2026 winner from a "clean" AI page

Screenshots of thermondo, 1KOMMA5°, Enpal, Taxfix, Zolar, Hello Fresh and German trade sites (see `examples-analysis.md`) show the same thing: **the winners are image-led and brand-coloured, not sparse.** Restraint applies to decoration, never to pictures, colour surfaces or proof. A page that is mostly white space and text reads as unfinished or generated.

1. **Every section carries a visual.** A photo, a brand-colour surface, a timeline, a big number or a funnel. No section is a plain heading plus paragraphs on white.
2. **Hero = full-bleed photo of the real situation** (`.hero-full`), scrim from the brand dark (`--scrim`), H1 + CTA left. Show the job, the place or the person the visitor will deal with. Set `--focus-pos` so the subject survives the mobile crop.
3. **The first funnel question lives in the hero** as 4 photo tiles (`.tiles` in `.hero-card`) or as the whole funnel. A tap preselects step 1 (`data-value`). This is the single biggest visual and CRO difference to amateur pages.
4. **Brand colour as surface** for 2–3 sections (`.band--brand`, `.band--dark`, `.band--tint`, `.photo-band`). Alternate: photo hero → light badges → tint → photo band → dark timeline → light → tint → photo final. Never two identical surfaces in a row.
5. **Big type.** H1 clamp(2.6rem, 6vw, 5.2rem), H2 up to 3.6rem, body 18 px. Headings weight from the brand (heavy for trades, lighter for health/finance).
6. **Numbers as a photo band.** Exact numbers with source line (`.stat small`) over a photo of the company in its place.
7. **Process as timeline** with icon, time label and short text, on dark or brand colour.
8. **Testimonials with a photo of the job** (`.quote__img` + `.quote__tag` "Auftrag · Ort"), initials avatar, never an invented face.
9. **Team section with a real group photo + one person and a quote** (`.team-feature` + `.person`). For mockups and fictional examples, show the team at work, not posing at the camera.
10. **Icons from the sprite** (`assets/icons.svg`, line style, `<svg class="i"><use href="#i-…"/></svg>`). In badges, timeline, ticks, funnel options. Never emojis, never generic 3D icons.
11. **Final CTA on a photo** (`.final-photo`), not on a flat colour block.

### Image shot list (plan before building, generate with Higgsfield if the client has no photos)

| # | Shot | Used in |
|---|---|---|
| 1 | Hero: the job/situation in the client's real setting, landscape 16:9, subject right of centre | `.hero-full` |
| 2–5 | One photo per answer of the first funnel question, square | `.tiles`, funnel `.opt` |
| 6 | Company in its place: van/building/practice front in the client's city | `.photo-band` |
| 7 | Team at work (group) | `.team-feature` |
| 8 | Owner/lead person, portrait, cut-out optional (`.person--cut`) | `.person`, FAQ |
| 9–10 | Result/detail shots | `.rows`, `.quote__img` |
| 11 | Calm wide shot for the final CTA (can reuse 1 with another crop) | `.final-photo` |

Prompt rules: the client's trade, their city's architecture, natural light, documentary style, people busy with the work, no eye contact with the camera, no text in the image, no logos of other brands. Hero and band images 2k landscape; tiles 1:1. Real client photos always win over generated ones; mark generated images as placeholders in the hand-off.

## Accessibility = polish

WCAG 2.2 AA: text 4.5:1 (large 3:1), controls/focus 3:1, visible focus not hidden by sticky bars (2.4.11), targets ≥ 24 px (44–48 px for primary actions), labels on every field, errors in words. Body 17–19 px, line height 1.5–1.65. BFSG (since 28 Jun 2025) covers online services aimed at consumer contracts; micro-enterprises providing services are exempt (<10 staff **and** ≤ 2 Mio. € turnover/balance), but building to WCAG 2.2 AA is the simplest safeguard.

## Component inventory (lp.css v2)

| Class | Use |
|---|---|
| `.strip` | thin live line above the header (who is on call, next slot); only if true |
| `.lp-head` / `--solid` | header over the photo hero / solid header; logo + phone + one CTA |
| `.hero-full` + `img` + `.wrap` | full-bleed photo hero, copy left, `.hero-card` or `form.funnel` right; `--focus-pos` on the img |
| `.hero` + `.hero__grid` + `.hero__media` + `.chip-float` | split hero (light), when the product is the image |
| `.hero-card` + `.tiles` / `.tile` | first funnel question as photo tiles; `data-open-funnel` + `data-value` |
| `.proof`, `.rating-head` | stars + score + count + date |
| `.badges` / `.badge` | four facts with icons under the hero |
| `.cards` / `.card` / `--tint` | problem, first help, for whom |
| `.photo-band` + `.stats` / `.stat` | photo section with exact numbers and source lines |
| `.timeline` (`.tl-ico`, `.tl-time`) | process with times, on `.band--dark` / `.band--brand` |
| `.steps` | light alternative to the timeline |
| `.rows` / `.row` | alternating image/text benefits |
| `.split` | two columns, e.g. the ad next to its claim (message match), chat mockup |
| `.quotes` / `.quote` (`.quote__img`, `.quote__tag`, `.quote__body`) + `.review-note` | testimonials with job photo, name, place, date, § 5b UWG note |
| `.team-feature` + `.person` / `--cut`, `.team` | team photo + owner quote / team grid |
| `.ba` | before/after pair (only where allowed) |
| `.prices` / `.price` / `--hl`, `.offer` | price ranges / offer next to a funnel |
| `.video` | video with poster |
| `.faq` (`.faq__h img`) | heading + image left, `<details>` right |
| `.area` | service area chips |
| `form.funnel` + `.fstep` + `.opts` (`--keep`) + `.opt` (`img` or `.ico`) | multi-step funnel; `lp.js` handles steps, validation, UTM, events |
| `.final` / `.final-photo` | final CTA, preferably on a photo |
| `.lp-foot`, `.mbar`, `.chat` | legal links / sticky mobile actions / WhatsApp chat mockup |
| Surfaces | `.band`, `--alt`, `--tint`, `--dark`, `--brand`, `--tight` |

Icons: `assets/icons.svg` (phone, clock, euro, truck, shield, award, wrench, calendar, check, drop, zap, home, pin, chat, users, arrow, camera, activity, heart, file, sun, coffee, star, play, whatsapp). `build.py` injects the sprite at `<!--ICONS-->`.

**Load order:** `lp.css` first, `brand.css` last (build.py enforces it). Brand-specific additions (signature element, special blocks) go into `brand.css`, not into `lp.css`. Tokens to set there: fonts and heading weight/tracking/case, `--brand`, `--accent` family, `--dark`, `--tint`, `--scrim` (RGB triple of the brand dark), `--stat-bg*`, radii.
