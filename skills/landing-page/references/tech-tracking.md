# Technical build, hosting, tracking

## Targets

Core Web Vitals "good" (75th percentile, mobile and desktop separately): **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1** **[Study: web.dev]**. 0.1 s faster mobile load: +8.4 % retail conversions, +10.1 % travel, **+21.6 %** lead form progress **[Study, commissioned by Google: Deloitte 2019 data]**.

The kit hits this by default: static HTML, CSS and JS inlined by `build.py` (~35–40 KB), WebP images with width/height, hero image `fetchpriority="high"`, everything else `loading="lazy"`, self-hosted woff2 with `font-display: swap`, zero third-party requests before consent.

## Google Ads requirements

Page works in common browsers, no HTTP errors for **AdsBot**, not blocked in robots.txt, same domain as the display URL, no redirect to another domain, accepts unknown URL parameters, not a pure bridge page. Several big sites in our screenshot test blocked headless browsers via Cloudflare: if the client uses bot protection, AdsBot must be allowed through.

## SEO (details in the seo skill)

- **Ads-only page:** `<meta name="robots" content="noindex, follow">` (already in the starter). Never block it in robots.txt, or AdsBot can't check it and Google can't see the noindex.
- **Page that should also rank** (the best page for a service): drop the noindex and add a self-referencing canonical, a title made of service + place + benefit, a description, OG tags and LocalBusiness JSON-LD.
- Everything Google needs must be in the delivered HTML. `build.py` output is static, so this holds as long as no content is injected by JS.
- Don't let bot protection (Cloudflare) block Googlebot, Bingbot, AdsBot or OAI-SearchBot.
- Run `python3 ../seo/scripts/seo_check.py dist/index.html --ad` (or without `--ad` for an organic page) before launch.

## Build and deliver

```bash
bash scripts/fonts.sh job "archivo:600,800" "inter:400,600"   # self-hosted fonts → job/fonts + job/fonts.css
python3 scripts/build.py job dist                               # inline CSS/JS, WebP, dimensions
node scripts/shoot.js dist                                      # 4 screenshots: desktop/mobile, first screen/full
python3 scripts/qa.py dist [--kleinunternehmer]                 # static checks
```
Deliver the `dist` folder (index.html, img/, fonts/, legal pages). It runs on any static host: the client's existing webspace (upload via FTP into `/lp/<name>/`), Netlify, Cloudflare Pages, Vercel, GitHub Pages. For German clients prefer hosting in the EU and on the client's own domain (Google domain rule, trust).

## Form backend

`form.funnel` posts `FormData` to `data-endpoint` (any form service or the client's own script). Without an endpoint it runs in preview mode (shows the thank-you state, sends nothing). Every external service that receives form data needs a data-processing agreement (Art. 28 GDPR). Facts found: Web3Forms runs from India, stores submissions up to 3 years, US sub-processors (own DPA); Netlify infrastructure "primarily in the US" (forum answer only). Formspree, Formspark, Brevo DPAs not checked. Simplest for German clients: an EU-hosted backend, the client's CRM webhook, or a small PHP mailer on their own webspace. HTTPS always.

Hidden fields added automatically by `lp.js`: `utm_*`, `gclid`, `gbraid`, `wbraid`, `fbclid` (from the first page view of the session), `page`, `event_id` (new per submit) and `fbp`/`fbc` (from Meta's cookies, only present after consent). Honeypot field `website` must stay empty.

## Events (dataLayer)

| Event | When |
|---|---|
| `lead_form_start` | first answer in a funnel |
| `lead_submit` | successful submit (once); carries `event_id`, the same value as the hidden field |
| `lead_call_click` | click on any `tel:` link (`data-loc` tells where) |
| `lead_whatsapp_click` | click on a `wa.me` link |

Map them in the client's tag setup **after consent**: Google Ads conversion (+ enhanced conversions if consented), Meta `Lead` with `{eventID: event_id}` from the dataLayer, and the backend/CRM sends the same `event_id` (from the hidden field) plus hashed email/phone and `fbp`/`fbc` via the Conversions API, so Meta deduplicates. The meta-ads skill's setup document lists every step. Calls: Google call conversions or a tracking number; count call clicks only as micro-conversions.

## Consent banner

Not part of the kit on purpose: use the client's existing CMP or a certified one (Consent Mode v2 Basic). Requirements: "Ablehnen" on the first layer, equal weight, nothing pre-ticked, a permanent "Cookie-Einstellungen" link (footer of the kit). Fair, clearly worded banners are both compliant and give more measured conversions than dark patterns that get challenged.

## Testing before launch

Mobile 390 px and desktop · inside the Instagram and Facebook in-app browser · a test lead all the way into the inbox/CRM · the "Ablehnen" path in the banner (no tags fire) · Lighthouse mobile · `qa.py` clean · legal links on landing and thank-you state · `tel:` and WhatsApp links on a real phone.
