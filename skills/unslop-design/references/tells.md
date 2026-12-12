# The AI-design tells (and what to do instead)

A tell is a **default** that shows nobody made a decision. One tell alone is rarely a problem; four or five together make a page read as generated, and visitors trust it less (58 % trust content less once they suspect AI made it [secondary survey via DIXI]; in a 2026 scan of 1,590 Show HN sites, 22 % showed 4+ AI patterns [Krebs]).

Sources: two widely shared practitioner lists from Dec 2026 ("20 AI design slop indicators", "20 tips to unslop AI designs"), the landing-page skill's research and our own reviews. These are **taste signals, not laws**. Percentages quoted in those videos ("on 93 % of AI pages") have no source; don't repeat them.

Severity: **H** = fix always · **M** = fix unless the brand clearly wants it · **L** = fine alone, a tell in combination.

`scripts/audit.py` detects the ones marked ⚙.

## Layout and structure

| # | Tell | Sev | Why it reads as AI | Instead |
|---|---|---|---|---|
| 1 ⚙ | **Everything in a card** | H | boxes replace hierarchy; no decision about what matters | group with spacing; cards only for things that are clickable or truly separate items |
| 2 ⚙ | **Three icon cards in a row** (icon in circle, title, 2 lines) | H | the default "features" block of every generator | rows with real images, one big feature + two small, a comparison, a list with numbers |
| 3 ⚙ | **Pill above the headline** ("✨ New · v2.4") with no real information | M | filler badge, often fake news | delete it; if there is real news, put it in the headline or a dated strip |
| 4 ⚙ | **Eyebrows that repeat the heading** | L | labels that say nothing | a small section label in the brand style is fine (confirmed in review); it must not repeat the heading word for word |
| 5 ⚙ | **Numbered sections** (01, 02, 03 as decoration) | L | fake structure | numbered steps are fine for real sequences (process steps); not for unordered lists |
| 6 | **Centered hero, two buttons "Get started / Learn more"** | M | generic; competes with itself | one primary action, left-aligned copy, the second path as a text link |
| 7 | **Bento grid** for content that isn't a set of equal things | M | trend shape without content logic | layout from content: biggest thing biggest |
| 8 | **Uniform rhythm**: every section same height, same padding, same structure | M | nothing feels prioritised | vary section structure and density; one section breaks the grid |
| 9 | **Logo marquee without results** | L | borrowed trust | 2–3 named clients with one result each |

## Type

| # | Tell | Sev | Instead |
|---|---|---|---|
| 10 ⚙ | **One italic (serif) word in the headline** ("Small studio. *Wide-open* thinking.") | H | no random italics; italics only for real emphasis or titles; emphasis through word choice |
| 11 ⚙ | **Trend fonts as default**: Instrument Serif, Geist, Inter for everything | M | type from the brand; one family with 2 weights is enough; if Inter, set it well (tracking, sizes) |
| 12 ⚙ | **Monospace as decoration** (labels, numbers, buttons in mono) | M | mono only where code or tabular data is shown |
| 13 | **Headlines that wrap badly** (widow word, line break inside a phrase) | M | `text-wrap: balance` on headings, manual `<br>` or `&nbsp;` at phrase ends, max ~14 words |
| 14 | **Two-word sentences.** **For effect.** | M | write normal sentences; one short line is a choice, five are a tic |
| 15 ⚙ | **Gradient text** | M | solid colour; contrast does the work |
| 16 | **Low-contrast grey body text** (#999 on white, mid-grey on dark) | H | WCAG AA: 4.5:1 body, 3:1 large text; body copy near-black |

## Colour and surface

| # | Tell | Sev | Instead |
|---|---|---|---|
| 17 ⚙ | **Cream background** (#F4F1EA family) + serif + terracotta | M | the brand's own light neutral; cream only if the brand is cream |
| 18 ⚙ | **Purple/indigo gradients** | H | brand colour; gradients only as photo scrim |
| 19 ⚙ | **Blurry glow blobs behind the hero** | H | a real image of the product or the work |
| 20 ⚙ | **Glassmorphism** (frosted cards) | M | solid surfaces with clear borders or shadow |
| 21 ⚙ | **Coloured left borders** on cards/quotes | L | neutral rule or none; colour for meaning (status, accent) only |
| 22 | **No accent colour** (everything grey) or **five accents** | M | exactly one accent for actions and key numbers; neutrals tinted toward the brand |
| 23 ⚙ | **Dithering / noise textures** as decoration | L | only if it's the brand's signature |

## Components, icons, decoration

| # | Tell | Sev | Instead |
|---|---|---|---|
| 24 ⚙ | **Arrows on every button** (→, ↗) | M | arrow only on navigation links ("Alle Projekte →"), never on submit/primary actions |
| 25 ⚙ | **Sparkle icons** ✨ and AI stars | H | no decorative AI symbols; icons only where they help scanning |
| 26 | **Mixed icon sets** (stroke widths, filled + outline, sizes) | M | one set, one stroke width, one size per context |
| 27 ⚙ | **Pulsing green dots** ("All systems operational") | M | only for real live status |
| 28 ⚙ | **Little dots between words** (Fast · Simple · Secure) | L | a sentence, or a real list |
| 29 | **Filler badges** ("New", "Popular", "AI-powered", "Beta") | H | delete unless they're true and decision-relevant |
| 30 | **One radius for everything; nested radii that don't match** | M | two or three radii from tokens; **inner radius = outer radius − padding** (concentric corners) |
| 31 | **Embellishments**: divider ornaments, double borders, shadow + border + gradient on one element | M | one treatment per element |
| 32 | **Abstract 3D shapes / interchangeable stock models instead of the business** | H | show the team, customers at work, the place and the work. Generated people are fine as marked placeholders if they look like a real small business in Germany |
| 33 | **Main feature the same size as minor ones** | M | enlarge the one thing that sells; shrink the rest |

## Copy and proof

| # | Tell | Sev | Instead |
|---|---|---|---|
| 34 ⚙ | **Made-up stats** (99.9 %, 10k+, 500+ Kunden, 4.9/5 without source) | H | only real numbers, with source and date ("4,8 aus 212 Google-Bewertungen, Stand 03/2026") |
| 35 ⚙ | **The words "quiet", "real", "crafted", "seamless", "effortless"** (DE: "echt", "nahtlos", "mühelos", "maßgeschneidert") | M | concrete facts: times, prices, places, names |
| 36 | **Headlines that fit any competitor** (swap test) | H | name the offer, the place, the outcome, the number |
| 37 | **"Says New or v2.4"** on a site that has no versions | L | delete |

## Motion

| # | Tell | Sev | Instead |
|---|---|---|---|
| 38 ⚙ | **Every section fades/slides up on scroll** | M | no scroll reveals; content is there when you arrive; motion only as feedback (see `motion.md`) |
| 39 | **Hover lift on every card** | L | hover feedback only on clickable things |
| 40 | **No states**: no focus, loading, error, success | H | design all states of every interactive element |

## Corrections from the review with holmehr

See `what-good-looks-like.md`. In short, for SMB websites the strongest slop signals are emptiness, shortness, no people and a cool, uniform look. Stats rows, section labels and numbered steps are fine when they are real. Brand-colour bands and overlapping badges depend on the industry.

| # | Tell | Sev | Why | Instead |
|---|---|---|---|---|
| 51 | **Too short / too empty**: a website with fewer than ~8 sections or fewer than ~8 photos | H | rejected in review as "0815" and "zu kurz" | plan 10–14 sections and one or more photos per section (landing pages excepted) |
| 52 | **No people** on a service business site | H | a service without faces reads as empty or generated | team, consultation, customers at work |
| 53 | **Moody or film-look photos** by default | M | looked generated in review | bright, natural, corporate daylight photos |

| 54 | **Announcement bar above the nav** (dark strip with "Heute geöffnet", green dot, address, phone) | H | rejected in review; no trade/workshop site in the Dec 2026 measurement had one | phone + hours in the nav row |
| 55 | **Outlined cards and fields** (1 px grey frame around every card, chip, input, payment badge) | H | rejected in review; < 4 % of measured cards had a border | no border: background change, fill, or whitespace; inputs filled grey with bottom line |
| 56 | **Generator display type**: Oswald/Bebas/Anton in capitals, or Inter/Space Grotesk/DM Sans/Poppins/Montserrat/Playfair | H | rejected in review; no measured brand sets headings in capitals | client CD typeface, else one characterful free family in sentence case |
| 57 | **Accent bar above headings** (short coloured line) | M | decoration without function | nothing; the heading is enough |

## The template itself (second wave, "clean AI")

Removing tells 1–40 from a generated page gives a tidy page that still reads as AI. Our first steuerkanzlei "after" scored 0 and looked generated anyway. The reason is the skeleton, not the decoration. In our live comparison of 10 Show HN sites (Dec 2026) and 9 studio/brand sites, the clearest differences were these (see `human-vs-ai.md`):

| # | Tell | Sev | Why it reads as AI | Instead |
|---|---|---|---|---|
| 41 ⚙ | **No material on the first screen**: headline + subline + button + a UI mockup or card, no real photo | H | AI sites had a median of 0.5 large images; human sites had 23. The page is carried by type and boxes because the model has no material | one large real photo or object fills the first screen (the place, the work, the product); text sits on or beside it |
| 42 ⚙ | **The SaaS card kit**: text left, rounded media card with soft shadow right; sections of rounded cards with rgba(0,0,0,.1) shadows | H | the most common skeleton of Claude/Lovable/v0 output | photos edge to edge or on a hard grid; lines and spacing instead of card frames; at most one card type, only for clickable items |
| 43 ⚙ | **Default type stack**: system-ui, Inter, Geist, Instrument Sans/Serif, Source Serif, Space Grotesk, Fraunces | M | 10/10 AI sites used these; 0/9 human sites did | a typeface chosen for the brand (licensed, or a less common Google family used with intent) |
| 44 | **H1 explains the product** ("X. A fast, simple way to Y.") | M | 9/10 AI sites; 1/9 human sites. Humans name the thing, the place or the product | name + what + where in plain words, or the product's name; the explanation goes in the second line |
| 45 | **Colour not taken from anything**: off-white/grey or near-black + one saturated accent | M | the accent is a preset, not a property of the business | take 2–3 colours from the material (door, product, building, uniform, packaging) and say where each comes from |
| 46 ⚙ | **Cream #F4F1EA + serif + terracotta #D97757** | H | Claude's house style 2026 ("Claudian sameness") | see 45 |
| 47 ⚙ | **Near-black + acid green/lime** with mono labels | M | the second-wave "tech" look | see 45 |
| 48 | **Broadsheet chrome**: hairline rules everywhere, small-caps labels, "Nº", "Est. 20xx", "A · B · C" meta lines, "WORD — fragment" | M | the newspaper costume of second-wave AI design | rules only where they separate real columns; meta lines only with real facts |
| 49 | **Even, exhaled spacing**: every gap the same, nothing tight, nothing dense | M | human pages have density changes: a tight price list, a loose photo | let content set density; one dense section (prices, hours, menu, list) is a good sign |
| 50 | **No specifics anywhere**: no names, streets, years, prices, opening hours, menu items | H | the model doesn't know them, so the page doesn't have them | collect facts before designing; they are design material |

## Scoring

Count hits by severity: **H = 3, M = 2, L = 1**. Target after an unslop pass: **≤ 4 points and no H**. `audit.py` reports the same score for the tells it can detect; the rest come from looking at the screenshots.

**A low score is necessary, not sufficient.** Before you report a page as done, run the material check in `material-first.md`: if the first screen has no real material and the colours come from nowhere, the page is still slop, whatever the score.

## When a "tell" is right

A brand can own a tell: a bookshop may be cream and serif, a developer tool may use mono, a studio may italicise. The test is: **is it derived from this brand and this content, and is it used consistently?** If yes, keep it and say so in the review.
