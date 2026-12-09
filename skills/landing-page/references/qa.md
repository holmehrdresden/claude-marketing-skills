# Acceptance checklist (run before delivering)

Automated: `python3 scripts/qa.py dist [--kleinunternehmer]` must exit 0. Then look at `shoot.js` screenshots. Then this list.

## First mobile screen (390×844)
- [ ] H1 = the ad's sentence or service + place
- [ ] Subline says what, for whom, where, how fast
- [ ] Full-width primary CTA visible without scrolling
- [ ] One checkable proof (platform, score, count, date) or the first funnel question
- [ ] Nothing cut off, no horizontal scroll, text ≥ 17 px

## Structure
- [ ] One page per ad group / offer, one conversion goal
- [ ] No navigation; footer with Impressum, Datenschutz, Cookie-Einstellungen
- [ ] Trust bar right under the hero; process with times; objections answered; price or anchor; final CTA
- [ ] Primary CTA 3–6 times; sticky mobile bar after the hero, matching the goal
- [ ] Every section answers: is it here, is it enough, can I trust it, how long does it take

## Proof and honesty
- [ ] Nothing invented: reviews, numbers, quotes, seals, logos, people. Placeholders clearly marked and listed for the client
- [ ] Stars with platform, count and date; individual reviews with the verification note
- [ ] Numbers exact with period or footnote; no round "+" stats without source
- [ ] Prices B2C incl. VAT (Kleinunternehmer: § 19 note, never "inkl. MwSt.")
- [ ] Industry check points written down for the client (HWG, BRAO/StBerG, AGG, PAngV, BFSG, FernUSG, § 34c GewO)

## Brand and design
- [ ] Tokens from the client's measured CD (or their confirmed brand kit); accent only for actions
- [ ] Max two typefaces, self-hosted; at most one AI-tell from `design.md`
- [ ] One signature element; one decorative element deleted before delivery
- [ ] Real or realistic images of this business; no stock people, no abstract 3D
- [ ] Contrast passes (qa.py); focus visible; targets ≥ 44 px for main actions

## Copy
- [ ] qa.py shows no dash glue, no ban-list words
- [ ] Each section contains something only this business can say (swap test)
- [ ] Same form of address and CTA verb as the ad

## Form and tracking
- [ ] Questions only enable the offer or qualify; contact details last; honest "nur Interesse" option where relevant
- [ ] Labels, `type`, `autocomplete`, inputmode on every field
- [ ] Privacy note with link at the submit button; separate unticked consents for later marketing contact
- [ ] Endpoint set and a test lead arrived; thank-you state with next step + time
- [ ] UTM / gclid / fbclid captured; `lead_submit` fires once; tags only after consent

## Tech
- [ ] Built with build.py (inline CSS/JS, WebP with dimensions), total page weight noted
- [ ] No third-party requests before consent (fonts, maps, video, captcha, pixels)
- [ ] Tested in the Instagram in-app browser; AdsBot not blocked; same domain as the ad
- [ ] Lighthouse mobile: LCP ≤ 2.5 s, CLS ≤ 0.1
