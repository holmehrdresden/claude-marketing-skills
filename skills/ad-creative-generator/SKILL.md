---
name: ad-creative-generator
description: Creates scroll-stopping Instagram & Facebook ad creatives for any brand using 57 proven ad formats, each with a ready template (native UI, warning, myth vs fact, comparison, receipt, "don't buy this"), AI images from Higgsfield and pixel-exact text. Use when the user wants ad creatives, Meta ads, Instagram ads, ad images or "S-tier ads".
---

# Ad Creative Generator

Builds feed ads (4:5, optionally 9:16 for Stories/Reels) that look like what is actually working on Instagram right now: native phone UIs, warnings, comparisons, myth vs fact cards, receipts, "don't buy this" headlines. The basis is a library of 57 ad formats observed in live ads, each mapped to a funnel stage.

**Core lesson:** Calm "premium" layouts in full corporate design look boring in the feed. The format and its native look come first. The brand shows up subtly: logo or wordmark plus one accent colour, not the whole design system.

## Files

- `references/format-library.md` – all 57 formats: layout, why it works, how to adapt it for services, which image to generate, matching template. **Read first.**
- `references/industries.md` – industry → best formats per funnel stage, plus legal pitfalls.
- `references/production.md` – Higgsfield prompts, HTML typesetting, rendering, QA checklist.
- `references/human-copy.md` – removes the AI fingerprint from every line of copy. **Mandatory before delivery.**
- `assets/templates/` – 57 ready HTML templates, one per format (mapping in `format-library.md`) + `base.css` (brand colours as CSS variables).
- `examples/` – 10 finished ads for fictional brands (photos and logos from Higgsfield) as a quality bar, plus `examples/formats/` with a preview of every one of the 57 templates. Show the user previews when they pick formats.
- `scripts/setup.sh`, `scripts/render.js` – create a job folder, render to PNG/JPG.

## Requirements

- Higgsfield connected as MCP server (image generation). Without it, ask the user for photos/mockups and continue with the same pipeline.
- Node + Playwright for rendering (`npm i playwright` if missing).

## Workflow

### 1. Brand and industry

If a `brand-kit.json` exists in the working folder (from the landing-page skill or an earlier run), start from it. If a `meta-plan.json` exists, build the concepts it lists (pillar, sender, format, template, hook) instead of picking formats from scratch.

- Who is it for? Company name, website, Instagram. Check memory or project files first.
- Adopt the brand: logo (ask for the file or take it from the website), one accent colour, one dark colour, a font if freely available. Read the website with WebFetch. If something is missing: neutral base (Inter, black/white) + accent from the logo.
- Infer the industry from website/bio and confirm in one line. Then read `references/industries.md`.

### 2. Ask what the ads are for

One round of questions (max. 4, only what is still unknown):
1. Goal? (leads/bookings, shop sales, hiring, awareness/event)
2. Exact offer and entry point? (free call, discount, sample, course, audit)
3. Which funnel stages and how many ads? (default: 5 = 2 TOFU, 2 MOFU, 1 BOFU)
4. What real proof exists? (testimonials, numbers, before/after photos, reviews) — decides which formats are allowed.

Also respect, if known: language and form of address, no-gos, placement sizes.

### 3. Propose concepts

From the format library and industry table, propose 6–8 concepts, one line each: format · stage · hook on the image · what Higgsfield generates. Use at least 3 clearly different formats (Meta's delivery system groups similar-looking ads and treats them as one). The user picks, or says "just do it" → take the best 5.

### 4. Build

Follow `references/production.md`:
1. Generate all images in one Higgsfield batch (no text in the images).
2. Write the copy, then run it through `references/human-copy.md` (strike AI words, fix AI patterns, add one concrete detail, cut 20 %).
3. Copy a template or write new HTML in the style of the format, set the brand in `base.css`, insert the copy.
4. Render, look at every result, run the QA checklist, fix, re-render.
5. Deliver files with clear names (`<brand>-ad-1-tofu-<format>.jpg`) plus, per ad: primary text (≤ 125 characters), headline (≤ 40), CTA button.

### 5. Hand off to the landing page

Write `brand-kit.json` (format: `../landing-page/references/brand-kit.md`) with the colours, fonts, logo, tone and real proof you used, and keep each final ad's hook, primary text, CTA and image file together. If the landing-page skill is installed, offer to build the matching page: the hook becomes its H1, the key visual its hero, the CTA verb its button. A page that continues the ad converts better than the homepage.

If the meta-ads skill is installed and the user wants to run the ads, offer to build the campaign around them: it plans structure, copy variants, instant form, tracking and the next concept waves, and sends briefs back here (pillar, sender, format, template).

### 6. Iterate until the user is happy

Rebuild only the ads that got feedback. "Boring" → closer to the format (bolder colours, bigger hook, more native), less brand design. "Too cheap" → keep the format, upgrade type and imagery.

## Rules

- **Honest:** never present invented testimonials, reviews, numbers or scarcity as real. Dramatised chats/notifications are fine when they clearly show a typical situation; example numbers carry "example". No guarantees.
- **No third-party brands:** no WhatsApp, Apple, Google, Spotify or newspaper logos; rebuild interfaces generically.
- **Industry law** from `industries.md` (e.g. health claims, anti-discrimination in hiring, professional advertising rules).
- **Images from Higgsfield**, no hand-drawn SVG illustrations (icons, checkmarks and UI elements are fine). No generic stock people posing as customers or experts.
- Short text on the image, hook readable in one second. No glow effects.
- Copy must sound like a person, not a model: follow `references/human-copy.md` for every line, including primary text and headline.
- Write the ad copy in the user's language (works great in German, English and any other language).
