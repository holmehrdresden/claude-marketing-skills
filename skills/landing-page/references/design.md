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

The kit (`assets/lp.css`) is built to avoid these by default: left-aligned split heroes, rows with real images instead of icon grids, steps with times, proof with sources, two radii plus button radius from tokens, no gradients except a photo scrim.

## Craft rules that make it look expensive

- **Restraint + one bold choice.** One accent used only for actions; neutrals for everything else; one signature element from the brand. Before delivery, delete one decorative element.
- **Type contrast.** Max two families. Heading vs body with real contrast (weight extremes, ~3× size jump). Heading `letter-spacing` slightly negative for sans heads. `text-wrap: balance` on headings.
- **Measure.** 45–90 characters per line (`.lead` max 36em, body ~65ch).
- **Rhythm.** 4/8 px spacing scale; section padding 96–128 px desktop, 56–72 px mobile (`--band`); alternate backgrounds (`.band`, `.band--alt`, `.band--dark`), never the same surface twice in a row.
- **Asymmetry.** Two-column heads (H2 left, lead right), image/text rows that alternate, hero split 1.05/0.95.
- **Numbers.** `tabular-nums` for prices and stats; exact odd numbers; units and period.
- **Images.** Real photos of team, place, product, result. If none exist yet: Higgsfield images that look like the client's real situation (their trade, their city's look), no stock people smiling at the camera, no generic office handshake. Persona/outcome chip on a photo is fine (`.chip-float`). Hero image priority, everything else lazy.
- **Shadows** light and tinted, only on floating elements (chip, funnel card). Cards on light backgrounds use a 1 px border, not a shadow.
- **Motion** only for state (progress bar, accordion, sticky bar). Respect `prefers-reduced-motion`. No scroll-triggered fade-ins on everything.

## Accessibility = polish

WCAG 2.2 AA: text 4.5:1 (large 3:1), controls/focus 3:1, visible focus not hidden by sticky bars (2.4.11), targets ≥ 24 px (44–48 px for primary actions), labels on every field, errors in words. Body 17–19 px, line height 1.5–1.65. BFSG (since 28 Jun 2025) covers online services aimed at consumer contracts; micro-enterprises providing services are exempt (<10 staff **and** ≤ 2 Mio. € turnover/balance), but building to WCAG 2.2 AA is the simplest safeguard.

## Component inventory (lp.css)

| Class | Use |
|---|---|
| `.lp-head` / `--solid` | header over photo hero / solid header; logo + phone/CTA only |
| `.hero` + `.hero__grid` + `.hero__media` | split hero with real image; `.chip-float` for a fact on the photo |
| `.hero-photo` | full-bleed photo hero with scrim (emotional services, health, hospitality) |
| `.proof` | stars + score + count + date line under the CTA |
| `.trust` | 4 facts bar under the hero |
| `.pains` | problem or "what to do now" in 3 columns with top rule |
| `.steps` + `.step__t` | process with time labels |
| `.rows` + `.row` | alternating image/text benefits |
| `.quotes` + `.quote` + `.review-note` | testimonials with name, place, date and the § 5b UWG note |
| `.ba` | before/after pair (only where allowed) |
| `.offer` + `.price` | price anchor or offer card next to text |
| `.team`, custom split | real people |
| `.faq` | sticky heading left, `<details>` right |
| `.area` | service area chips |
| `form.funnel` + `.fstep` + `.opts` + `.opt` / `.opt--img` | multi-step funnel; `lp.js` handles steps, validation, UTM, events |
| `.final` in `.band--dark` | final CTA |
| `.lp-foot` | legal links only |
| `.mbar` | sticky mobile actions after the hero |

Brand-specific additions (signature element, special blocks) go into `brand.css`, not into `lp.css`.
