# Account setup, tracking, naming (state: December 2026)

Labels as in `structure.md`.

## 1. Accounts and ownership (before anything else)

- [ ] **Business Portfolio** (formerly Business Manager) owned by the client; agency works via **partner access**. Contract states who owns ad account, pages, landing pages. [Derived]
- [ ] Ad account in the client's portfolio, currency EUR, time zone Europe/Berlin (can't be changed later), payment method of the client, VAT ID for reverse charge if applicable.
- [ ] Facebook page and Instagram professional account connected to the portfolio and the ad account.
- [ ] Two-factor authentication for every admin.
- [ ] Dataset (Pixel) owned by the client's portfolio; domain verified (no longer needed for event configuration, still recommended for link ownership). **AEM event prioritisation no longer exists** – don't sell it as setup work. [Meta via Practice]
- [ ] Impressum reachable from page, Instagram profile and every landing page (§ 5 DDG).

## 2. Pixel + Conversions API

- Run **Pixel and Conversions API in parallel**, sending the same event with the **same `event_id` and event name** (deduplication window 48 h). [Meta via Vendor]
- Options by system: partner integration (Shopify, WordPress/WooCommerce, Wix), Meta's free one-click CAPI, **Conversions API Gateway**, server-side GTM (e.g. Stape), direct API. [Practice; Vendor]
- Events: standard events only (`Lead`, `Schedule`, `Contact`, `SubmitApplication`, `CompleteRegistration`, `Purchase`, `AddToCart`, `InitiateCheckout`). `Lead` fires on the **real submit** (thank-you state), not on the button click. [Derived]
- Send customer information parameters (hashed email/phone, fbp/fbc) with CAPI events to raise Event Match Quality; Meta publishes no official target score. [Vendor]
- Instant forms don't need the Pixel; CRM feedback goes via CAPI for CRM (see `lead-gen.md`).

## 3. Consent in Germany

- The Pixel may load **only after marketing consent** via a CMP (§ 25 TDDDG + Art. 6(1)(a) GDPR). A note in the privacy policy does not replace consent. [Law: eRecht24, 30 Mar 2026]
- **CAPI is no loophole:** hashed emails/phones are personal data; send CAPI events with personal data only under the same consent. On refusal or withdrawal set `fbq('consent','revoke')`. [Vendor]
- Website operator and Meta are joint controllers for collection and transfer (CJEU *Fashion ID*, C-40/17). [Law]
- German courts have ordered **Meta itself** to pay damages for its business tools (LG Leipzig 4 Jul 2025, LG Lübeck 27 Nov 2025, OLG München 18 Dec 2025, OLG Thüringen 2 Mar 2026, OLG Stuttgart 29 Apr 2026). This doesn't free website operators; it raises the bar for clean consent. [Law via law firm]
- Whether Meta offers an official consent-mode-style modelling in the EEA could not be confirmed; expect missing conversions from users who decline. [Gap]
- Privacy policy must cover: Pixel, CAPI, lead ads, CRM sync, CAPI for CRM, custom audiences (if used).

## 4. Health, finance and other sensitive datasets (Core Setup)

Since January 2025 Meta assigns datasets **data source categories** with restriction tiers (health & wellness, financial services, religion, sexuality, personal hardship …). [Vendor, checked against Meta docs]
- Health datasets usually get at least **Core Setup**: URLs cut to the domain (no path, no query string, no UTMs sent to Meta), custom parameters blocked, custom events only after review. Standard events with value/currency keep flowing. URL-based audiences fill slowly or not at all.
- Consequence: the typical SMB conversion **"URL contains /danke" breaks silently** in practice accounts.
- Stricter tiers can block optimisation for Lead/Schedule entirely; one vendor reports a "second wave" hitting medical practices' lead events in early 2026 (unconfirmed). [Vendor]

**Checklist for practices and finance:** Events Manager → dataset → Settings → check category · use standard events, no URL custom conversions · no disease terms in event names, parameters or URLs · if lead events are blocked: instant forms + CRM feedback. [Derived]

## 5. Naming conventions and UTMs

Fix names **before the first publish**; name macros store the name at first publish and don't change when you rename later. [Meta]

```
Campaign:  {Client}_{Goal}_{Offer}_{Region}_{YYMM}        Rohrwerk_Leads_Notdienst_DD25km_2612
Ad set:    {Audience}_{Placement}_{Optimisation}           Broad_AdvPlus_Leads
Ad:        {Format}_{Pillar}-{Concept}_{Sender}_{Hook}_{V} 916_Problem-Sonntag_Inhaber_Wasser_v1
```

URL parameters (put into "URL parameters" at ad level):

```
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```

Other macros: `{{adset.id}}`, `{{ad.id}}`, `{{placement}}`, `{{site_source_name}}`. Under Core Setup, query parameters are stripped from data sent to Meta, but GA4/CRM still see them. [Meta; Vendor]

## 6. Lead routing (instant forms)

- Native CRM integration or Zapier/Make → CRM/sheet, test with Meta's **Lead Ads Testing Tool** before launch.
- Fields to store: lead_id, created_time, campaign/ad set/ad name, form answers, consent text version, status (new → reached → qualified → appointment → customer/lost).
- Notification to the person who calls back (email/Slack/WhatsApp Business), plus a deputy.

## 7. Pre-launch checklist (summary)

- [ ] Ownership and access (section 1)
- [ ] CMP with Meta as a vendor; Pixel blocked until consent; CAPI respects consent
- [ ] Dataset category checked; standard events; Lead fires on real submit; deduplication via `event_id`
- [ ] Test events visible in Events Manager (Test events tab)
- [ ] Instant form tested, leads arrive in CRM, notification works
- [ ] Naming fixed, UTMs set
- [ ] Special ad category set where needed
- [ ] Advantage+ creative enhancements reviewed per ad
- [ ] Account-level placement controls / 5 % box reviewed
- [ ] Legal check (`legal-de.md`) done
- [ ] Campaign created **paused**; the user enables it
