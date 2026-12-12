# What human-made sites do differently (live comparison, Dec 2026)

We loaded 10 current Show HN sites (the population where Krebs measured 54 % with 2+ AI patterns) and 9 studio and brand sites, screenshotted them at 1440×900 and measured the DOM. The contact sheets are in `../examples/research/`.

- **AI group:** sumi.mikaili.io, notesplus.io, anypush.app, wantmade.ai, recommendgap.com, twostrangers.org, xqc.academy, aiocalendar.com, eraofai.org, no-slop-ui.dev
- **Human group:** bureauborsche.com, studiofeixen.ch, freitag.ch, fiveelephant.com, thebarn.de, gmund.com, teenage.engineering, stjohnrestaurant.com, landonorris.com

Small sample, and the AI group is not verified AI-built, so read this as patterns rather than statistics.

## Measured

| | AI (10) | Human (9) |
|---|---|---|
| Large images (>300 px wide), median | **0.5** | **23** |
| Default type stack (system-ui, Geist, Instrument, Source Serif, Helvetica) | 10/10 | 0/9 |
| H1 explains the product or promise | 9/10 | 1/9 |
| Blocks with radius ≥ 12 px, median | 8.5 | 0 |
| Centred hero | 2/10 | 1/9 |
| Small uppercase labels | few | many (Lando Norris 370) |

Uppercase labels and pills are **not** reliable AI tells on their own: shops and studios use them heavily. Centring is not one either. The strong signals are the first three rows.

## Seen on the screens

1. **What carries the first screen.** AI: a headline, a subline, a button and a UI mockup in a rounded card. Human: one large photo or object (coffee bags, paper colours, a dining room, a truck tarp, a client index), with the text secondary.
2. **Where colour comes from.** AI: neutral background plus a preset accent (orange, purple, lime). Human: from the material, such as Gmund's paper colours, Five Elephant's bags and St. JOHN's white tablecloths.
3. **How content is held.** AI: rounded cards with soft shadows. Human: photos edge to edge, a hard grid, lines, almost no card frames.
4. **What the words are.** AI: a promise plus an explanation plus reassurance ("No signup"). Human: names, places, products, dates ("St. JOHN began quietly, cooking what we enjoyed for those who enjoyed what we do.").
5. **Rules.** Humans break best practice on purpose (Freitag's 11 px H1, Bureau Borsche without an H1, Teenage Engineering's advent-calendar grid), but consistently. AI follows best practice evenly and so says nothing.
6. **Clean is not human.** Some AI sites are tidy and readable (recommendgap, eraofai). They still have no material.

## What transfers to small businesses

Studio sites have budgets an SMB lacks (WebGL, custom fonts, shoots). These parts transfer:

1. Real photos of the place, the work, the products and the owner, from one shoot with one grade. Generated photos are allowed only for places, objects and work scenes, never for fake people or fake results.
2. Copy with specifics: street, year, names, prices, hours, what happens on the first appointment.
3. One deliberate typeface. It should not be the default stack; a less common Google family set with intent is enough.
4. 2–3 colours taken from the material, such as the door, the van, the packaging or the building stone.
5. One hand-made detail, such as a handwritten note, a signature, a drawn map or a dated menu.
6. **Conventional navigation and CTAs.** Be idiosyncratic in content and images, not in wayfinding (Tuch 2012: prototypical and simple sites are rated most beautiful).
7. Fast loading, zoom allowed, AA contrast, and human error and confirmation messages.

Not transferable: heavy 3D or WebGL, sound, hidden-gesture navigation, intro loaders, disabled zoom.

## Sources

- Our measurement, 12 Dec 2026, Playwright and DOM metrics.
- Adrian Krebs, "Scoring Show HN submissions for AI design patterns", 20 Apr 2026.
- anthropics/skills frontend-design SKILL.md (rewritten Jun 2026): cream/terracotta, black/acid green, broadsheet, SaaS card kit, template chrome.
- Rafael Luge, Kopf & Stift, "KI-Slop", 5 Nov 2026: five tools, near-identical bathroom-renovation pages.
- Takuma Kakehi, UX Collective, 8 Jun 2026: "fluent" design, spacing "exhaled rather than drawn".
- Tuch et al. 2012, prototypicality and visual complexity in first impressions.
- NN/g, aesthetic-usability effect (Moran 2024, reviewed 2026).
