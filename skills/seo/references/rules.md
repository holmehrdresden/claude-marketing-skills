# 52 SEO rules for small-business sites (Dec 2026)

Basis labels: **[Google]** official Google documentation · **[OpenAI]** OpenAI documentation · **[Anbieter]** tool vendor data (Ahrefs, Whitespark, BrightLocal …) · **[Praxis]** practitioner experience · **[Recht]** German law · **[Ableitung]** our inference. "n.g." = not re-checked in Dec 2026.

## Technical and indexing
1. First check that important pages are indexable. That means no `noindex` in the delivered HTML or in the X-Robots-Tag header, status 200, and not excluded in Search Console. Without the index there is no visibility in search or in AI Overviews. [Google]
2. Never use robots.txt to keep pages out of the index. Use `noindex` for that, and keep the page crawlable so Google can see the tag. [Google]
3. Check robots.txt for a `Disallow: /` left over from development, and for blocked CSS and JS files. [Ableitung]
4. Serve everything over HTTPS. Use a 301 redirect from http, and from www or non-www, to one canonical variant. [Google, n.g.]
5. Build mobile first. Google indexes the mobile version and measures Core Web Vitals separately for mobile. [Google]
6. Set up Search Console (domain property) and Bing Webmaster Tools for every site, and submit the sitemap in both. [Google]/[Praxis]
7. Generate `sitemap.xml` automatically, without nested sitemap indexes. Include `lastmod` in W3C format with a timezone, and list only indexable 200 URLs. [Google]
8. Give every indexable page a self-referencing canonical in the original HTML, and never change it with JavaScript. [Google]
9. Core Web Vitals targets: LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1, at the 75th percentile, measured on mobile. Treat them as a tie-breaker, not as the main goal. [Google]/[Ableitung]
10. Compress images (WebP or AVIF, right dimensions, lazy loading below the first screen) and give width and height. [Ableitung]
11. Fix broken internal links. Leave deleted pages without a successor as a 404, and use a 301 only where a real successor exists. [Google]
12. Don't change ranking URLs for cosmetic reasons. If you must, use a 301 and update the internal links. [Ableitung]

## JavaScript and vibe-coded sites
13. Title, description, canonical, robots, H1 and main text must be in the delivered HTML. Prefer server rendering or a static export (Next.js, Astro). [Google]/[Ableitung]
14. Never put `noindex` in the initial HTML with the plan to remove it with JavaScript. Google may not render such pages. [Google]
15. Every subpage needs its own URL with status 200. Unknown URLs must return a real 404, not a 200 page that says "not found". [Google]
16. Link internally with real `<a href>` links, not click handlers on buttons or divs. [Ableitung]
17. Test every new site with "view page source" and the Search Console live URL test before calling it done. [Ableitung]
18. Check the bot protection at Cloudflare or the host. Googlebot, Bingbot, OAI-SearchBot and AdsBot must not be blocked. [OpenAI]/[Ableitung]

## On-page
19. Give every page its own descriptive title: main service, the place for local pages, then a concrete benefit. Put the brand short at the end, or leave it out. About 30–60 characters is a display rule of thumb; Google sets no limit. [Google]/[Praxis]
20. Avoid near-identical titles across pages, years that go stale, and keyword lists. They trigger rewrites. [Google]
21. Each page needs one clear visible main heading that matches the title. A single H1 is good practice but not a ranking lever, so don't rebuild pages only for heading order. [Google]
22. Write meta descriptions for click-through, not ranking: service, place, proof and next step. Expect Google to replace them often. [Google, n.g.]
23. Give each main service its own page, linked from the menu, the home page and related pages with descriptive anchor text. [Praxis]/[Google]
24. Fill pages with what only this business can supply: prices or ranges, process, duration, real projects, own photos, named people and qualifications. No interchangeable stock photos or platitudes. [Google]/[Ableitung]
25. Keep facts current: prices, hours, team, services. Google names accuracy and freshness explicitly. [Google]
26. Write alt texts that say what is in the picture, without keyword stuffing. [Google]
27. Set `og:title`, `og:description` and `og:image` (1200×630) on important pages. They matter for link previews in WhatsApp and social, not for ranking. [Google]/[Ableitung]
28. Imprint, contact, address and phone must match the Google Business Profile exactly. [Ableitung]

## Structured data
29. Use Organization or LocalBusiness (the right subtype) with name, address, phone, opening hours and geo, plus BreadcrumbList. Shops use Product and merchant listings. [Google, n.g.]
30. Promise no ranking gains from schema. Google says AI search needs no special markup. [Google]
31. Don't mark up self-collected reviews about your own business for stars. They are not eligible. [Google, n.g.]
32. FAQ rich results were retired on 7 May 2026. FAQ sections remain useful as content. [Google]

## Local SEO and Google Business Profile
33. The profile name is exactly the real business name on the sign and in the imprint, with no places, services or slogans added. [Google]
34. Choose the most specific fitting primary category ("the business IS a …") and only a few accurate additional categories. [Google]/[Praxis]
35. No virtual offices. Businesses without customer visits hide the address and set a realistic service area, usually at most about two hours' drive. [Google]
36. Maintain hours including holidays, pin position, services, attributes and real photos. Being open at the time of search is a strong factor. [Praxis]
37. Link the profile to the matching location or main service page, whose title contains the service and the city. [Praxis]
38. List the business with identical data in Apple Business Connect, Bing Places, Gelbe Seiten, Das Örtliche, Das Telefonbuch, 11880 and the most important industry portal. [Ableitung]/[Praxis]

## Reviews and German law
39. Ask every customer for a review, not just the happy ones. Never filter by satisfaction first (no review gating). [Google]/[Recht]
40. Offer nothing in return for reviews: no small discounts, no raffle tickets. Never buy or fake reviews. [Google]/[Recht]
41. Send review requests by email only with consent, or under the existing-customer exception of § 7 (3) UWG with an opt-out notice. [Recht]
42. Answer every review individually, without templates. Professionals bound by confidentiality never confirm that someone was a client or patient. [Anbieter]/[Ableitung]
43. If reviews are shown or quoted on the site, add a note under § 5b (3) UWG saying whether and how their authenticity is checked. Never claim "verified reviews" without checking. [Recht]

## City pages, landing pages, AI content
44. Create city pages only for places with real jobs and their own substance: at least one local reference, a photo on site, a local review, and details on service area, travel, price or scheduling. Pages that only swap the place name are doorway abuse (policy updated 23 Nov 2026). [Google]/[Ableitung]
45. Never mass-generate pages with AI for places, question variants or fan-out queries. That is scaled content abuse. [Google]
46. Set near-identical ads landing pages and A/B variants to `noindex, follow`. Never block them in robots.txt, so AdsBot can check them. [Ableitung]/[Google]
47. An ads landing page that is the best page for a service stays indexable. [Ableitung]

## AI search
48. Treat visibility in AI Overviews and AI Mode as normal SEO: indexable, snippet-eligible, ranking well, with its own substance. Don't sell "GEO" as a separate discipline. [Google]
49. Allow OAI-SearchBot in robots.txt and in firewall rules. GPTBot (training) may be blocked without losing ChatGPT search. [OpenAI]
50. Don't recommend llms.txt as a ranking or visibility measure. At most, offer it as a free extra with no promise attached. [Google]
51. Don't chop text into pieces for AI, rewrite pages "for AI" or manufacture mentions. Aim for real mentions in local press, associations and directories. [Google]/[Praxis]
52. Label the basis of every recommendation, and never give ranking or click numbers as a guarantee. [Ableitung]

## Numbers worth knowing (not guarantees)
- AI Overviews reduce clicks. Ahrefs measured −58 % CTR at position 1 [Anbieter]. Pew found 8 % vs 15 % clicks with and without an AIO [Forschung]. They appear on only about 8 % of 1–2-word searches, which covers many local queries [Forschung].
- Google rewrites roughly 61–76 % of title links [Anbieter].
- Search Console has had an AI features report (impressions only) since 31 Aug 2026 [Google].
- There is no German data on AI Overviews for local searches yet.
