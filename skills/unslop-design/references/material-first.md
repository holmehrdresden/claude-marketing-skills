# Material first: how to get a page that looks made by people

Removing tells is not enough. Our first "after" (`examples/steuerkanzlei/after-v1.html`) scored 0 and still looked generated, because the skeleton was the generator's: a headline, a rounded media card, cards, and a green taken from nowhere. Human sites start from **material**, which is the place, the work, the products, the people and the facts. The layout then gets built around that material. See `human-vs-ai.md` for the comparison behind this.

## 1. Collect the material before any layout

Ask for it, or find it on the existing site, Google Business Profile or Instagram. List what exists:

| Material | Examples | If missing |
|---|---|---|
| **Place** | facade, door, sign, shop window, workshop, practice room, van | Generate with Higgsfield **only places and objects**, as a placeholder marked for replacement |
| **Work and products** | finished bathroom, the coffee, the menu, a before/after, the tool | Generate object or scene photos, never fake results presented as real |
| **People** | owner, team, at work, consultations | Generate as marked placeholders (bright, natural, corporate) and ask for a real shoot (phone and daylight is enough) |
| **Facts** | street, floor, year founded, names, prices, hours, deadlines, transport, parking, review count with date | Ask. Never invent. A page without facts stays generic whatever the design |
| **One hand-made thing** | handwriting, a signature, a drawn map, a stamp, a dated note, the menu of the day | A photo of a real note or object is enough |

Gate: if there is no real material and no facts, say so and stop at a review. A material-free page can't be made to look human.

## 2. Derive the direction from the material

Write these down in four lines before CSS:

1. **First screen:** which one photo or object carries it? It should be the strongest piece of material, shown large (40–100 % of the first screen), with text on a solid panel beside or over it.
2. **Colours (2–3):** pick each one from the material and name its source, for example "oxblood from the front door → buttons; sandstone from the facade → one band; stove green → contact". Add white or a neutral that isn't cream, and near-black for text.
3. **Type:** one family chosen for the brand. It should not be the default stack (system-ui, Inter, Geist, Instrument, Source Serif, Space Grotesk, Fraunces, Manrope). Use a width or weight axis for character, for example Archivo narrowed for headings. If the brand has a typeface, use it.
4. **Density:** which section is dense on purpose (prices, hours, menu, list of jobs) and which is loose (one big photo).

## 3. Build with a conventional skeleton

Keep wayfinding boring, because people rate prototypical layouts as more beautiful and find things faster:

- Header with name, 3–5 nav links, phone and one button. Footer with legal links.
- One primary action, repeated at the end, in the same colour everywhere.
- Then let the material vary the sections:
  - a full-bleed photo with a panel
  - a dense table
  - a photo bleeding off one edge next to text
  - a captioned photo
  - facts in three columns
- No card frames around content. Use hard edges, lines and spacing. Cards are only for clickable things such as funnel options or product tiles.
- Headline: name, what and where in plain words ("Steuerberatung für Selbstständige und kleine Betriebe in der Neustadt"). Use no slogan unless the brand already has one.
- Captions under photos with a real fact ("Besprechungsraum, erste Etage").

## 4. Check

- `python3 scripts/audit.py page.html --render`: score ≤ 4, no H. This now includes #41 (photo share of the first screen), #42 (card kit), #43 (default fonts), #46 and #47 (house palettes).
- **The swap test.** Cover the logo. Could the page belong to any other tax advisor or plumber? If yes, more material and facts are needed.
- **The source test.** For every colour, font and image, can you say where it came from? "It looks modern" is not a source.
- **Material share.** Is the first screen mostly material, not type and boxes?

## What material-first does NOT mean

- No WebGL, intro loaders or hidden navigation. That is award-site craft and doesn't transfer to small-business pages (speed, findability).
- It doesn't mean "add photos to the template". The photo replaces the mockup card and sets the colours; it is not decoration next to an unchanged layout.
- It doesn't mean fake documentary or moody film looks. Generated photos are placeholders (places, objects and people), labelled in the delivery note and replaced by real photos when the client has them.
- It doesn't mean short. See `what-good-looks-like.md`: a website needs enough sections and images to feel complete.
