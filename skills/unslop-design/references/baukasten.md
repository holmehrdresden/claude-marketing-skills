# Baukasten: section best practices from 40 top German websites (Dec 2026)

**What this is.** A section-by-section kit, derived from screenshots and DOM measurements of German company sites:
- **Finance and insurance:** Sparkasse, Commerzbank, DKB, Haspa, LBS, HUK, DEVK, Signal Iduna
- **Health insurance:** AOK, TK, Barmer
- **Tax and audit:** DATEV, ETL, Ecovis, KPMG, PwC
- **Energy and heating:** E.ON, EnBW, Vaillant, Viessmann, Buderus, Stiebel Eltron, thermondo, 1KOMMA5°
- **Telecom:** Telekom, O2
- **Industry and tools:** Bosch, Kärcher, Stihl, Festool
- **Retail and consumer:** dm, IKEA, Fielmann, Check24
- **Cars:** BMW, Porsche
- **Housing:** Vonovia

**How it was made.** Each homepage was loaded at 1440×900 with cookies declined and split automatically into its sections. Each section was cropped and measured for headings, buttons, images and words. The contact sheets per section type are in `../examples/research/baukasten/`. Helios, Würth, Miele, Lufthansa and Hornbach blocked headless browsers; ING and Rewe timed out.

**How to use it.**
1. Build a page only from these section types.
2. Pick the variant that fits the client and the material you have.
3. Follow the copy rules per section.
4. The "For SMB" line says what to change for a small business.

Use `assets/baukasten.css` for the code.

## Page level (measured)

| Measure | Result |
|---|---|
| Homepage length | median **7.6 screens** (1440×900) |
| Sections | median **10–11** |
| Typeface | **28 of 30 sites use their own brand typeface** (SparkasseHead, TeleNeo, AOK Buenos Aires, DATEV Compatil, Bosch Sans, Fielmann Sans …). Only 2 used Inter. |
| Hero headline | median **4–5 words** (2–10) |
| H2 headings | average **4.7 words**. Only **4 % are questions**. Most are labels ("Konten & Karten", "Aktuelles & Tipps", "Über uns") or short claims ("Dein Haus hat jetzt einen Nebenjob"). |
| Most common button labels | "Mehr erfahren" (28×), "Jetzt entdecken" (13×), "Zu den Produkten", "Zum Angebot", "Termin buchen", "Beratung finden", "Mitglied werden" |
| Section labels above headings | rare. Where used, they are small category tags on cards ("Ratgeber", "Quartier", "NEU"), not above every H2. |
| Numbered process (01/02/03) | **not found on any homepage** |

**Rhythm:** sections alternate between white, a light brand tint and one strong brand colour. Strong colour appears 1–3 times per page. Images touch block edges, and shadows are rare (cards on tinted backgrounds only).

---

## 01 Header
**Seen:** a two-row header is the norm for service companies (AOK, Sparkasse, TK, DATEV, Barmer).
- **Utility row:** private/business switch, contact, branch finder, login, search, language.
- **Main row:** logo, 4–6 nav items, one coloured CTA ("Mitglied werden", "Termin buchen", "Angebot anfragen").

**Rules**
- One CTA button in the header, in the action colour. Keep everything else as text links.
- Name nav items with nouns ("Leistungen", "Preise", "Über uns", "Kontakt"). No verbs, no "Lösungen".
- Phone number in the utility row, clickable.

**For SMB:** no bar above the navigation. Phone number and today's hours go into the main row, next to the one CTA (`.tel` in `.bk-nav`). A dark announcement bar with "Heute geöffnet bis …", a green dot and the address is a template pattern: it appeared on all three of our first examples and was rejected as AI. Measured Dec 2026 on 30 sites: no workshop or trade site had one. 6 had a top bar, and only big multi-brand sites used it for meta links (ADAC, dm, Barmer, DEKRA) or a promotion (Euromaster). Sticky main row on scroll; on mobile show logo and CTA only.

## 02 Hero
**Seen (sheets 02-hero-a/b): four variants. None puts the photo in a small box next to the text.**

| Variant | Examples | When |
|---|---|---|
| **A Full-bleed photo, text on the photo** (bottom left, with scrim) | TK, 1KOMMA5°, ETL, BMW, Commerzbank, Stihl | strong photo, short claim |
| **B Full-bleed photo plus a white card** with headline, text and button | Sparkasse, DEVK, Festool | longer message, offer |
| **C Colour block plus photo bleeding to the edge**, 40/60 or 50/50, full hero height | Ecovis, Vonovia, Fielmann, EnBW, Vaillant, DKB | service brands with a strong colour, people photos |
| **D Photo plus a function panel** (quick links, search, tariff finder, tabs) | DATEV (link panel), Vonovia (search), Vaillant ("Wie können wir Ihnen helfen?"), Bahn | when visitors come with tasks |

**Rules**
- The photo fills the full width (A, B) or runs from the colour block to the screen edge (C), at **500–720 px** height on desktop.
- Show people or the product in use; faces look into the picture or at the viewer.
- Headline: **2–7 words**, a claim or an offer, not an SEO sentence. Examples: "Persönlich gut beraten", "Jetzt ist Bestzeit.", "Heute vorsorgen. Morgen danke sagen.", "Deine Brille schon ab 18,90 €".
- One line of subtext (max ~20 words), then 1 primary button. A second button is outlined or a text link.
- A slider (01/04 with arrows) appears often (AOK, Buderus, Commerzbank). Use one only with 3+ real messages.
- A function element in or under the hero (D) works for service businesses.

| **E Task hero: photo plus a booking or search panel** as the main element (form with service chips, vehicle, date, phone) | pitstop "Buche Deinen Service online", Euromaster tyre search, Carglass "Wie können wir Ihnen helfen?", Vonovia search | visitors arrive with a job: workshops, tyres, cleaning, appointments |

**Choose the hero by what the visitor wants to do, not by taste. Never use the same hero type for two clients in a row without a reason.**

| Business | Visitor wants | Hero |
|---|---|---|
| Workshop, tyre service, cleaning, glass repair | to book a job now | **E** task hero with a booking panel |
| Trades with big projects (heating, solar, renovation) | to trust and ask for an on-site visit | **B** photo of the work with a white card, or **A** photo with text |
| Tax, law, insurance broker, practice | a person they trust | **C** colour block plus people photo |
| Restaurant, hotel, beauty | to see the place | **A** full-bleed photo with short text, reservation button |
| B2B, industry | to find their topic | **D** photo plus a link panel |

**Copy:** the headline is the promise or the offer in the brand's voice. The SEO phrase ("Steuerberatung Dresden") goes in the title tag, the subtext and the first section. Wordplay is allowed when it is on brand ("Ho, ho, hohe Zinsen", "Energie für Bude warm").

**For SMB:** variant C or B is safest: a colour block in the brand colour, or a white card, with a real team or customer photo. Pair it with variant D's quick-link bar directly underneath.

## 03 Quick access ("Schnell zu Ihrem Anliegen")
**Seen:** Barmer "Schnell zu Ihrem persönlichen Anliegen" (a grid of 6 tiles with title, one line and an arrow), LBS "Gut beraten. Mit uns." (2 cards with icon and button), TK icon row, Vonovia "Bei welchem Anliegen können wir Ihnen weiterhelfen?" (text cards in a carousel), DATEV link panel in the hero.

**Rules**
- 3–6 entries, each a task in the visitor's words, with an arrow.
- Text-only tiles or simple line icons; no photos. A light border or tinted background.
- Place it directly under the hero, or in it.

**Copy:** task-first, like "Termin vereinbaren", "Unterlagen hochladen", "Rückruf anfordern", "Ich ziehe neu ein." Use first person in Vonovia style when the brand is warm.

**For SMB:** always include it. Typical tasks: Erstgespräch/Termin, Unterlagen/Belege senden, Preise, Rückruf, Notdienst.

## 04 Teaser card row
**Seen (sheet 04):** the most common section of all (62 measured).
- Photo on top; title (1–3 lines); 2–3 lines of text; "Mehr erfahren →".
- 3–4 per row, or a carousel with arrows and dots below (Vonovia, 1KOMMA5°).
- Variants:
  - card body tinted in a soft brand colour (Barmer mint)
  - grouped under a category heading with a central button below ("Alle Konten im Überblick", Commerzbank)
  - mixed sizes: 1 large + 2 small (Barmer, Buderus news)

**Rules**
- All images in a row share the same aspect ratio (4:3 or 3:2) and one photo style.
- Make the title the link. Arrow links read "Mehr erfahren", "Mehr zu …" or "Zum …".
- A small category tag on the card is fine ("Ratgeber", "Förderung").

**Copy:** the title is the benefit or topic in 3–8 words ("Ihr Kredit zur freien Verwendung", "Haustiere in der Mietwohnung: Was ist erlaubt?"). The text adds one concrete fact.

**For SMB:** use it for services (one card each), target groups and news. Six services become a 3×2 grid; three services one row.

## 05 Split block
**Seen (sheet 05):** 1KOMMA5° builds almost its whole page from splits:
- photo half | light-violet panel half, alternating sides, each with a mini-label, headline, text and 1–2 buttons
- Barmer: a cut-out person on a mint band
- DATEV: photo | teal or lime panel
- BMW/Bosch: photo plus text beside it on white

**Rules**
- Either **full width**, with the photo touching the screen edge and a colour panel, or **contained**, with the photo and text inside the content width on a tinted band.
- Alternate the photo side. Use the same panel colour within a series.
- Panel content: optional small tag, headline, 2–4 sentences or 3 check points, then a primary and a secondary button.

**Copy:** the headline is a concrete benefit with a number where there is one ("Heartbeat AI senkt deine Stromkosten um bis zu 80%", "Strom ab 0 Cent/kWh"). Check points are short facts.

**For SMB:** 2–3 splits per page, for the main promise (fixed contact person), a differentiator (app, speed, warranty) and about us.

## 06 Offers and product cards
**Seen (sheet 06):**
- Commerzbank: product cards with photo, title, bullet facts and a link.
- Buderus: product row with image on light grey and a button.
- IKEA: price cards.
- Telekom: tariff cards.
- EnBW: tariff finder form (postcode + consumption).

**Rules**
- 2–4 cards with equal structure: name, who it is for, price or "ab" price, 3–4 facts, button.
- One card may be highlighted, but only with a reason ("Am häufigsten gewählt").
- Put the price legally complete in the fine print (VAT, billing basis).

**For SMB:** use it when there are fixed or "ab" prices. Otherwise use a calculator or request form instead (EnBW pattern).

## 07 Image band, campaign banner
**Seen (sheet 07):**
- BMW: full-bleed car photos with a headline and two buttons
- 1KOMMA5°: photo of an employee with a claim
- Vaillant: product on a colour wall, and a family with a "Mehr als 30.000.000" stat card
- Kärcher: newsletter banner
- KPMG: blue band

**Rules**
- 1–2 per page, as a visual pause between content blocks.
- 420–600 px tall. Text on a scrim or on a card.
- One message and one button.

**For SMB:** use the strongest real photo (premises, team, a finished job) with a one-line story ("Seit 2004 hinter der roten Tür").

## 08 Proof: awards, tests, ratings, figures
**Seen:**
- Barmer: "Deutschlands beste Krankenkasse 2026" with three test seals
- HUK: "Willkommen beim besten Kfz-Versicherer" with a seal in the hero
- 1KOMMA5°: Google reviews carousel with stars and the "Bewerten Sie uns auf Google" button
- DEVK: rating summary of 4.6 with source
- Vaillant: a large figure on a photo card
- Stiebel Eltron: Stiftung Warentest result as an H2

**Rules**
- Proof always names its source and date: the test name, Google with the review count, the year.
- Seals are shown at a readable size next to the claim, not in a grey logo marquee.
- Review cards show the real reviewer name or initials, the star rating and the platform logo.

**For SMB:** a Google rating with count and date in the hero or the quick-links area, 3–4 real reviews in cards with a "Bewerten Sie uns auf Google" link, and real memberships and certificates (Kammer, Innung, Meisterbetrieb). Add a § 5b UWG note when you quote reviews.

## 09 Service promises
**Seen:** Fielmann "Immer kostenloser Brillenservice / Expressreparaturen / Zufriedenheitsgarantie / bester Preis": 4 equal tinted tiles, each with a line icon, a bold title and 2–3 lines of text. Similar rows at Viessmann, Sparkasse and TK.

**Rules**
- 3–4 promises that are specific and that you can verify ("Antwort am nächsten Werktag", "Festpreis vor Beginn").
- Use one icon set with one stroke width. Titles start with the promise ("Immer …", "Kostenlos …").

**For SMB:** a good replacement for a stats row when there are no impressive numbers.

## 10 Customer and employee stories
**Seen:**
- ETL "Mach's wie Jan / Jennifer / Andrea und Dietmar": a person photo plus a story for recruiting and partners.
- Vonovia "Aus der Nachbarschaft": a carousel of resident stories with photos.
- 1KOMMA5° "Erfahrungen …": a video testimonial with a named customer and a figure ("3.500 € Energiekosten pro Jahr gespart").

**Rules**
- A real name, place and photo, plus one measurable result.
- The headline quotes the result, not the praise.

**For SMB:** 1–3 stories ("Bäckerei Krause, Striesen: Seit 2019 keine Nachzahlung mehr"), only with the client's consent.

## 11 News, guides, magazine
**Seen:**
- Buderus: 1 large article plus a list of 3 with thumbnails and category tags.
- AOK, Commerzbank: 3–4 cards with date.
- Vonovia: a list with image left, location tag, date and arrow.

**Rules**
- Date and category on every item; 3–4 items; a button "Alle Beiträge / Alle Nachrichten" centred below.

**For SMB:** only if there are real posts that are kept up. Otherwise leave it out. An outdated news block is worse than none.

## 12 CTA band and contact strip
**Seen (sheet 12):**
- ERGO "Ihr direkter Kontakt zu ERGO": phone button plus opening hours on a sand band.
- Buderus: hotline band with two buttons.
- LBS "Beratung vor Ort / Termin vereinbaren": two cards.
- Barmer: green band "Beste Leistungen für Ihre Gesundheit" with a button.
- Fielmann: black slim band "Den besten Fielmann-Service? Gibt's auch in deiner Nähe." with a button.
- DEVK pre-footer: "Ihr Draht zu uns" with phone, branch finder and chat.

**Rules**
- A short line (≤ 10 words) plus 1–2 buttons, or 2–4 contact cards (phone with hours, appointment, branch, chat or email).
- The phone number appears as a button with its opening hours next to it.

**For SMB:** one CTA band in the middle of the page. Before the footer, a contact block with phone, callback form, address and email.

## 13 FAQ
**Seen (sheet 13):**
- Viessmann, Signal Iduna, O2, KPMG, 1KOMMA5°: full-width accordions with 5–15 questions.
- Stiebel Eltron: two columns (category list | answer).
- KPMG: an accordion on brand blue.

**Rules**
- Write questions as customers ask them; answers of 2–4 sentences.
- A simple chevron, one line per question, and dividers. No cards per question.

**For SMB:** 4–8 real questions from calls and emails, placed near the end. FAQ rich results are gone since May 2026, so the FAQ is there for people, not for snippets.

## 14 Footer
**Seen (sheet 14):**
- Dark (1KOMMA5°, Bosch, Buderus, AOK green, DEVK green) or light grey (DATEV, BMW, Barmer).
- 4–6 link columns, a contact column, social icons, and a legal row.
- Often a **pre-footer band**: DEVK "Ihr Draht zu uns", Commerzbank "24 Stunden für Sie da", Barmer referral and newsletter.

**Rules**
- Columns by topic (Leistungen, Für wen, Unternehmen, Kontakt).
- The legal row holds Impressum, Datenschutz, cookie settings and, where they apply, Barrierefreiheit and professional-law details.

**For SMB:** a dark footer in the brand colour with 4 columns: about with the logo, services, contact with hours, legal. Plus a pre-footer contact band.

---

## Type, borders and fields (measured Dec 2026, 30 German sites)
Measured with computed styles on pitstop, Bosch Car Service, Vergölst, Point S, Euromaster, ADAC, VW, BMW, Opel, Ford, mobile.de, Vonovia, AOK, Telekom, OTTO, IKEA, DB, HUK, Barmer, dm, DKB, DEKRA, TÜV Nord, GTÜ and others.

**Typefaces**
- Every big brand has its own typeface: Bosch Sans, ADACSans/ADACSlab, vw-head, bmwTypeNext, TeleNeo, OTTOSans, DBScreenHead, HUK Sans, dmbrand, AOK Buenos Aires.
- 14 of 20 use **one family** for headings and text, with weight as the only difference.
- **None set headings in capitals.** Condensed type appears only as a brand family (Bosch Sans Cond), in sentence case.
- Chains without their own face use plain Roboto (pitstop, Vergölst, Point S) or Montserrat (Euromaster). That is unremarkable, not distinctive.

**Rules for SMB**
- Take the client's CD typeface. If there is none, pick one free family with character and use it for everything, in sentence case, 600–700 for headings.
- Typefaces that make a page look AI-made include Oswald, Bebas Neue, Anton, Archivo Black and Barlow Condensed in capitals, as well as Inter, Space Grotesk, DM Sans, Plus Jakarta, Poppins, Montserrat, Playfair, Fraunces, Instrument Serif and Geist.
- Free families that are seldom picked by generators: Mona Sans or Hubot Sans, Schibsted Grotesk, Hanken Grotesk, Onest, Golos Text, Overpass, Public Sans, Source Sans 3, Libre Franklin, Newsreader (serif). Check how one looks with real copy before committing.
- No decorative bar or line above headings.

**Borders**
- Cards almost never have a border. Of about 2,800 card-like blocks measured, under 4 % had one.
- Cards sit directly on the section background: image, heading, text. Or they get a plain fill (white on a tint, tint on white), radius 0.
- Lists of services are icon plus text with whitespace, not boxes and not grid lines.
- No coloured left or top border on blocks (figures, panels, quotes).
- Payment methods and similar facts are plain text with separators, not outlined chips.

**Form fields**
- Fields are filled light grey with at most a bottom line and radius 0 (Bosch, DB, Euromaster, OTTO, IKEA).
- Only ADAC and TÜV Nord use a light 1 px frame.
- Option chips are filled; the selected one is dark.

## Industry modules: automotive workshop
From ATU, pitstop, Bosch Car Service, Euromaster, Vergölst, Point S, Carglass and ADAC (Dec 2026). Code: `.bk-hero-task`, `.bk-deals`, `.bk-services`, `.bk-figures`, `.bk-jobs`, `.bk-location` in `assets/baukasten.css`. Example: `examples/kfz/`.

1. **Task hero with a booking panel.** Service chips (Inspektion, HU/AU, Reifen, Bremsen, Klima, Diagnose), then vehicle and date, then name and phone. Promise a callback time.
2. **Seasonal offers with fixed prices.** Wintercheck, wheel change, air-con service, with "valid until" and what is included.
3. **Service grid with line icons and "ab" prices.** This is pitstop's and Bosch's most prominent block.
4. **"Ihre Herstellergarantie bleibt erhalten".** The biggest doubt about independent workshops. Answer it with conditions (manufacturer specs, OE-quality parts, digital service book) and a careful legal note.
5. **Reasons:** fixed price before repair, pick-up service, courtesy car, key drop box.
6. **Proof:** Google rating with count and reviews that name the car, plus Meisterbetrieb, Innung and high-voltage certification.
7. **Figures band:** founded, staff, lifts, tyre storage places. Real numbers only.
8. **Team as a group photo**, because a workshop is a crew, **plus a jobs band**, because mechanics are scarce (Vergölst "Werden Sie Teil des Teams").
9. **Location:** directions, parking, bus stop, opening hours table, key box, payment methods.
10. **FAQ:** warranty, duration, HU, EV/hybrid, tyre storage cost.
11. **Pre-footer:** breakdown and towing number.

Not used here on purpose: a split hero, a colour-block hero, a news block (no posts), a price table (offer cards do the job).

## Recommended page plans

**Service business website (tax, law, health practice, trades), 10–12 sections:**
1. Header
2. Hero C or B
3. Quick access bar
4. Teaser cards: services
5. Split: main promise
6. Proof: rating and memberships
7. Split: differentiator
8. Teaser cards: target groups
9. Offers/prices
10. Team (person cards)
11. Image band about us
12. FAQ
13. Contact block
14. Footer

Optional additions: customer stories, news.

**Ads landing page:** hero (B/C) with the offer → quick proof → 1 split → offer card or form → FAQ → contact → minimal footer. See the landing-page skill.

## Copy rules (all sections)

1. **Short headings.** About 5 words for H2. The hero 2–7 words.
2. **Labels are fine as H2s** ("Leistungen", "Preise", "Über uns", "Aktuelles") when the content below is self-explanatory. Use claims where you want to sell ("Eine feste Ansprechpartnerin").
3. **Questions rarely.** Max one question heading per page (FAQ excepted).
4. **Buttons:**
   - Primary buttons are specific ("Termin buchen", "Angebot anfragen", "Erstgespräch vereinbaren").
   - Teaser links may be generic ("Mehr erfahren").
   - No "Loslegen", "Jetzt starten" or "Get started".
5. **Concrete facts in body text**: prices with "ab", times, places, names. Numbers always with a source.
6. **Voice.** Use the brand's Du/Sie consistently. Wordplay only if it is on brand. No filler words ("nahtlos", "maßgeschneidert", "ganzheitlich", "innovativ").

## What NOT to take from big brands (weighing for SMB)

- **Sliders with one slide**, autoplay carousels, and video heroes without a real video.
- **Mega menus**: 4–6 items are enough.
- **Search fields** on a site with 10 pages.
- **Logo marquees of partners** unless they are real and recognisable to the customer.
- **Seals and awards** that the business doesn't have.
- **Stock-style group photos.** Big brands can afford real shoots; an SMB uses its own photos or marked placeholders until a shoot.
- **Content volume for its own sake.** Every section needs real content. An empty news block or a fake FAQ is worse than no section.
