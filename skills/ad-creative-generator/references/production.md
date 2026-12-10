# Production: Higgsfield + HTML typesetting + render

Principle: **Higgsfield delivers photos, mockups and textures. Never invent customers: templates that need a real person, message or result ship with a placeholder image and must get genuine material before launch. All text, numbers, logos and interfaces (chat, notification, search bar, table) are typeset in HTML.** Every word is exact, umlauts and accents included, and the brand stays clean.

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

1. Create a job: `bash scripts/setup.sh <job> <skill-dir>` (copies `base.css`, installs fonts via npm: Inter, Anton, IBM Plex Mono, Manrope, Caveat, DM Serif Display).
2. Copy the matching template(s) from `assets/templates/` into the job, put images into `<job>/img/`.
3. Set the brand in `base.css`: `--accent`, `--ink`, `--text`, optional `--brand-font` (more fonts via `npm i @fontsource/<name>`). Replace the `.hm` wordmark with the brand name or use `<img class="brand-logo" src="img/logo.png">`. Always prefer the client's real logo file (PNG/SVG from the website or the client). Only for fictional examples or when the client has none yet: generate a flat vector logo with Higgsfield ("flat vector logo … exactly this word … pure white background, no mockup"), cut the white to transparent with PIL, crop to the bounding box, and check the spelling letter by letter (umlauts!). On photos put the logo on a small white rounded plate so it stays readable.
4. Replace the copy. For formats without a template, write new HTML in the same style (1080×1350, absolute positioning; headline 90–160 px, body 34–48 px).
5. Render: `node scripts/render.js <job>` → `<job>/out/*.png|jpg`. Stories/Reels: `node scripts/render.js <job> 1080 1920` and keep text out of the top ~14 % and bottom ~35 %.

If Playwright is installed globally: `NODE_PATH=$(npm root -g) node scripts/render.js <job>`.

| Template | Format | Image in img/ |
| --- | --- | --- |
| advertorial-article.html | News-style article | `van.png`: photo of the scene (vehicle, workplace) |
| audience-question.html | Audience question | `physio.png`: blurred workplace/room photo |
| before-after.html | Before / after photo | `bath-old.png` + `bath-new.png`: same scene, before and after (real project photos for live ads) |
| behind-scenes.html | Behind the scenes | `roastery.png`: workshop/production photo, no people |
| breaking-drop.html | Breaking / drop | `bakery.png`: product cut-out, transparent |
| bundle.html | Bundle offer | `beans.png`: product/lifestyle photo, square |
| cartoon.html | Cartoon | `doodle-tin.png`: product photo with white line-art character in the same image |
| chat-dialog.html | Chat dialog | `van.png`: photo of the scene (vehicle, workplace) |
| chat-feedback.html | Chat feedback (long-press menu) | none (real customer message only) |
| coming-soon.html | Coming soon (blurred teaser) | `bakery.png`: product cut-out, transparent |
| coupon.html | Coupon / code | `bakery.png`: product cut-out, transparent |
| day1-day30.html | Day 1 → day 30 | none (real customer story only) |
| demographic-callout.html | Demographic callout | `whiteboard.png`: blank whiteboard photo |
| dont-be-an-idiot.html | "Don't be an idiot" | `beans.png`: product/lifestyle photo, square |
| dont-buy-this.html | Don't buy this | `mattress.png`: product cut-out, transparent |
| doodle.html | Doodle | none (pure type) |
| double-meaning.html | Double meaning | `mattress.png`: product cut-out, transparent |
| email-screenshot.html | Email screenshot + caption | `beans.png`: product/lifestyle photo, square |
| forum-thread.html | Forum thread | none (quote real posts only) |
| greenscreen.html | Greenscreen | `expert.png`: cut-out of a real team member, transparent |
| handwritten-flaw.html | Honest flaw, handwritten | `bakery.png`: product cut-out, transparent |
| lets-talk-numbers.html | Let's talk numbers | `mattress.png`: product cut-out, transparent |
| listicle-faces.html | Listicle with two close-ups | `shelf.png` + `beans.png`: problem and solution close-ups |
| myth-vs-fact.html | Myth vs fact | `physio.png`: blurred workplace/room photo |
| not-for-everyone.html | Not for everyone | `physio.png`: blurred workplace/room photo |
| notes-app.html | Notes app | none (pure type) |
| partner-carousel.html | Partner / expert carousel | `expert.png`: cut-out of the real expert, transparent |
| playlist.html | Playlist | `bakery.png`: product cut-out, transparent |
| price-anchor.html | Price anchor | none (pure type) |
| fixed-price.html | Fixed-price offer card | `van.png`: company vehicle, workshop or tool photo, portrait crop |
| calc-example.html | Calculation example | none (pure type) |
| cost-year.html | "This is what X costs in 2026" | `bath-new.png`: result photo, portrait |
| deal-tag.html | Deal price tag | `beans.png`: product photo or cut-out |
| problem-solution.html | Problem → solution | `mattress.png`: product cut-out, transparent |
| push-notification.html | Push notification | `lock.png`: phone mockup with empty lock screen, transparent |
| quiz.html | Quiz "Guess who I am?" | none (pure type) |
| reasons-table.html | 5 reasons why (table) | `roastery.png`: background photo |
| receipt.html | Receipt | `receipt.png`: blank receipt flat lay on coloured surface |
| recipe-howto.html | Recipe / how-to | `dough.png`: hands making something, top-down |
| same-job.html | Same job, different ingredients | none (pure type) |
| search-bar.html | Search bar | `mattress.png`: product cut-out, transparent |
| split-comparison.html | Split comparison | `shelf.png` (dull) + `beans.png` (bright) |
| stat-headline.html | Stat headline | `beans.png`: product/lifestyle photo, square |
| story-wanted.html | Story "WANTED" | none (pure type) |
| tap-your-goal.html | Tap your goal | none (pure type) |
| testimonial-video.html | Testimonial video (cover frame) | `ugc-bed.png`: still from the real clip |
| text-on-texture.html | Text on texture | `beans.png`: product/lifestyle photo, square |
| three-circles.html | Daily use (3 circles) | `beans.png`: product photo, square |
| tier-list.html | Tier list | none (pure type) |
| ugc-photo.html | Native UGC photo | `ugc-bed.png`: casual phone-style lifestyle photo |
| venn.html | Venn (2 circles) | `bakery.png`: product cut-out, transparent |
| wanted-offer.html | "WANTED" offer poster | `bath-new.png`: result photo |
| warning.html | Warning | `bakery.png`: product cut-out, transparent |
| whiteboard-poll.html | Whiteboard poll | `whiteboard.png`: blank whiteboard photo |
| x-but-for-y.html | "Like X, but for Y" | none (pure type) |
| x-signs.html | "X signs you …" | `beans.png`: product/lifestyle photo, square |
| zero-stars.html | Zero stars | none (pure type) |

Previews of all 57: `examples/formats/<template>.jpg`. Pick the format first in `format-library.md`, then open the template.

The template copy belongs to fictional example brands (Klarsteuer, Studio Mira, Nordnest, Pawly, Backstube Korn, Roastly, Corelab Physio, Voltwerk); replace it for every brand. Images are swapped by keeping the file name or editing the `src`. Fonts available in every job: Inter, Anton, IBM Plex Mono, Manrope, Caveat (handwriting), DM Serif Display (`font-family:Serif`).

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
