<div align="center">

<img src="assets/hero.jpg" alt="Claude Marketing Skills – S-tier Instagram and Facebook ads with Claude and Higgsfield" width="100%">

# Claude Marketing Skills

**Turn Claude into your ad studio.** Open-source Agent Skills that create scroll-stopping Instagram & Facebook ads and complete Google Ads campaigns for any business — built on formats and settings that are working right now.

[![License: MIT](https://img.shields.io/badge/License-MIT-B2C246.svg?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-0A141E?style=flat-square)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757?style=flat-square)](#installation)
[![Made by holmehr](https://img.shields.io/badge/made%20by-holmehr.-B2C246?style=flat-square)](https://holmehr.de/?utm_source=github&utm_medium=readme&utm_campaign=claude-marketing-skills)

[Examples](#what-it-creates) · [Google Ads](#google-ads-skill) · [Install](#installation) · [Usage](#usage) · [Ad formats](#50-ad-formats-inside) · [FAQ](#faq) · [Deutsch](#-auf-deutsch)

</div>

---

## Why this exists

AI can write ad copy. But most AI ad *images* look like AI ad images: glossy, generic, ignored.

What actually stops the scroll on Instagram in 2026 are ads that **don't look like ads** — a notes-app screenshot, a chat, a warning sign, a receipt, a "Don't buy this". These skills teach Claude those formats, the funnel logic behind them and a production pipeline that gets every word right.

| Without this skill | With `ad-creative-generator` |
| --- | --- |
| "Make me an Instagram ad" → stock-looking graphic | 6–8 concepts from 50+ proven formats, mapped to TOFU / MOFU / BOFU |
| AI image with broken text and wrong umlauts | AI image from Higgsfield + text typeset in HTML, pixel-exact |
| Same template for every brand | Detects the industry, adopts brand colours, logo and font |
| One ad, take it or leave it | Proposes, builds, reviews itself, iterates until you're happy |
| Ad image only | Image + primary text (≤125 chars) + headline (≤40) + CTA |
| Copy that screams "written by AI" | Built-in human-copy pass: no buzzwords, no AI sentence patterns, concrete details |

## What it creates

Five industries, five formats, one skill. All brands are fictional examples — swap in yours.

<table>
<tr>
<td align="center"><img src="skills/ad-creative-generator/examples/1-tofu-bakery-warning-de.jpg" width="180" alt="Instagram ad for a bakery in warning format, created with Claude"><br><sub><b>Bakery</b><br>TOFU · Warning · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/2-tofu-recruiting-chat-de.jpg" width="180" alt="Recruiting ad for electricians in chat format, created with Claude"><br><sub><b>Trades recruiting</b><br>TOFU · Chat dialog · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/3-mofu-physio-myth-fact.jpg" width="180" alt="Physiotherapy Facebook ad in myth vs fact format, created with Claude"><br><sub><b>Physiotherapy</b><br>MOFU · Myth vs fact</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/4-mofu-coffee-comparison.jpg" width="180" alt="Coffee subscription Meta ad in split comparison format, created with Claude"><br><sub><b>Coffee subscription</b><br>MOFU · Split comparison</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/5-bofu-mattress-dont-buy.jpg" width="180" alt="E-commerce mattress ad in don't buy this format, created with Claude"><br><sub><b>Mattress shop</b><br>BOFU · Don't buy this</sub></td>
</tr>
</table>

## Skills

| Skill | Status | What it does |
| --- | --- | --- |
| [`ad-creative-generator`](skills/ad-creative-generator) | ✅ available | Instagram & Facebook ad creatives (4:5 feed, 9:16 stories/reels) for any brand. Picks formats per industry and funnel stage, generates images with Higgsfield, writes human-sounding copy, renders, reviews, iterates. |
| `landing-page` | 🔜 next | Landing pages that turn ad clicks into inquiries. |
| [`google-ads`](skills/google-ads) | ✅ available | Complete Google Ads campaigns for SMBs: keyword research and keyword map, structure, settings, responsive search ads, assets, conversion tracking incl. EU consent mode, Google Ads Editor export and a 30-day optimisation plan. Based on fresh research (Dec 2026). |
| `website` | 🔜 planned | Small-business websites that rank and convert. |
| `copywriting` | 🔜 planned | Sales copy for pages, ads and emails, without the AI sound. |

Star or watch the repo to get new skills as they land.

## Google Ads skill

From "we want more inquiries from Google" to a campaign you can import:

- **Keyword research → keyword map** with Google Keyword Planner data: intent filter, clusters, one ad group per service, one landing page per ad group.
- **Settings that don't waste small budgets**: Search first, location "Presence", partners and Display off, Maximize conversions → Target CPA at 30 conversions, auto-apply mostly off.
- **Responsive search ads that pass every limit**: 12–15 headlines, 4 descriptions, sitelinks and callouts — checked by `check_ads.py`, written to sound human.
- **Tracking that Smart Bidding can learn from**: primary vs secondary conversions, enhanced conversions, offline import via Data Manager, Consent Mode v2 for the EU and Germany.
- **Google Ads Editor CSV export** plus launch checklist and a 30-day optimisation plan.
- Every recommendation is tied to the account's data level, and Google's own claims are labelled as such.

```text
Set up Google Ads for my plumbing business in Dresden, 30 € a day, we want emergency calls.
```

## How the ad creative skill works

```
 1. Brand & industry      website, logo, colours, font  ──►  industry detected
 2. Brief                 goal · offer · funnel stages · real proof available?
 3. Concepts              6–8 ideas from 50+ formats  ──►  you pick
 4. Build                 human-sounding copy  +  Higgsfield images  +  HTML typesetting  ──►  render 1080×1350
 5. Review & iterate      self-check (hook, readability, honesty)  ──►  your feedback  ──►  repeat
```

## Installation

**Requirements:** Claude Code or Claude.ai with skills enabled · [Higgsfield](https://higgsfield.ai) connected as MCP server for image generation · Node.js + Playwright for rendering.

### Option 1 – skills CLI (recommended)

```bash
npx skills add holmehrdresden/claude-marketing-skills
```

### Option 2 – Claude Code plugin

```bash
/plugin marketplace add holmehrdresden/claude-marketing-skills
/plugin install marketing-skills@holmehr-marketing-skills
```

### Option 3 – Claude.ai

Download [`dist/ad-creative-generator.zip`](dist/ad-creative-generator.zip) or [`dist/google-ads.zip`](dist/google-ads.zip) and upload it as a custom skill in your Claude.ai skill settings.

### Option 4 – manual

```bash
git clone https://github.com/holmehrdresden/claude-marketing-skills.git
cp -r claude-marketing-skills/skills/ad-creative-generator ~/.claude/skills/
```

## Usage

Just talk to Claude:

```text
Create 5 Instagram ads for my bakery, two for awareness, two for consideration, one with an offer.
```

```text
We need Meta ads to hire electricians. Website: example.com. Make them look native, not like ads.
```

```text
Erstelle mir Instagram-Werbung für meine Physiotherapie-Praxis – Ziel: mehr Neupatienten.
```

Claude reads your brand, asks up to four quick questions (goal, offer, funnel stages, real proof), proposes concepts and builds the ads.

## 50+ ad formats inside

Grouped in [`format-library.md`](skills/ad-creative-generator/references/format-library.md), each with layout, why it works, how to adapt it for services and which image to generate:

- **Native interfaces** — notes app, chat with keyboard, chat feedback, forum thread, email screenshot, push notification, search bar, playlist, greenscreen, story "WANTED"
- **Pattern interrupts** — warning / side effects, censored, "don't be an idiot", double meaning, don't buy this, not for everyone, breaking news, news article, zero stars
- **Comparison & proof** — split comparison meme, before/after, myth vs fact, 5 reasons why, same job different ingredients, receipt, let's talk numbers, stat headline, Venn diagrams, problem → solution, day 1 → 30, demographic callout
- **Interaction** — tap your goal, quiz, tier list, whiteboard poll, audience question
- **Curiosity & handmade** — "like X, but for Y", text on texture, doodle, cartoon, recipe, "X signs you…", listicle
- **Trust & offer** — UGC photo, behind the scenes, partner carousel, testimonial video, bundle, coupon, price anchor

Plus a [human-copy guide](skills/ad-creative-generator/references/human-copy.md) that removes the AI fingerprint from ad text, an [industry matrix](skills/ad-creative-generator/references/industries.md) (agency, trades, restaurants, health, e-commerce, recruiting, real estate, tax & legal) with legal pitfalls, and [5 ready HTML templates](skills/ad-creative-generator/assets/templates).

## Built-in guardrails

- No fake testimonials, reviews, numbers or scarcity presented as real
- No third-party logos (WhatsApp, Apple, Google, newspapers) — interfaces are rebuilt generically
- Industry-specific ad rules (health claims, hiring, professional services)
- Text on the image stays short: hook readable in one second
- Every line of copy goes through a human-copy check that strips AI buzzwords and sentence patterns (EN + DE)

## FAQ

<details>
<summary><b>How do I create Instagram ads with Claude?</b></summary>

Install the `ad-creative-generator` skill, connect Higgsfield, then ask Claude for Instagram ads for your brand. The skill handles format selection, images, copy and rendering.
</details>

<details>
<summary><b>Are these Claude skills for Meta Ads / Facebook Ads?</b></summary>

Yes. The creatives work for Instagram and Facebook placements in Meta Ads Manager: 1080×1350 for feed, 1080×1920 for stories and reels, plus primary text, headline and CTA within Meta's character limits.
</details>

<details>
<summary><b>Do I need Higgsfield?</b></summary>

For AI-generated photos and mockups, yes. Without it, Claude can use your own product photos and still typeset and render the ads.
</details>

<details>
<summary><b>Does it work in German and other languages?</b></summary>

Yes. The skill writes ad copy in the user's language. It was built and tested in German.
</details>

<details>
<summary><b>Can Claude set up Google Ads campaigns?</b></summary>

Yes. The `google-ads` skill researches keywords, builds the keyword map, writes responsive search ads within Google's limits, recommends settings and tracking and exports everything as CSV for Google Ads Editor. With a connected Google Ads tool it can read data directly; it never publishes or changes budgets without your explicit OK.
</details>

<details>
<summary><b>Which Google Ads settings get the most conversions for small businesses in 2026?</b></summary>

Start with one Search campaign, exact and phrase keywords, location option "Presence", search partners and Display off, Maximize conversions until about 30 conversions in 30 days, then Target CPA. Clean conversion tracking matters more than any setting. Details and sources are in the skill's references.
</details>

<details>
<summary><b>Is this free?</b></summary>

Yes, MIT-licensed. You only pay for your Claude plan and Higgsfield credits (about 2 credits per image).
</details>

## 🇩🇪 Auf Deutsch

**Marketing Skills für Claude: Instagram-Werbung und Facebook-Anzeigen mit KI erstellen.**
Der Skill `ad-creative-generator` macht aus Claude ein Anzeigenstudio. Er erkennt Branche und Marke, fragt, wofür die Anzeigen sind, und baut aus über 50 bewährten Formaten (Warnung, Chat, Mythos/Fakt, Vergleich, Kassenbon, „Nicht kaufen, wenn …“) fertige Meta-Ads für Aufmerksamkeit, Überlegung und Entscheidung — mit Bildern aus Higgsfield und exakt gesetztem Text, auch mit Umlauten. Eingebaut ist ein Textcheck, der typische KI-Floskeln und KI-Satzmuster entfernt, damit die Anzeigen nach Mensch klingen. Kostenlos und Open Source. Dazu kommt der Skill `google-ads`: Google-Ads-Kampagnen für KMU mit Keyword-Recherche, Keyword-Map, Einstellungen für maximale Conversions, Anzeigentexten, Conversion-Tracking mit Consent Mode v2 und Export für den Google Ads Editor. Als Nächstes kommen Skills für Landingpages, Websites und Werbetexte.

Ideal für Agenturen, Selbstständige und Betriebe, die Werbeanzeigen mit KI erstellen wollen, ohne dass sie nach KI aussehen.

## Contributing

Issues and pull requests are welcome — new ad formats, templates, industry rules or translations.

## License

[MIT](LICENSE) © holmehr

---

<div align="center">

<a href="https://holmehr.de/?utm_source=github&utm_medium=readme&utm_campaign=claude-marketing-skills"><img src="assets/holmehr-banner.jpg" alt="holmehr – Online-Marketing-Agentur aus Dresden für Websites, Google- und Meta-Anzeigen" width="100%"></a>

<sub>Built by <a href="https://holmehr.de/?utm_source=github&utm_medium=readme&utm_campaign=claude-marketing-skills">holmehr</a> · Online-Marketing-Agentur aus Dresden · Websites, Google Ads & Meta Ads</sub>

</div>
