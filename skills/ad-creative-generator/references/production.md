# Production: Higgsfield + HTML typesetting + render

Principle: **Higgsfield delivers photos, mockups and textures. All text, numbers, logos and interfaces (chat, notification, search bar, table) are typeset in HTML.** Every word is exact, umlauts and accents included, and the brand stays clean.

## 1. Images with Higgsfield

- Model `gpt_image_2_6` (default), `quality: "high"`, `resolution: "2k"`. About 2 credits per image; check `balance` first and mention the cost for more than ~10 images.
- Several images: `generate_image_batch` → `jobs_wait` → one `show_generation_by_ids`.
- Cut-out mockups (phone, laptop, product): `background: "transparent"`.
- Always add "no text, no letters, no logos" unless handwriting is intended. Keep screens empty or with simple shapes so HTML text can sit on top.
- No invented people as "customers", "experts" or "testimonials".
- Proven prompt blocks:
  - Phone lock screen: "modern smartphone, perfectly straight front view, transparent background, screen shows only a soft blurred wallpaper in [colours], no clock, no text, no icons"
  - Dull vs bright (comparisons): "flat dull fluorescent office light, slightly desaturated, boring mood" vs "bright warm morning sunlight, clean, optimistic, vivid natural colours"
  - Background for cards: "top-down photo of a [typical workplace for the industry], soft natural light, slightly blurred so it works as a background, no people, no legible text"
  - Paper/receipt: "top-down flat lay photo of a single blank [receipt / leaflet / notepad] on [coloured surface], completely blank, no print"
  - Texture: "extreme macro photo of [material], even soft light, fills the frame"

## 2. Typesetting with the templates

1. Create a job: `bash scripts/setup.sh <job> <skill-dir>` (copies `base.css`, installs fonts via npm: Inter, Anton, IBM Plex Mono, Manrope).
2. Copy the matching template(s) from `assets/templates/` into the job, put images into `<job>/img/`.
3. Set the brand in `base.css`: `--accent`, `--ink`, `--text`, optional `--brand-font` (more fonts via `npm i @fontsource/<name>`). Replace the `.hm` wordmark with the brand name or use `<img class="brand-logo" src="img/logo.png">`.
4. Replace the copy. For formats without a template, write new HTML in the same style (1080×1350, absolute positioning; headline 90–160 px, body 34–48 px).
5. Render: `node scripts/render.js <job>` → `<job>/out/*.png|jpg`. Stories/Reels: `node scripts/render.js <job> 1080 1920` and keep text out of the top ~14 % and bottom ~35 %.

If Playwright is installed globally: `NODE_PATH=$(npm root -g) node scripts/render.js <job>`.

| Template | Format | Images needed in img/ |
| --- | --- | --- |
| warning.html | Warning (example: bakery, German) | `bakery.png`: product cut-out, transparent |
| chat-dialog.html | Chat dialog (example: recruiting electricians, German) | `van.png`: photo for the image bubble |
| split-comparison.html | Split comparison (example: coffee subscription) | `shelf.png` (dull), `beans.png` (bright) |
| myth-vs-fact.html | Myth vs fact (example: physiotherapy) | `physio.png`: blurred workplace background |
| dont-buy-this.html | Don't buy this (example: mattress shop) | `mattress.png`: product cut-out, transparent |

The template copy belongs to fictional example brands; replace it for every brand. `warning.html` also keeps the CSS for a push-notification stack (`.notes`, `.n`) to reuse for the push-notification format.

## 3. If the shell cannot download Higgsfield images

Some sandboxes block the image CDN. Then build the job inside Higgsfield's own sandbox (`sandbox_exec`): send the templates as base64 tar, `curl` the result URLs there, install fonts, render, and return the finished JPEGs (≤ 250 KB each) via `image_paths`.

## 4. QA before delivery

Look at every image and check:
- Hook readable in one second? Biggest text ≤ 8 words, total text ideally ≤ 40 words.
- Does it look like the format (colours, proportions, native feel) — not like a generic ad?
- Brand visible but subtle (wordmark/logo + accent)?
- Nothing cut off, nothing overlapping, no empty thirds.
- No third-party logos.
- Numbers, quotes, scarcity real — or visibly marked "example" / "dramatised".
- Buttons on the image only if the client wants them (they are not clickable).

## 5. Ad copy

Run every line through `human-copy.md` first. Per ad: primary text (≤ 125 visible characters), headline (≤ 40), CTA button (Meta options such as "Learn more", "Send message", "Apply now"). Count characters with a script.
