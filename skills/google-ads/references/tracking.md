# Conversion tracking (incl. EU / Germany)

Smart Bidding learns only from **primary** conversion actions in goals used for bidding; secondary actions are observation only **[Google]** ([Help 11461796](https://support.google.com/google-ads/answer/11461796)). GA4 conversions arrive in Google Ads as **secondary** by default ([Help 2375435](https://support.google.com/google-ads/answer/2375435)).

## Conversion actions for lead gen

Google's lead guide: count **"One"** per click for leads ("Every" for sales); optimise **one funnel stage**; ideally a conversion within **7 days** of the click; **≥ 15 conversions in 30 days** at account level; upload offline data **daily** **[Google]** ([Help 13489421](https://support.google.com/google-ads/answer/13489421), [Help 3438531](https://support.google.com/google-ads/answer/3438531)).

| Action | Status | Count | Notes |
| --- | --- | --- | --- |
| Form lead (GTM event on successful submit, not a reloadable thank-you page) | Primary | One | Enhanced conversions on (email + phone) |
| Call from call asset | Primary | One | Minimum call duration as qualifier, e.g. 60–90 s (Google's default unverified) |
| Call from website (Google forwarding number) | Primary | One | Number swap runs via the Google tag → depends on consent |
| Booking / quote request | Primary | One | Google-recommended lead goals |
| Qualified lead (CRM import) | Primary from ≥ 15 / 30 days, else secondary or value signal | One | Daily uploads, proxy values possible |
| Won deal (CRM import) | Secondary or value basis | One | Conversion window must cover the sales cycle |
| tel:/mailto: click, WhatsApp click, scroll, downloads | Secondary | – | Intent, not a confirmed contact |
| GA4 key events | Secondary | – | Avoid double counting next to the Ads tag |
| Purchase (shop) | Primary | Every | Net revenue, unique transaction IDs |

Value-based bidding: ≥ 2 distinct values > 0, no 0-value conversions; proxy values are fine (a whitepaper is worth less than a demo request) **[Google]** ([Help 14792795](https://support.google.com/google-ads/answer/14792795)).

## Enhanced conversions and offline import

- Since **April 2026** enhanced conversions for web and for leads are **one setting**, accepting data from website tags, Data Manager and API **[Google]** ([Help 15713840](https://support.google.com/google-ads/answer/15713840)).
- Enhanced conversions for leads = Google's recommended replacement for plain GCLID imports; median **+10 % conversions** when first-party data is added **[Google]** ([Help 2998031](https://support.google.com/google-ads/answer/2998031)). Send the GCLID whenever possible.
- Since **15 June 2026** the Google Ads API accepts no new users for offline conversion imports → new integrations via the **Data Manager** (UI or Data Manager API), Zapier/HubSpot supported **[Google]** ([Developer Blog](https://developers.google.com/ads/blog/posts/2026/05/changes-to-offline-click-conversion)).
- Normalise before hashing: email lowercase, no spaces; phone in E.164 (+49…); check the match rate in diagnostics. Consent must be "granted" **before** the conversion fires **[Independent]** ([SEJ](https://searchenginejournal.com/the-conversion-setup-errors-that-break-smart-bidding/584671)).

### Maturity path for SMBs

1. Form lead as primary goal + enhanced conversions.
2. Store GCLID in a hidden form field / CRM.
3. Import "qualified" and "won" daily (Data Manager, Zapier/HubSpot) with real or proxy values.
4. From ≥ 15 qualified leads/month switch optimisation to the qualified stage or to value-based bidding.

## Consent Mode v2 (EEA)

- Since March 2024 Google requires `ad_user_data` and `ad_personalization` signals for EEA traffic **[Google]** ([Help 14505993](https://support.google.com/google-ads/answer/14505993)). Without `ad_user_data` consent: no enhanced conversions.
- **Basic:** tags blocked until consent, no data without consent. **Advanced:** tags load with "denied" and send cookieless pings **[Google]** ([Developers](https://developers.google.com/tag-platform/security/concepts/consent-mode)).
- Conversion modelling needs **700 ad clicks in 7 days per country and domain** **[Google]** ([Help 10548233](https://support.google.com/google-ads/answer/10548233)) — most SMBs never reach it.
- A Google-certified CMP is mandatory for publishers, recommended for advertisers.
- **Germany:** § 25 TDDDG requires consent for device access; Consent Mode does not make tracking GDPR-compliant by itself, and Advanced sends data even when consent is refused **[Independent]** ([Dr. Datenschutz](https://www.dr-datenschutz.de/google-consent-mode-datenschutz-bei-der-implementierung/)). The Saxon data protection authority cites VG Hannover (19 Mar 2025, 10 A 5385/22) on Google Tag Manager needing consent **[Independent, authority]** ([SDTB Sachsen](https://www.datenschutz.sachsen.de/download/20260130_Cookies_und_Drittanbieter_in_Websites_und_Apps_datenschutzkonform_einbinden.pdf)).
- **Recommendation for German SMBs [Inference]:** Basic Consent Mode with a certified CMP; CMP loads first, GTM and Google tags only after consent. The modelling benefit of Advanced doesn't apply below 700 clicks/week anyway. A good consent banner is a performance factor; measured conversions in Germany are systematically low — keep that in mind when setting CPA targets. This is not legal advice.

## Tag setup, calls, windows

- Recommended stack: GTM + certified CMP + Consent Mode v2, **native Google Ads conversion tag** for primary leads with enhanced conversions, GA4 in parallel for analysis (key events secondary) **[Inference]**.
- Google Ads attributes to the click date, GA4 to the conversion date; GA4 imports can lag up to 24 h **[Google]**.
- **Google forwarding numbers are available in Germany** (local and toll-free); they record time, duration, campaign and ad group **[Google]** ([Help 2382961](https://support.google.com/google-ads/answer/2382961)).
- Data-driven attribution is default; click-through window default 30 days (1–30, 60, 90); trades/clinics 30 days, B2B or high-ticket up to 90 **[Google]** ([Help 3123169](https://support.google.com/google-ads/answer/3123169)).
- Test every conversion with Tag Assistant before launch.
