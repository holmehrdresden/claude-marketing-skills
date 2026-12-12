# Craft rules: what high-end design does differently

The 20 "unslop" tips, checked and turned into rules with values. Most are long-standing typography and interface practice; where a tip is opinion, it says so. `assets/tokens.css` implements the defaults.

## 1. Remove before you add

- **Delete filler badges and redundant labels.** If a label repeats the heading ("FEATURES" over "Features that…"), delete it. Every element must answer "what would the visitor miss without it?"
- **Remove embellishments:** one treatment per element (border *or* shadow *or* fill), no ornaments, no decorative dividers.
- **Show the actual product.** A real screenshot, the real work, the real place. A product shot beats any illustration of the idea of a product.

## 2. Hierarchy

- **Enlarge the main feature.** One thing per screen is clearly biggest; secondary things are visibly smaller (at least 1.5× difference in size or weight).
- **Make headlines specific.** Name the outcome, the offer, the number. Swap test: if a competitor could use the headline unchanged, rewrite it.
- **Emphasise the CTA.** One primary button per view, the only element in the accent colour at that size; secondary actions as text links.
- **Group with spacing, not boxes.** Proximity: space inside a group < space between groups (e.g. 8–12 px inside, 32–48 px between, 96–160 px between sections).

## 3. Typography

| Rule | Value |
|---|---|
| Scale | modular, ratio ~1.25 (body 17–18 px → H3 22 → H2 34–44 → H1 48–80 on desktop); fluid with `clamp()` |
| Line length | 55–75 characters for body (`max-width: 65ch`) |
| Line height | body 1.5–1.7; headings 1.0–1.15 |
| Tracking | big headings slightly negative (−0.01 to −0.03 em); small caps/labels slightly positive (+0.04 em) |
| Wrapping | `text-wrap: balance` for headings, `text-wrap: pretty` for paragraphs; no widows in H1/H2 |
| Families | one family with two weights is enough; a second only with a reason (brand serif for display) |
| Italic | only for real emphasis or titles, never a random word in the headline |
| Mono | only for code, data tables, technical identifiers |
| Numbers | `font-variant-numeric: tabular-nums` for prices, stats, tables, counters, anything that changes or aligns in columns |

## 4. Colour

- **One accent colour** for actions and the key number; everything else neutral. Neutrals slightly tinted toward the brand hue instead of pure grey.
- **Contrast:** body ≥ 4.5:1, large text and UI parts ≥ 3:1 (WCAG AA). Check grey text on tinted backgrounds.
- **Surfaces:** 2–3 background levels at most (page, raised, inverted). Brand colour as a full section surface is stronger than a gradient.

## 5. Shape

- **Concentric radii: inner radius = outer radius − padding** (a 24 px card with 8 px padding holds a 16 px image). Mismatched nested corners are the most visible "unfinished" sign. If padding ≥ outer radius, the inner element gets a small radius (2–4 px) or none.
- 2–3 radius tokens (e.g. 6 / 12 / 24 + full for pills), used by role, not by mood.
- Borders 1 px, in a neutral 8–12 % darker than the surface.

## 6. Icons

- **One icon set, one stroke width (1.5 or 2 px), one size per context** (16 inline, 20 buttons, 24 features). No mixing filled and outline.
- Icons support scanning; they don't decorate. If you can't say what an icon adds, delete it.
- Arrows only on navigation links.

## 7. Alignment

- **Align by eye, not by pixels.** Optical corrections: a play triangle shifts ~8 % right to look centred; round icons slightly larger than square ones; quotation marks hang outside the text column; cap height, not the box, aligns text next to icons.
- One left edge per section; don't centre long text.

## 8. Design system

- **Use a design system**: tokens for colour, type, spacing (4/8 base: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128), radius, shadow. AI output drifts because every block invents its own values; tokens stop the drift. Start from `assets/tokens.css` or the brand's system.

## 9. States and feedback

- Every interactive element has **hover, focus-visible, active, disabled, loading** states; forms have **error and success**.
- **Add loading states** (skeleton in the final layout, not a spinner in the middle) and **animate useful feedback** (a submit turns into a check, an error shakes once). See `motion.md`.

## 10. Imagery

- Real photos of the work, product, place or team, or high-quality product mockups. Generated images only for scenes and products, never for fake people or fake results.
- One treatment for all images (same ratio family, same colour grade, same radius).
- Every image earns its place: a visitor should learn something from it.
