<div align="center">

<img src="assets/hero.jpg" alt="Claude Marketing Skills: open-source Claude skills for Instagram ad creatives, Google Ads campaigns and landing pages" width="100%">

# Claude Marketing Skills

**Your marketing team, as Claude skills.** Open-source Agent Skills that create scroll-stopping Instagram & Facebook ads, complete Meta Ads and Google Ads campaigns and the landing pages that turn those clicks into customers. For any business, built on formats, settings and research that hold up in 2026.

[![License: MIT](https://img.shields.io/badge/License-MIT-B2C246.svg?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-0A141E?style=flat-square)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757?style=flat-square)](#installation)
[![Made by holmehr](https://img.shields.io/badge/made%20by-holmehr.-B2C246?style=flat-square)](https://holmehr.de/?utm_source=github&utm_medium=readme&utm_campaign=claude-marketing-skills)

[Examples](#what-it-creates) · [Templates](#57-ready-ad-templates) · [Meta Ads](#meta-ads-skill) · [Google Ads](#google-ads-skill) · [Landing pages](#landing-page-skill) · [Unslop design](#unslop-design-skill) · [SEO](#seo-skill) · [Install](#installation) · [Usage](#usage) · [Ad formats](#57-ad-formats-inside) · [FAQ](#faq) · [Deutsch](#-auf-deutsch)

</div>

---

## Why this exists

AI can write ad copy. But most AI ad *images* look like AI ad images: glossy, generic, ignored.

What actually stops the scroll on Instagram in 2026 are ads that **don't look like ads**: a notes-app screenshot, a chat, a warning sign, a receipt, a "Don't buy this". These skills teach Claude those formats, the funnel logic behind them and a production pipeline that gets every word right.

| Without this skill | With `ad-creative-generator` |
| --- | --- |
| "Make me an Instagram ad" → stock-looking graphic | 6–8 concepts from 57 proven formats, each with a ready template, mapped to TOFU / MOFU / BOFU |
| AI image with broken text and wrong umlauts | AI image from Higgsfield + text typeset in HTML, pixel-exact |
| Same template for every brand | Detects the industry, adopts brand colours, logo and font |
| One ad, take it or leave it | Proposes, builds, reviews itself, iterates until you're happy |
| Ad image only | Image + primary text (≤125 chars) + headline (≤40) + CTA |
| Copy that screams "written by AI" | Built-in human-copy pass: no buzzwords, no AI sentence patterns, concrete details |

## What it creates

Ten industries, ten formats, one skill. Photos and logos made with Higgsfield, all brands are fictional examples: swap in yours.

<table>
<tr>
<td align="center"><img src="skills/ad-creative-generator/examples/1-tofu-bakery-warning-de.jpg" width="180" alt="Instagram ad for a bakery in warning format, created with Claude"><br><sub><b>Bakery</b><br>TOFU · Warning · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/2-tofu-recruiting-chat-de.jpg" width="180" alt="Recruiting ad for electricians in chat format, created with Claude"><br><sub><b>Trades recruiting</b><br>TOFU · Chat dialog · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/3-mofu-physio-myth-fact.jpg" width="180" alt="Physiotherapy Facebook ad in myth vs fact format, created with Claude"><br><sub><b>Physiotherapy</b><br>MOFU · Myth vs fact</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/4-mofu-coffee-comparison.jpg" width="180" alt="Coffee subscription Meta ad in split comparison format, created with Claude"><br><sub><b>Coffee subscription</b><br>MOFU · Split comparison</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/5-bofu-mattress-dont-buy.jpg" width="180" alt="E-commerce mattress ad in don't buy this format, created with Claude"><br><sub><b>Mattress shop</b><br>BOFU · Don't buy this</sub></td>
</tr>
<tr>
<td align="center"><img src="skills/ad-creative-generator/examples/6-bofu-plumber-fixed-price.jpg" width="180" alt="Plumbing Facebook ad with fixed price card, created with Claude"><br><sub><b>Plumber</b><br>BOFU · Fixed-price card · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/7-tofu-heatpump-cost-year.jpg" width="180" alt="Heat pump Instagram ad in what-it-costs format, created with Claude"><br><sub><b>Heat pumps</b><br>TOFU · What it costs 2026 · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/8-mofu-tax-calc-example.jpg" width="180" alt="Tax app Meta ad with calculation example, created with Claude"><br><sub><b>Tax app</b><br>MOFU · Calculation example · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/9-bofu-coffee-deal-tag.jpg" width="180" alt="Coffee e-commerce ad with deal price tag, created with Claude"><br><sub><b>Coffee shop</b><br>BOFU · Deal price tag · 🇩🇪</sub></td>
<td align="center"><img src="skills/ad-creative-generator/examples/10-mofu-dental-segment-card.jpg" width="180" alt="Dental practice carousel card ad, created with Claude"><br><sub><b>Dental practice</b><br>MOFU · Segment carousel card · 🇩🇪</sub></td>
</tr>
</table>

## 57 ready ad templates

One template for every format in the [format library](skills/ad-creative-generator/references/format-library.md). Each is a 1080×1350 HTML file with a fictional example brand. Claude swaps in your brand colours, logo, copy and Higgsfield images, then renders it. Formats that rely on real customers (chat feedback, testimonial video, forum thread) ship with placeholders and are only used with genuine material.

<table>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/notes-app.jpg" width="130" alt="Notes app ad template for Claude"><br><sub><b>Notes app</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/chat-dialog.jpg" width="130" alt="Chat with photo + keyboard ad template for Claude"><br><sub><b>Chat with photo + keyboard</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/chat-feedback.jpg" width="130" alt="Chat feedback (long-press menu) ad template for Claude"><br><sub><b>Chat feedback (long-press menu)</b><br>MOFU/BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/forum-thread.jpg" width="130" alt="Forum / Reddit thread ad template for Claude"><br><sub><b>Forum / Reddit thread</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/email-screenshot.jpg" width="130" alt="Email screenshot ad template for Claude"><br><sub><b>Email screenshot</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/push-notification.jpg" width="130" alt="Push notification ad template for Claude"><br><sub><b>Push notification</b><br>BOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/search-bar.jpg" width="130" alt="Search bar ad template for Claude"><br><sub><b>Search bar</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/playlist.jpg" width="130" alt="Playlist ad template for Claude"><br><sub><b>Playlist</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/greenscreen.jpg" width="130" alt="Greenscreen ad template for Claude"><br><sub><b>Greenscreen</b><br>TOFU/MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/story-wanted.jpg" width="130" alt="Story "WANTED" ad template for Claude"><br><sub><b>Story "WANTED"</b><br>TOFU→BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/warning.jpg" width="130" alt="Warning ad template for Claude"><br><sub><b>Warning</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/handwritten-flaw.jpg" width="130" alt="Honest side effect (handwritten) ad template for Claude"><br><sub><b>Honest side effect (handwritten)</b><br>MOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/coming-soon.jpg" width="130" alt="Censored / coming soon ad template for Claude"><br><sub><b>Censored / coming soon</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/dont-be-an-idiot.jpg" width="130" alt=""Don't be an idiot" ad template for Claude"><br><sub><b>"Don't be an idiot"</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/double-meaning.jpg" width="130" alt="Double meaning ad template for Claude"><br><sub><b>Double meaning</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/dont-buy-this.jpg" width="130" alt="Don't buy this ad template for Claude"><br><sub><b>Don't buy this</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/not-for-everyone.jpg" width="130" alt="Not for everyone ad template for Claude"><br><sub><b>Not for everyone</b><br>MOFU/BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/breaking-drop.jpg" width="130" alt="Breaking / drop / low stock ad template for Claude"><br><sub><b>Breaking / drop / low stock</b><br>BOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/advertorial-article.jpg" width="130" alt="News article ad template for Claude"><br><sub><b>News article</b><br>TOFU/MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/zero-stars.jpg" width="130" alt="Zero stars ad template for Claude"><br><sub><b>Zero stars</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/split-comparison.jpg" width="130" alt="Split comparison (meme) ad template for Claude"><br><sub><b>Split comparison (meme)</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/before-after.jpg" width="130" alt="Before/after photo ad template for Claude"><br><sub><b>Before/after photo</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/myth-vs-fact.jpg" width="130" alt="Myth vs fact ad template for Claude"><br><sub><b>Myth vs fact</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/reasons-table.jpg" width="130" alt="5 reasons why (table) ad template for Claude"><br><sub><b>5 reasons why (table)</b><br>MOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/same-job.jpg" width="130" alt="Same job, different ingredients ad template for Claude"><br><sub><b>Same job, different ingredients</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/receipt.jpg" width="130" alt="Receipt / price comparison ad template for Claude"><br><sub><b>Receipt / price comparison</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/lets-talk-numbers.jpg" width="130" alt="Let's talk numbers ad template for Claude"><br><sub><b>Let's talk numbers</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/stat-headline.jpg" width="130" alt="Stat headline ad template for Claude"><br><sub><b>Stat headline</b><br>MOFU/BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/venn.jpg" width="130" alt="Venn (2 circles) ad template for Claude"><br><sub><b>Venn (2 circles)</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/three-circles.jpg" width="130" alt="Daily use does X (3 circles) ad template for Claude"><br><sub><b>Daily use does X (3 circles)</b><br>MOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/problem-solution.jpg" width="130" alt="Problem → solution ad template for Claude"><br><sub><b>Problem → solution</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/day1-day30.jpg" width="130" alt="Day 1 → day 30 ad template for Claude"><br><sub><b>Day 1 → day 30</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/demographic-callout.jpg" width="130" alt="Demographic callout ad template for Claude"><br><sub><b>Demographic callout</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/tap-your-goal.jpg" width="130" alt="Tap your goal ad template for Claude"><br><sub><b>Tap your goal</b><br>TOFU/MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/quiz.jpg" width="130" alt="Quiz "Guess who I am?" ad template for Claude"><br><sub><b>Quiz "Guess who I am?"</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/tier-list.jpg" width="130" alt="Tier list ad template for Claude"><br><sub><b>Tier list</b><br>TOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/whiteboard-poll.jpg" width="130" alt="Whiteboard poll ad template for Claude"><br><sub><b>Whiteboard poll</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/audience-question.jpg" width="130" alt="Audience question ad template for Claude"><br><sub><b>Audience question</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/x-but-for-y.jpg" width="130" alt=""Like X, but for Y" ad template for Claude"><br><sub><b>"Like X, but for Y"</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/text-on-texture.jpg" width="130" alt="Text on texture ad template for Claude"><br><sub><b>Text on texture</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/doodle.jpg" width="130" alt="Doodle ad template for Claude"><br><sub><b>Doodle</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/cartoon.jpg" width="130" alt="Cartoon ad template for Claude"><br><sub><b>Cartoon</b><br>TOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/recipe-howto.jpg" width="130" alt="Recipe / how-to ad template for Claude"><br><sub><b>Recipe / how-to</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/x-signs.jpg" width="130" alt=""X signs you …" ad template for Claude"><br><sub><b>"X signs you …"</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/listicle-faces.jpg" width="130" alt="Listicle with faces ad template for Claude"><br><sub><b>Listicle with faces</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/ugc-photo.jpg" width="130" alt="Native UGC photo ad template for Claude"><br><sub><b>Native UGC photo</b><br>TOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/behind-scenes.jpg" width="130" alt="Behind the scenes / sourcing ad template for Claude"><br><sub><b>Behind the scenes / sourcing</b><br>MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/partner-carousel.jpg" width="130" alt="Partner carousel ad template for Claude"><br><sub><b>Partner carousel</b><br>MOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/testimonial-video.jpg" width="130" alt="Testimonial video ad template for Claude"><br><sub><b>Testimonial video</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/bundle.jpg" width="130" alt="Bundle ad template for Claude"><br><sub><b>Bundle</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/coupon.jpg" width="130" alt="Coupon / ticket ad template for Claude"><br><sub><b>Coupon / ticket</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/wanted-offer.jpg" width="130" alt=""WANTED" offer ad template for Claude"><br><sub><b>"WANTED" offer</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/price-anchor.jpg" width="130" alt="Price anchor ad template for Claude"><br><sub><b>Price anchor</b><br>BOFU</sub></td></tr>
<tr><td align="center"><img src="skills/ad-creative-generator/examples/formats/fixed-price.jpg" width="130" alt="Fixed-price offer card ad template for Claude"><br><sub><b>Fixed-price offer card</b><br>BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/calc-example.jpg" width="130" alt="Calculation example ad template for Claude"><br><sub><b>Calculation example</b><br>MOFU/BOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/cost-year.jpg" width="130" alt="What X costs in 2026 ad template for Claude"><br><sub><b>"What X costs in 2026"</b><br>TOFU/MOFU</sub></td><td align="center"><img src="skills/ad-creative-generator/examples/formats/deal-tag.jpg" width="130" alt="Deal price tag ad template for Claude"><br><sub><b>Deal price tag</b><br>BOFU</sub></td></tr>
</table>

## Skills

| Skill | Status | What it does |
| --- | --- | --- |
| [`ad-creative-generator`](skills/ad-creative-generator) | ✅ available | Instagram & Facebook ad creatives (4:5 feed, 9:16 stories/reels) for any brand. 57 formats with ready templates. Picks formats per industry and funnel stage, generates images with Higgsfield, writes human-sounding copy, renders, reviews, iterates. |
| [`meta-ads`](skills/meta-ads) | ✅ available | Complete Meta (Facebook & Instagram) campaigns for SMBs, built for Andromeda: objective and structure from Meta's 50-results formula, a creative concept matrix (5 pillars × sender × format), copy, instant forms, Pixel + Conversions API with EU consent, German legal checks (AGG, HWG, UWG, Meta's personal-attributes policy) and a 30-day plan. Based on deep research and 5 analysed practitioner videos (Dec 2026). |
| [`google-ads`](skills/google-ads) | ✅ available | Complete Google Ads campaigns for SMBs: keyword research and keyword map, structure, settings, responsive search ads, assets, conversion tracking incl. EU consent mode, Google Ads Editor export and a 30-day optimisation plan. Based on fresh research (Dec 2026). |
| [`landing-page`](skills/landing-page) | ✅ available | Landing pages that continue the ad, adopt the client's corporate design and meet German/EU rules: multi-step funnels, sticky mobile CTA, self-hosted fonts, tracking events, screenshots and automatic QA. Built on deep research and 20 analysed live pages (Dec 2026). |
| [`unslop-design`](skills/unslop-design) | ✅ available | Makes AI-generated pages look made by people. Starts from real material (place, work, facts) instead of the generator's skeleton, audits 50 AI-design tells (first wave: glow, pills, icon cards; second wave: SaaS card kit, cream + terracotta, default fonts, no photos on the first screen) and fixes the craft. Built on a live comparison of 19 sites (Dec 2026). |
| [`seo`](skills/seo) | ✅ available | SEO for small-business sites in 2026: launch checks for vibe-coded sites (empty JS shell, noindex, canonicals), Google Business Profile and reviews under German law, city pages without doorway risk, noindex rules for ads landing pages, AI search facts and myths (llms.txt), a page checker and a monthly 30-minute Search Console routine. |
| `website` | 🔜 next | Small-business websites that rank and convert. |
| `copywriting` | 🔜 planned | Sales copy for pages, ads and emails, without the AI sound. |

Star or watch the repo to get new skills as they land.

## Meta Ads skill

<img src="skills/meta-ads/examples/preview.jpg" alt="Meta Ads campaign plan built with Claude: one campaign, one ad set, five creative concepts, instant form and 30-day plan" width="100%">

Since Andromeda, Meta picks the ad first and finds the audience through it. `meta-ads` builds campaigns for that world:

- **Structure from the numbers, not from habit.** Meta's own rule (ad sets need ~50 results a week) decides how many ad sets the budget can carry. At 10–150 € a day that is one campaign and one ad set, and the skill tells you why "Learning limited" is normal.
- **The creative is the targeting.** A concept matrix with five pillars (problem, outcome, objection, offer, proof), each with a different sender and format, plus a diversity check before every launch. Briefs go straight to `ad-creative-generator`; video concepts get a script for the owner or team instead of fake AI people.
- **Leads that become customers.** Instant forms with qualifying questions and close-form exits, website vs form vs WhatsApp vs calls, CRM routing, conversion leads only when the CRM data is there, value rules only with evidence.
- **Tracking and law for Germany.** Pixel + Conversions API only after consent, the Core Setup trap for practices, naming and UTM macros, special ad category for jobs, AGG, HWG, § 5b UWG, the EU ban on social-issue ads, Meta's rule against addressing personal attributes.
- **One setup document, copy and paste.** No CSVs: you get a single page in Ads Manager click order, campaign → ad set → ad 1, 2, 3 → instant form, every typed value with a copy button. Tracking and UTM steps are added for each case: instant form, landing page (Pixel + Conversions API with consent and deduplication), shop, WhatsApp, calls ([form example](skills/meta-ads/examples/rohrwerk-badsanierung/meta-ads-setup.md), [landing page example](skills/meta-ads/examples/rohrwerk-badsanierung-landingpage/meta-ads-setup.md)). `check_plan.py` tests budget vs structure, concept diversity, copy length and risky German phrases before it is built.
- **Claims checked.** Popular advice from five practitioner videos (3–6 ads per ad set, +20 % scaling, iOS leads are better, "turn off all enhancements") is compared with the evidence. Every rule carries its label: Meta, practice, vendor data or derived.

```text
Set up Meta Ads for our bathroom renovations in Dresden, 50 € a day, we want inquiries via form.
```

## Google Ads skill

From "we want more inquiries from Google" to a campaign you can import:

- **Keyword research → keyword map** with Google Keyword Planner data: intent filter, clusters, one ad group per service, one landing page per ad group.
- **Settings that don't waste small budgets**: Search first, location "Presence", partners and Display off, Maximize conversions → Target CPA at 30 conversions, auto-apply mostly off.
- **Responsive search ads that pass every limit**: 12–15 headlines, 4 descriptions, sitelinks and callouts, all checked by `check_ads.py` and written to sound human.
- **Tracking that Smart Bidding can learn from**: primary vs secondary conversions, enhanced conversions, offline import via Data Manager, Consent Mode v2 for the EU and Germany.
- **Google Ads Editor CSV export** plus launch checklist and a 30-day optimisation plan.
- Every recommendation is tied to the account's data level, and Google's own claims are labelled as such.

```text
Set up Google Ads for my plumbing business in Dresden, 30 € a day, we want emergency calls.
```

## Landing page skill

An ad is only as good as the page it lands on. `landing-page` builds that page: one page per ad group, one goal, the ad's sentence as the headline and the client's own design.

<table>
<tr>
<td align="center" width="33%"><img src="skills/landing-page/examples/previews/rohrwerk-notdienst-hero.jpg" alt="Landing page for a plumbing emergency service, built with Claude"><br><sub><b>Plumber, emergency</b><br>Google Search ad → call first, callback funnel</sub></td>
<td align="center" width="33%"><img src="skills/landing-page/examples/previews/corelab-physio-hero.jpg" alt="Landing page for a physiotherapy practice, built with Claude"><br><sub><b>Physiotherapy</b><br>Meta myth vs fact ad → appointment funnel</sub></td>
<td align="center" width="33%"><img src="skills/landing-page/examples/previews/voltwerk-jobs-hero.jpg" alt="Recruiting landing page with application funnel, built with Claude"><br><sub><b>Recruiting electricians</b><br>Meta chat ad → 60-second application</sub></td>
</tr>
<tr>
<td align="center"><img src="skills/landing-page/examples/previews/rohrwerk-notdienst-mobile.jpg" width="190" alt="Mobile view of the plumber landing page"></td>
<td align="center"><img src="skills/landing-page/examples/previews/corelab-physio-mobile.jpg" width="190" alt="Mobile view of the physiotherapy landing page"></td>
<td align="center"><img src="skills/landing-page/examples/previews/voltwerk-jobs-mobile.jpg" width="190" alt="Mobile view of the recruiting landing page"></td>
</tr>
</table>

<sub>Three fictional brands, three different corporate designs, one kit. Full pages: [`skills/landing-page/examples`](skills/landing-page/examples) (open `index.html`).</sub>

- **Research first.** Anatomy studies, industry playbooks for trades, practices, tax/legal, recruiting, hospitality, e-commerce, SaaS and real estate, plus 20 live pages screenshotted on desktop and mobile and analysed. Every rule carries its evidence level.
- **Matches the ad.** Reads the hook, visual, offer and CTA from `ad-creative-generator`, the concepts and ad URLs from `meta-ads`, or the ad groups and final URLs from `google-ads`, and continues them on the page.
- **Your design, measured.** `extract_brand.js` renders the client's website and reads colours, fonts, buttons and logo. The page uses those tokens, nothing else.
- **No AI look.** A checklist of the patterns people now recognise (centered hero with pill badge, purple gradients, icon grids, round "500+" stats) and a copy check for AI sentence patterns in German and English.
- **Converts on mobile.** Full-width CTA in the first screen, proof with count and date, multi-step funnel with image tiles, sticky action bar, CTA repeated 3 to 6 times.
- **German law built in.** Impressum and privacy links, no third-party requests before consent, self-hosted fonts, review notes per § 5b UWG, stars with count and period (BGH 2024), price rules, plus check points for HWG, BRAO/StBerG, AGG and BFSG.
- **Ships as a folder.** One static `index.html` (~40 KB), WebP images, fonts, screenshots and a QA report. Upload anywhere.

```text
Build the landing page for my Google Ads ad group "Rohrbruch Notdienst Dresden". Our site is example.com.
```

## Unslop design skill

Most AI-built pages now avoid purple gradients, and they still look generated. We loaded 10 current Show HN sites and 9 studio and brand sites side by side and measured them. The difference was **material**. The human sites put real photos, products and places on the first screen (median 23 large images vs 0.5) and take their colours from them. The AI sites put a headline, a subline and a rounded mockup card there.

<img src="skills/unslop-design/examples/before-after.jpg" alt="The same tax advisor page in three stages: AI draft, AI tells removed but still generic, rebuilt material-first" width="100%">

<sub>The same fictional tax advisor in four stages. 1: the AI draft. 2: every classic tell removed, still empty. 3: material first, but rejected in review as too short and without people. 4: rebuilt after a yes/no review of 17 human-made reference sites: 13 sections, team and customers in the photos, one consistent corporate design.</sub>

- **50 tells with fixes**, including the second wave: the SaaS card kit, cream + terracotta, near-black + acid green, broadsheet chrome, default type stacks and slogan headlines.
- **Material first.** Collect the place, the work, the facts and one hand-made detail, then derive the first screen, 2–3 colours, the type and the density from them. Keep navigation conventional.
- **Measured audit.** `audit.py --render` checks the photo share of the first screen, card kits, fonts, palettes, contrast, concentric radii and tabular numbers, and prints a slop score.
- **Trained on real taste.** We reviewed 17 reference sites (Vonovia, AOK, local Dresden businesses, Pinterest picks) with yes/no questions. The confirmed rules: rich and long beats empty and clean, people in the photos, real numbers only, typography from the client's corporate design.
- **Research included.** Contact sheets of the compared and reference sites, and what transfers to small businesses.

## SEO skill

In 2026, visibility for small businesses comes from indexability, a maintained Google profile and content only the business can supply, not from AI tactics. `seo` checks and fixes exactly that.

- **Catches the vibe-coding trap.** `seo_check.py` finds empty JS shells, noindex, missing canonicals, links without href, robots.txt blocks and FAQ/review markup that no longer pays off.
- **Ads pages vs ranking pages.** `--ad` checks campaign pages for `noindex, follow`. They are never blocked in robots.txt, so AdsBot can check them.
- **Local SEO done right.** Google profile name and category rules, citations for Germany, a review routine that complies with § 5b and § 7 UWG, and city pages only with real local substance.
- **AI search without myths.** AI Overviews run on normal ranking. Allow OAI-SearchBot for ChatGPT search. llms.txt and "exactly one H1" are not levers.
- **Monthly routine.** 30 minutes in Search Console, ending with a short note to the client.

```text
Prüf vor dem Livegang die SEO unserer neuen Website im Ordner dist/ und erklär mir die drei wichtigsten Punkte.
```

### How the skills work together

```
 meta-ads ──────────────► meta-plan.json (concepts, briefs) ─────► ad-creative-generator ──► rendered ads ──┐
                                                                                                           │
 ad-creative-generator ──► brand-kit.json + hook, visual, CTA ──┐                                          │
 meta-ads ──────────────► meta-plan.json (ad URLs) ─────────────┼──► landing-page ──► one page per ad ──► landing-pages.json
 google-ads ────────────► campaign-plan.json (final URLs) ──────┘                                          │
        ▲                                                                                                  │
        └─────────────────── final URL + conversion events (Pixel/CAPI, Google tag) ◄───────────────────────┘
```

## How the ad creative skill works

```
 1. Brand & industry      website, logo, colours, font  ──►  industry detected
 2. Brief                 goal · offer · funnel stages · real proof available?
 3. Concepts              6–8 ideas from 57 formats and templates  ──►  you pick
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

Download [`dist/ad-creative-generator.zip`](dist/ad-creative-generator.zip), [`dist/meta-ads.zip`](dist/meta-ads.zip), [`dist/google-ads.zip`](dist/google-ads.zip) or [`dist/landing-page.zip`](dist/landing-page.zip) and upload it as a custom skill in your Claude.ai skill settings.

### Option 4 – manual

```bash
git clone https://github.com/holmehrdresden/claude-marketing-skills.git
cp -r claude-marketing-skills/skills/* ~/.claude/skills/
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
Erstelle mir Instagram-Werbung für meine Physiotherapie-Praxis. Ziel: mehr Neupatienten.
```

```text
Now build the landing page for the myth vs fact ad. Patients should request a first appointment.
```

Claude reads your brand, asks up to four quick questions (goal, offer, funnel stages or conversion action, real proof), proposes concepts or a page plan and builds.

## 57 ad formats inside

Grouped in [`format-library.md`](skills/ad-creative-generator/references/format-library.md), each with layout, why it works, how to adapt it for services and which image to generate:

- **Native interfaces**: notes app, chat with keyboard, chat feedback, forum thread, email screenshot, push notification, search bar, playlist, greenscreen, story "WANTED"
- **Pattern interrupts**: warning / side effects, censored, "don't be an idiot", double meaning, don't buy this, not for everyone, breaking news, news article, zero stars
- **Comparison & proof**: split comparison meme, before/after, myth vs fact, 5 reasons why, same job different ingredients, receipt, let's talk numbers, stat headline, Venn diagrams, problem → solution, day 1 → 30, demographic callout
- **Interaction**: tap your goal, quiz, tier list, whiteboard poll, audience question
- **Curiosity & handmade**: "like X, but for Y", text on texture, doodle, cartoon, recipe, "X signs you…", listicle
- **Trust & offer**: UGC photo, behind the scenes, partner carousel, testimonial video, bundle, coupon, price anchor
- **Price & offer (German feeds 2026)**: fixed-price offer card, calculation example, "what X costs in 2026", deal price tag, plus the segment carousel

Plus a [human-copy guide](skills/ad-creative-generator/references/human-copy.md) that removes the AI fingerprint from ad text, an [industry matrix](skills/ad-creative-generator/references/industries.md) (agency, trades, restaurants, health, e-commerce, recruiting, real estate, tax & legal) with legal pitfalls, and [57 ready HTML templates](skills/ad-creative-generator/assets/templates).

## Built-in guardrails

- No fake testimonials, reviews, numbers or scarcity presented as real
- No third-party logos (WhatsApp, Apple, Google, newspapers); interfaces are rebuilt generically
- Industry-specific ad rules (health claims, hiring, professional services)
- Text on the image stays short: hook readable in one second
- Every line of copy goes through a human-copy check that strips AI buzzwords and sentence patterns (EN + DE)
- Landing pages: no third-party requests before consent, fonts self-hosted, every star rating with count and date, review verification note, industry law flagged for the client instead of guessed

## FAQ

<details>
<summary><b>How do I create Instagram ads with Claude?</b></summary>

Install the `ad-creative-generator` skill, connect Higgsfield, then ask Claude for Instagram ads for your brand. The skill handles format selection, images, copy and rendering.
</details>

<details>
<summary><b>Are these Claude skills for Meta Ads / Facebook Ads?</b></summary>

Yes. `ad-creative-generator` makes the creatives for Instagram and Facebook placements (1080×1350 feed, 1080×1920 stories and reels) and `meta-ads` builds the campaign around them: objective, structure, concept matrix, copy, instant form, tracking and a 30-day plan. With a connected Meta Ads tool it creates everything paused and never publishes or changes budgets without your explicit OK.
</details>

<details>
<summary><b>How should I set up Meta Ads in 2026 after Andromeda?</b></summary>

For small budgets: one campaign per goal, one ad set, Advantage+ campaign budget and audience with only location, minimum age and customer exclusions as hard limits, bid strategy Highest volume, 4–6 clearly different creative concepts to start and 2–4 new ones every two weeks. Different means a different sender, format or setting, not a new headline on the same picture. Judge by cost per qualified lead from your CRM. Sources and labels are in the skill's references.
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
<summary><b>Can Claude build a landing page for my ads?</b></summary>

Yes. The `landing-page` skill takes the ad (or the Google Ads ad group), measures your website's design, asks for your real proof and builds one static page per ad group: headline from the ad, multi-step form or call-first layout, sticky mobile CTA, tracking events and a legal footer. It screenshots desktop and mobile, runs a QA script and hands you a folder you can upload to any host.
</details>

<details>
<summary><b>Are the landing pages GDPR compliant?</b></summary>

They are built so that nothing from third parties loads before consent: fonts are self-hosted, there are no embedded maps, videos or reCAPTCHA, and tracking events only go to your tags after consent. Impressum, privacy policy and consent banner texts must come from you or a legal generator, and the skill lists industry rules (HWG, BRAO/StBerG, AGG, BFSG) as check points. It is not legal advice.
</details>

<details>
<summary><b>Is this free?</b></summary>

Yes, MIT-licensed. You only pay for your Claude plan and Higgsfield credits (about 2 credits per image).
</details>

## 🇩🇪 Auf Deutsch

**Marketing Skills für Claude: Instagram-Werbung und Facebook-Anzeigen mit KI erstellen.**
Der Skill `ad-creative-generator` macht aus Claude ein Anzeigenstudio. Er erkennt Branche und Marke, fragt, wofür die Anzeigen sind, und baut aus 57 bewährten Formaten mit fertigen Vorlagen (Warnung, Chat, Mythos/Fakt, Vergleich, Kassenbon, „Nicht kaufen, wenn …“) fertige Meta-Ads für Aufmerksamkeit, Überlegung und Entscheidung: mit Bildern aus Higgsfield und exakt gesetztem Text, auch mit Umlauten. Eingebaut ist ein Textcheck, der typische KI-Floskeln und KI-Satzmuster entfernt, damit die Anzeigen nach Mensch klingen. Kostenlos und Open Source. Mit `meta-ads` baut Claude die passende Meta-Kampagne für Facebook und Instagram: Struktur nach Metas eigener 50-Ergebnisse-Regel, eine Konzept-Matrix für Andromeda (Problem, Ergebnis, Einwand, Angebot, Beweis, jeweils mit anderem Absender und Format), Anzeigentexte, Sofort-Formulare mit Qualifizierungsfragen, ein Setup-Dokument in Klick-Reihenfolge des Werbeanzeigenmanagers zum Kopieren und Einfügen, Pixel und Conversions API nach Einwilligung und eine Prüfung auf AGG, HWG, UWG und Metas Regeln zu persönlichen Merkmalen. Dazu kommt der Skill `google-ads`: Google-Ads-Kampagnen für KMU mit Keyword-Recherche, Keyword-Map, Einstellungen für maximale Conversions, Anzeigentexten, Conversion-Tracking mit Consent Mode v2 und Export für den Google Ads Editor. Neu ist der Skill `landing-page`: Landingpages, die die Anzeige weitererzählen, das Corporate Design des Kunden übernehmen, ohne KI-Look auskommen und deutsche Regeln einhalten (Impressum, Cookie-Einwilligung, selbst gehostete Schriften, Bewertungshinweise nach UWG, Sterne mit Anzahl und Zeitraum). Mit Mehrschritt-Formular, mobiler Aktionsleiste, Screenshots und automatischer Prüfung. Grundlage ist eine ausführliche Recherche mit 20 analysierten Live-Seiten. Mit `unslop-design` sehen Seiten nicht mehr nach KI aus: Der Skill baut vom echten Material aus (Ort, Arbeit, Fakten, Fotos), prüft 50 KI-Merkmale wie Karten-Baukasten, Creme mit Terrakotta und Standardschriften und misst, wie viel echtes Foto im ersten Bildschirm steht. Der Skill `seo` prüft Websites vor dem Livegang auf leere JavaScript-Hüllen und noindex, erklärt Google-Unternehmensprofil, Bewertungen nach UWG, Stadtseiten ohne Doorway-Risiko und KI-Suche ohne Mythen und bringt eine monatliche 30-Minuten-Routine für die Search Console mit. Als Nächstes kommen Skills für Websites und Werbetexte.

Ideal für Agenturen, Selbstständige und Betriebe, die Werbeanzeigen mit KI erstellen wollen, ohne dass sie nach KI aussehen.

## Contributing

Issues and pull requests are welcome: new ad formats, templates, industry rules or translations.

## License

[MIT](LICENSE) © holmehr

---

<div align="center">

<a href="https://holmehr.de/?utm_source=github&utm_medium=readme&utm_campaign=claude-marketing-skills"><img src="assets/holmehr-banner.jpg" alt="holmehr, Agentur für Webdesign und Online-Marketing aus Dresden: Landingpages, Google Ads und Meta Ads" width="100%"></a>

<sub>Built by <a href="https://holmehr.de/?utm_source=github&utm_medium=readme&utm_campaign=claude-marketing-skills">holmehr</a> · Webdesign und Online-Marketing aus Dresden · Landingpages, Google Ads & Meta Ads</sub>

</div>
