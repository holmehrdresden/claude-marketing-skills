---
name: seo
description: SEO for small-business websites in 2026. Covers technical checks for vibe-coded and AI-built sites (empty HTML shell, noindex, canonicals, robots, 404s), on-page, Google Business Profile and local SEO, reviews under German law (UWG), city pages without doorway risk, ads landing pages (noindex, follow) and AI search (AI Overviews, ChatGPT search, llms.txt myth). Includes a page checker script and a monthly 30-minute Search Console routine. Use for SEO, Suchmaschinenoptimierung, "warum werde ich nicht gefunden", Google-Profil, Search Console, local SEO, AI Overviews/GEO, or before launching any website.
---

# SEO for small-business websites

This skill takes SEO work off the user's hands for small businesses such as trades, practices, restaurants, local services, B2B services and small shops, mostly in Germany. It covers launch checks for a new site, a check of an existing site, local SEO with the Google Business Profile, and a monthly Search Console routine. It is current as of December 2026.

**Core idea:** in 2026 visibility comes from three boring things, not from AI tactics. Google's AI guide (updated 2 Dec 2026) says AI Overviews and AI Mode run on normal ranking, and that no special markup or llms.txt is needed.
1. **Indexability.** Many AI-built sites look fine to people and are empty for Google.
2. **A maintained Google Business Profile.** It is the strongest local factor.
3. **Content only this business can supply:** prices, real projects, photos, names, reviews.

The tactics that are easiest to sell have lost their value: schema for "AI rankings", FAQ snippets (retired 7 May 2026), llms.txt, and mass city pages.

## Files

- `references/rules.md`: 52 rules in 8 groups, each with its source type. This is the rule set.
- `references/checks.md`: verdicts on the 20 popular "SEO checks for your vibe-coded website". Rated A (must), B (useful) or C (myth).
- `references/local.md`: Google Business Profile, citations, reviews and German review law, and when a city page is legitimate.
- `references/search-console.md`: the monthly 30-minute routine, how to read the indexing report, and the title test.
- `scripts/seo_check.py`: checks a built HTML file or folder for indexability and on-page basics:
  - noindex, canonical, title, description, H1, lang, viewport
  - OG tags, alt texts, image sizes, real links, JSON-LD types
  - an empty JS shell
  - robots.txt and sitemap.xml
  - `--ad` checks an ads landing page (expects `noindex, follow`).

## Workflow

### A. Before launch (new site or one built with the landing-page skill)
1. Run `python3 scripts/seo_check.py <folder or page.html>` and fix every **A** finding.
2. View the page source, not the rendered page. Title, description, canonical, robots, H1 and the main text must be in the delivered HTML (rules 13–17).
3. Check robots.txt and bot protection. Googlebot, Bingbot, OAI-SearchBot and AdsBot must not be blocked (rule 18, 49).
4. Set up Search Console (domain property) and Bing Webmaster Tools, submit the sitemap, and run a live URL test on the key pages.
5. Make sure the name, address and phone in the imprint and contact page match the Google Business Profile exactly.

### B. "Why aren't we found?" (existing site)
Work in this order, because each step makes the next one meaningless if it fails:
1. Indexing: the Search Console page indexing report and a `site:` check of the key URLs.
2. Rendering: the source test.
3. Google Business Profile: category, name, hours, photos, reviews.
4. Content substance: one page per main service, with prices or ranges, process, projects and photos.
5. Titles and snippets: use the routine in `search-console.md`.
6. Speed and Core Web Vitals, as a tie-breaker.

Deliver a short list of findings with a priority (A/B/C) and the fix. Mark each recommendation with its basis: [Google], [Anbieter], [Praxis], [Recht] or [Ableitung].

### C. Local SEO
Follow `references/local.md`. Start with the profile (name, primary category, hours including holidays, pin, services, photos). Then set up a review routine that complies with Google's rules and the UWG. Add city pages only where real jobs exist and the page has its own substance.

### D. Monthly routine
Follow `references/search-console.md`. It takes 30 minutes and ends with a short note to the client. Log title changes with the date and evaluate them after 28 days.

## Working with other skills
- **landing-page:** run `seo_check.py` before delivery.
  - An **ads landing page** that only exists for a campaign gets `noindex, follow` and is never blocked in robots.txt, so AdsBot can check it.
  - A landing page that is the best page for a service stays indexable with a proper title.
  - The landing-page skill's copy rules (specific facts, real photos, prices) are also the strongest SEO content rules.
- **unslop-design:** the material it asks for (photos of the place, names, prices, hours) is the same content Google's guide asks for. Collect it once.
- **google-ads / meta-ads:** UTM parameters don't hurt SEO. Ads landing pages follow the noindex rule above.

## Rules
- **Never promise rankings, traffic or AI-Overview placements.** Say what is documented and what is practice.
- **Don't sell myths.** That covers llms.txt as a ranking factor, "exactly one H1", heading order, keyword density, "GEO" as its own discipline, and schema for AI visibility.
- **Never mass-generate pages** for cities, question variants or "fan-out" queries. That is scaled content abuse, and it now explicitly applies to AI answers too.
- **Reviews:** no gating, no incentives, no fake reviews. Email requests only with consent or under § 7 (3) UWG. If reviews are shown on the site, add a § 5b (3) UWG note on whether and how their authenticity is checked.
- Write titles and descriptions for people: service + place + concrete benefit. Google rewrites 61–76 % of titles anyway, so a wording that fits the page beats a character count.
- Avoid the words "Fachjargon" and "Fachchinesisch" in client-facing text.

## Sources
Built from the research report "SEO für KMU Websites 2026" (Dec 2026). Main sources:
- Google Search Central: AI features guide (updated 2 Dec 2026), spam policies, JavaScript SEO update Dec 2025, title links, the page indexing report, and the FAQ rich results retirement (7 May 2026).
- OpenAI crawler documentation.
- Whitespark Local Search Ranking Factors 2026 and the BrightLocal 2026 consumer review survey.
- Ahrefs, Seer and Pew on AI Overview click-through.
- UWG § 5b, Anhang Nr. 23b, § 7.
Re-check anything dated before relying on it in 2027.
