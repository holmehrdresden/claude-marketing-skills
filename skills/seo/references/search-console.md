# Search Console: setup, monthly routine, reading the reports

## Setup (once)
1. Add a **domain property**, verified by a DNS TXT record. It covers http/https and www/non-www.
2. Submit `sitemap.xml`.
3. Run the live URL test on the home page, the main service pages and the location page. Check that the rendered HTML contains the title, the H1 and the main text.
4. Link Search Console to GA4 if GA4 is used, and add the site to Bing Webmaster Tools (it can import from Search Console).
5. Add every user who needs access with their own account; don't share logins.

## Monthly 30-minute routine
The routine comes from practice, not from a Google guide. The basics on titles and indexing status are documented by Google; the title logic is not tested in a controlled way.

| Min | Step | What exactly | Result |
|---|---|---|---|
| 0–5 | Overview | Performance → Search results, last 28 days vs the previous period. Seasonal businesses also compare with the previous year. Look at clicks, impressions, CTR and position, and glance at the AI features report (impressions only, since 31 Aug 2026). | Note anything odd |
| 5–15 | Find candidates | Pages tab → open the top 10 → Queries tab. Look for queries with many impressions and a CTR below your own usual CTR for that position, and for positions 5–20. Optionally use a regex for local terms (`dresden\|neustadt\|in der nähe`) and separate brand from non-brand. | Pick 1–3 pages |
| 15–20 | Title and description | Look at the real results page. If the Map Pack, ads or an AI Overview dominate, the title is not the problem. Otherwise write a new title: dominant query + place + concrete benefit or proof, brand at the end or dropped. Match the H1 and write the description. Log the change with its date, and evaluate earlier changes after 28 days. | Change log |
| 20–25 | Indexing | Indexing → Pages. Look only at important service, location and city pages under "Crawled/Discovered – currently not indexed" or with a wrong canonical. Run the URL test, then request indexing after a fix. Check the sitemap status. | Fix list |
| 25–28 | Health | Core Web Vitals and HTTPS: look for "Poor" groups. Links report: new referring domains and internal links to key pages. Check manual actions and security issues. | Act only on findings |
| 28–30 | Outside Google Search | Bing Webmaster Tools: indexing of the key URLs. Google Business Profile performance (calls, directions, website clicks) and new reviews. Leads in GA4 or the CRM. | Monthly note to the client |

**Template for the monthly note** (German, short):
> Suche November: 1.240 Klicks (+8 % zum Vormonat), 38.500 Einblendungen. Gute Entwicklung bei „Badsanierung Dresden“ (Position 6 → 4). Geändert: Titel der Seite Wärmepumpe (14.11.), Auswertung am 12.12. Google-Profil: 61 Anrufe, 4 neue Bewertungen (alle beantwortet). Offen: zwei Leistungsseiten werden nicht indexiert, Ursache doppelter Text, Vorschlag folgt.

## When rewriting a title is worth it
Google rewrites about 61 % (Zyppy 2022) to 76 % (SEL, Q1 2025) of titles. The most common change is removing the brand. Rewrite only if all three hold:
1. The page is already in positions 1–10. At positions 5–20, the content is usually the lever.
2. The current title clearly doesn't match the dominant query.
3. The results page isn't dominated by the Map Pack or an AI Overview.

Compare against your own CTR at the same position on queries without those elements. Generic CTR curves are outdated since AI Overviews.

## Reading the page indexing report calmly
- **Crawled – currently not indexed:** "a common message", not necessarily an issue. Check only important URLs, with the URL test.
- **Discovered – currently not indexed:** Google postponed the crawl. Improve internal links to the page.
- **Duplicate without user-selected canonical:** not an error. Set a canonical if Google chose the wrong page, or make the pages clearly different.
- **Alternate page with proper canonical tag:** nothing to do.
- **Excluded by 'noindex' tag:** fine for ads landing pages and thank-you pages. An alarm for service pages.
- **Soft 404:** typical for single-page apps that return 200 for unknown URLs. Fix the server status.
- Validation of fixes typically takes up to about two weeks.
