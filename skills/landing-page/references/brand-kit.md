# Brand kit: taking over the client's corporate design

The page must look like the client made it. Outside the tokens below, the skill decides nothing on its own.

## 1. Measure, don't guess

```bash
node scripts/extract_brand.js https://client.de ./job/brand
```
Renders the live site (Playwright), rejects the cookie banner, reads computed styles: CSS variables, loaded fonts, H1/H2/body/button/input styles, background colours weighted by painted area, text colours by frequency, CTA colours, logo. Writes `brand-raw.json`, a `brand.css` draft and a screenshot. Same approach as the open-source tool dembrandt **[Practice]**.

If the shell cannot reach the site, ask the user for: logo (SVG/PNG), 2–6 brand colours, font names, a screenshot of their site, or a brand guide PDF.

## 2. Assign roles (4–6 colours, 2 font roles, 2 radii)

| Token | Role | How to choose |
|---|---|---|
| `--bg`, `--bg-2` | page and alternate section background | largest painted areas, usually white/off-white + one tint |
| `--ink`, `--ink-2` | text, secondary text | most frequent text colours |
| `--dark`, `--on-dark`, `--on-dark-2` | dark band (final CTA, footer) | darkest brand colour; text checked for contrast |
| `--accent`, `--accent-ink`, `--accent-hover` | **actions only** (buttons, focus, progress) | most frequent CTA background |
| `--accent-text` | accent used as text on light | accent darkened until 4.5:1 |
| `--accent-soft` | selected option background | accent at ~10 % on white |
| `--line` | borders | light neutral |
| `--font-head`, `--font-body`, `--head-weight`, `--head-track`, `--head-case` | type | from H1 and body |
| `--r`, `--r-s`, `--r-btn` | card radius, small radius, button radius | from buttons/cards; max two radii plus pill |

Contrast (WCAG 2.2 AA): text 4.5:1 (large text 3:1), controls and focus 3:1. If a client colour fails, change its **lightness, not its hue**. `qa.py` checks the token pairs.

Fonts: self-host with `scripts/fonts.sh` (`@fontsource` packages, woff2 on the client's domain). Loading Google Fonts from Google cost 100 € damages plus cease-and-desist (LG München I, 3 O 17493/20). If the client's font is commercial and not available, pick the closest open font and say so.

Voice: from the site texts take vocabulary, form of address (du/Sie), sentence length, words they avoid.

## 3. Weak or missing CD

No reliable source on how to upgrade a dated CD (e.g. Arial only). Keep logo and colours, pick one confident open typeface that fits the trade, use real photography, and stay restrained. Say what you decided and why.

## brand-kit.json (shared with ad-creative-generator)

```json
{
  "name": "Rohrwerk Sanitär",
  "website": "https://example.com",
  "logo": "assets/logo.svg",
  "colors": {"bg": "#ffffff", "bg2": "#F2F0EB", "ink": "#10222F", "ink2": "#55626C", "dark": "#10222F", "accent": "#FF7A21", "accentInk": "#10222F"},
  "fonts": {"head": "Archivo", "headWeight": 800, "body": "Inter"},
  "radius": {"card": 14, "small": 10, "button": 10},
  "voice": {"address": "Sie", "tone": "direkt, ruhig, konkret", "avoid": ["Spezialist", "Rundum-sorglos"]},
  "proof": {"reviews": {"platform": "Google", "score": 4.9, "count": 230, "asOf": "2026-12-01"}, "since": 1998, "team": 12},
  "contact": {"phone": "+49 351 0000000", "whatsapp": null, "area": "Dresden + 25 km"}
}
```
If the file exists, read it first and only fill gaps. At the end of a build, write or update it, so the next ad or page uses the same values.

## Signature element

One element that is clearly this brand and nobody else (Rohrwerk: the orange square from the van livery; Voltwerk: yellow lightning + condensed caps; Corelab: the myth/fact cards from the ads). One bold choice, the rest restrained.
