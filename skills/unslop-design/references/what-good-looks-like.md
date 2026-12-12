# What good looks like: reference sites and rules from a review with holmehr (Dec 2026)

We went through 17 reference designs together and checked every assumption with yes/no questions. The result corrects the purist reading of `tells.md`. **For small and mid-sized businesses, "slop" mostly means empty, short, cool and uniform.** It does not mean "has badges or cards". Our first two "after" versions were rejected even though they had no classic tells.

## Reference set (screenshots in `examples/research/references/`)

**Live sites**
- vonovia.de, aok.de: the benchmark, see below.
- adva-berater.de: tax advisor. Petrol colour, many sections, team.
- twentytwo-dresden.de: restaurant. Bold condensed type, dark cards, photo grid.
- haarhandwerk-dresden.de: hair salon. Script plus condensed type, gold and green.
- wilma-wunder.de, meraki (eatbu): restaurants.
- pitstop.de, hp.com, naturundstein.de, meine-steuer-berater.de.

**Pinterest pins**
- Agency, consulting, logistics and finance templates: green and lime, dark sections, collages, overlapping cards.
- Use them as **inspiration, not 1:1**.

## Confirmed rules (answers from the review)

| # | Question | Answer | Rule |
|---|---|---|---|
| 1 | Is my page slop because it is empty, short and flat? | Partly | Emptiness is one cause. Generated-looking photos, weak typography, a too-simple layout and **no people** are the others. |
| 2 | May stats rows, small labels and 01/02/03 steps be used? | Only with real numbers | Use them when the numbers and steps are real (years, clients, reviews with date, actual process steps). Leave them out if they would be invented. |
| 3 | Should full-width brand-colour sections and layered cards and badges be the standard? | Depends on the industry | Decide by industry, page goal and corporate design. Quiet industries (tax, law, health) get one strong brand colour, used in 2–3 bands. Hospitality, beauty and trades may be louder. |
| 4 | Are 10–14 sections the right length? | Depends | A website for a service business: 10–14 sections. An ads landing page: shorter (see landing-page skill). Never fewer sections than the content needs, never filler. |
| 5 | What makes Vonovia and AOK good? | Real photos with people; own typography and brand colour; lots of content that still feels calm | Photos with people in almost every teaser. Brand typeface and brand colour applied consistently everywhere. Length is fine when the structure is calm: clear section headings, teaser grids, generous but not empty spacing. |
| 6 | Generated photos of people as placeholders? | Yes, as placeholders | Generate team, consultation and at-work photos with Higgsfield. Mark them as placeholders in the delivery note and replace them with real photos. Never present them as real customers or real reviews. |
| 7 | Image style? | Bright, natural, corporate | Daylight, real situations, friendly faces, natural skin, true colours. No dark "film look" and no moody grading by default. |
| 8 | Typography? | From the client's corporate design | Always use the client's typefaces. If there are none, choose per industry and record the choice as the client's design system. |

## What the good references have in common

1. **People.** The team, consultations, customers and staff at work. A service business without faces reads as empty or generated.
2. **Images in almost every section**, often several: teaser cards with a photo, image grids, collages, team rows.
3. **A brand system that is consistent**: one typeface family (or a serif/sans pair), one brand colour used in large areas, the same image style and the same card style throughout.
4. **Many different building blocks in a calm order**, for example:
   1. Utility bar and header.
   2. Hero with a photo.
   3. Real key figures.
   4. Services as photo teasers.
   5. Target groups.
   6. Process.
   7. Prices.
   8. Team.
   9. About us with an image collage.
   10. Reviews with a note on how they are checked.
   11. News or guides.
   12. FAQ.
   13. CTA band with a form.
   14. A large footer with address, hours and links.
5. **Depth, used sparingly**: a card or badge overlapping a photo, an image breaking out of its band, a rating badge on the hero.
6. **Rounded image corners are fine** when they come from the design system and are applied consistently (Vonovia uses large radii on images).

## What still counts as slop (unchanged from `tells.md`)

- Invented numbers, invented testimonials and fake logos ("Ferrari, Tesla" as partners of a local business).
- Purple/indigo gradients, glow blobs, glassmorphism and sparkle icons.
- Generic copy that would fit any competitor (swap test).
- Interchangeable stock-looking people (models in suits high-fiving). Placeholder people must look like a real small business in Germany.

## Second review: the layout grammar of big German company sites

The first rebuild after the review was rated **2/10**. It still used my own skeleton: a label above every heading, the hero photo sitting in a box next to the text, and "process in steps". The feedback was to stop interpreting and to take the layout from real company sites, from many of them and not just two. We then screenshotted DATEV, ETL, Ecovis, Sparkasse, TK, Telekom, Deutsche Bahn, Viessmann and Vaillant, alongside AOK and Vonovia (`examples/research/references/`).

What almost all of them do:

| Element | How big companies do it | What I did wrong |
|---|---|---|
| Hero | **The photo fills the area edge to edge.** Two variants: (a) full-bleed photo with a white card or the text on it (DATEV, Sparkasse, TK, ETL); (b) a colour block on one side and the photo bleeding to the other edge, full height (Ecovis, Vonovia, Vaillant). | Photo as a rounded box next to the text, inside the content width |
| Hero headline | 2–5 words ("Persönlich gut beraten", "Den Ruhestand in Ruhe planen", "Jetzt ist Bestzeit."). The SEO phrase goes in the title tag and the text. | A long SEO sentence as the H1 |
| Under the hero | A quick-link bar or panel (TK, DATEV, Vaillant "Wie können wir Ihnen helfen?") | Stats row |
| Headings | Plain, often centred, **no label above them** | A label with a line above every heading |
| Splits | **Full-width split blocks**: photo on one half, a solid colour panel on the other, with the image touching the edges (DATEV, Viessmann). Sides alternate. | Photo and text inside the content width |
| Links | Link grids with a title and arrow and no images (Sparkasse "Wir sind für Sie da") | Every service as an image card |
| Products | Product cards with photo, price, check list and button (Sparkasse, Viessmann) | A price table |
| Image band | A full-bleed photo with text on a scrim (Viessmann "Über Viessmann", TK) | none |
| Process | **Not shown as 01/02/03 steps** | "So fangen wir an" with 4 numbered steps |
| Shapes | Square or nearly square corners, almost no shadows | 14 px radius everywhere |
| Footer | Dark, 4–5 columns | ok |

The tax advisor example (`after.html`) is now built from exactly these elements:
1. A hero with a colour block on one side and the photo bleeding to the other.
2. A quick-link bar.
3. A link grid.
4. A full-width split block.
5. A target-group band with photo cards.
6. A reversed split.
7. Product cards.
8. The team.
9. A full-bleed image band.
10. News.
11. FAQ.
12. A split block with the form.
13. Contact options.
14. A dark footer.

**Rule:** before building a page, pick 3–5 real company sites in a similar line of business. Note their hero variant and section list, then build from those elements. Do not build from memory.

## How to use this file

Read it before `material-first.md`. Plan the section list first (10–14 for a website), then the image list: count the photos and aim for one or more per section. Then build. A page with fewer than ~10 photos or without people needs a reason, such as a landing page or a client without people-facing service.
