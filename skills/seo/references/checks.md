# The 20 popular "SEO checks for your vibe-coded website", rated

**A** = must, **B** = useful, **C** = myth as a ranking lever. ⚙ = `seo_check.py` checks it.

| # | Check | Verdict | Prio | Why |
|---|---|---|---|---|
| 1 ⚙ | Remove noindex | Right, must | A | No index means no search and no AI Overviews. On JS sites, never put noindex in the initial HTML. |
| 2 ⚙ | Check robots.txt | Right, must | A | No `Disallow: /`; CSS and JS free. robots.txt is not an indexing switch. |
| 3 | HTTPS | Right, must | A | Basic requirement and part of page experience. |
| 4 ⚙ | Mobile layout | Right, must | A | Mobile-first indexing; vitals are measured separately on mobile. ⚙ checks the viewport meta only. |
| 5 | Verify Search Console | Right, must | A | Indexing reports, sitemaps, and the AI report since 31 Aug 2026. |
| 6 ⚙ | Meta title | Right, must, but no fixed character limit | A | A main title source. Google truncates by device width and rewrites 61–76 % of titles. |
| 7 ⚙ | Internal links | Right, must | A | Google finds pages through links; anchors feed into titles. ⚙ flags click handlers without href. |
| 8 ⚙ | sitemap.xml | Useful | B | Helps new and weakly linked pages. Use `lastmod` with a timezone and no nested indexes. |
| 9 ⚙ | Canonical tags | Useful | B | Against duplicates. On JS sites, put it in the initial HTML and never change it with JS. |
| 10 ⚙ | Meta descriptions | Useful for clicks, not a ranking factor | B | Google often writes the snippet itself. |
| 11 ⚙ | Compress images | Useful | B | The main route to a good LCP. ⚙ flags missing width/height and very large files. |
| 12 | Core Web Vitals | Useful, weak signal | B | LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. No official change in 2025/26. |
| 13 ⚙ | Alt texts | Useful | B | Image search, accessibility, images as a way into AI features. |
| 14 | Broken links | Useful | B | A user and crawl problem, not a penalty. Normal 404s are fine. |
| 15 | Clean URL slugs | Useful for new pages, little ranking effect | B | Change existing URLs only with a 301. |
| 16 ⚙ | og:image | Useful for sharing, not a ranking factor | B | Link previews in WhatsApp and social; og:title is a possible title source. |
| 17 ⚙ | Schema markup | Partly right | B/C | Organization, LocalBusiness and Breadcrumb make sense. There is no AI or ranking bonus, FAQ snippets are retired, and self-collected reviews don't get stars. ⚙ warns on FAQPage and AggregateRating. |
| 18 | Exactly one H1 | Myth as a ranking lever | C | One clear main heading is good practice; several H1s are harmless. |
| 19 | Heading order | Myth as a ranking lever | C | Mueller: fixing it doesn't change rankings. |
| 20 | llms.txt | Myth | C | Google Search doesn't use it ("neither harm nor help"). No evidence that OpenAI uses it. |
