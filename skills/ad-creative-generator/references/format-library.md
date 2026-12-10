# Format library: 57 ad formats that work on Instagram

Compiled from live ads shown in two public creator roundups of winning Meta ad formats. Only the mechanics are described here — never copy another brand's logo, product photo, name or copy.

Stages: **TOFU** = attention (cold), **MOFU** = consideration (knows the brand), **BOFU** = decision (warm, offer/contact).
Image = what Higgsfield should generate. Template = ready file in `assets/templates/` (every one of the 57 formats has one; previews in `examples/formats/`). Templates marked "real people only" or "real message only" ship with placeholders: swap in genuine material before an ad goes live.

**Quick pick by goal**

| Goal | Strong templates |
| --- | --- |
| Stop the scroll (TOFU) | warning, breaking-drop, coming-soon, zero-stars, text-on-texture, quiz, tier-list, playlist, handwritten-flaw, notes-app, chat-dialog, double-meaning, doodle, cartoon, recipe-howto, whiteboard-poll, listicle-faces, ugc-photo |
| Explain and compare (MOFU) | split-comparison, myth-vs-fact, lets-talk-numbers, stat-headline, venn, three-circles, problem-solution, day1-day30, demographic-callout, x-signs, search-bar, audience-question, not-for-everyone, advertorial-article, before-after, reasons-table, same-job, forum-thread, greenscreen, partner-carousel, behind-scenes |
| Close (BOFU) | fixed-price, calc-example, cost-year, deal-tag, dont-buy-this, dont-be-an-idiot, push-notification, receipt, bundle, coupon, story-wanted, wanted-offer, price-anchor, chat-feedback, testimonial-video |
| Recruiting | chat-dialog, advertorial-article, story-wanted, notes-app, behind-scenes, greenscreen, forum-thread |
| Local services | fixed-price, calc-example, cost-year, warning, push-notification, myth-vs-fact, audience-question, tap-your-goal, not-for-everyone, before-after, wanted-offer, whiteboard-poll, recipe-howto, demographic-callout |

---

## A. Native interfaces (looks like the phone, not like an ad)

1. **Notes app** · TOFU — White note card with notes-app top bar (back, undo, share, …). Bold first line as a thesis, one emoji as visual anchor, 3–4 dash bullets, last line highlighted in green with the offer/price. Works because it reads like a private thought. Services: "Before you spend money on X:" + checklist. Image: none (optional blurred desk). **Template: `notes-app.html`** · preview `examples/formats/notes-app.jpg`.
2. **Chat with photo + keyboard** · TOFU — Messaging view: a question ("I'm struggling with …"), a reply bubble with a photo of the product/result and a recommendation incl. offer, keyboard visible at the bottom. Works because it's a friend's recommendation. Image: photo for the bubble. **Template: `chat-dialog.html`** · preview `examples/formats/chat-dialog.jpg`.
3. **Chat feedback (long-press menu)** · MOFU/BOFU — A customer's message full of praise, opened with the long-press menu (reply, forward, copy …) and the emoji reaction bar. **Only with a real message and permission.** **Template: `chat-feedback.html`** · preview `examples/formats/chat-feedback.jpg`.
4. **Forum / Reddit thread** · MOFU — Phone screenshot of a thread where several comments recommend the product. Local variants: forum, Google reviews, Facebook group. Only quote real posts. **Template: `forum-thread.html`** · preview `examples/formats/forum-thread.jpg`.
5. **Email screenshot** · TOFU — Screenshot of a newsletter/product grid with a self-ironic caption above it. Services: screenshot of a monthly report or booking confirmation with a funny caption. **Template: `email-screenshot.html`** · preview `examples/formats/email-screenshot.jpg`.
6. **Push notification** · BOFU — Lock screen (time, real place in the background) with a single notification = the offer incl. deadline. Image: phone with empty lock screen. **Template: `push-notification.html`** · preview `examples/formats/push-notification.jpg`.
7. **Search bar** · MOFU — Coloured background, a search field with the audience's real query ("healthy alternative to 4 cups of coffee"), three benefits with icons, hand holding the product, URL. Services: "why does my website get no inquiries" → 3 reasons. No search-engine logo. **Template: `search-bar.html`** · preview `examples/formats/search-bar.jpg`.
8. **Playlist** · TOFU — Streaming-app look in brand colours, playlist "my [brand] order", track list = products/services. No streaming logo. **Template: `playlist.html`** · preview `examples/formats/playlist.jpg`.
9. **Greenscreen** · TOFU/MOFU — Person in front of a big screenshot (profile, article, review) pointing at it. Only with real people of the brand. **Template: `greenscreen.html`** · preview `examples/formats/greenscreen.jpg`.
10. **Story "WANTED"** · TOFU→BOFU — Instagram gradient (orange → pink → purple), "WANTED:" huge in white, centred copy "We're looking for 300 … who want to try … for just X", "Tap below ↓". Number and offer must be true. **Template: `story-wanted.html`** · preview `examples/formats/story-wanted.jpg`.

## B. Warning, news, provocation (pattern interrupt)

11. **Warning** · TOFU — Magenta/red gradient, white warning triangle, "WARNING:" huge, centred sentence "Side effects may include: [positive effects]", product at the bottom. **Template: `warning.html`** · preview `examples/formats/warning.jpg`.
12. **Honest side effect (handwritten)** · MOFU — White, handwriting: "I hate how this tastes ↓ [product] but I cleared my inbox before noon". An honest flaw + a strong benefit. **Template: `handwritten-flaw.html`** · preview `examples/formats/handwritten-flaw.jpg`.
13. **Censored / coming soon** · TOFU — Blurred product on a soft gradient, crossed-out eye icon, "COMING SOON", teaser line, "STAY TUNED" pill. Variant: one word blacked out ("Your ad account belongs to ██████."). **Template: `coming-soon.html`** · preview `examples/formats/coming-soon.jpg`.
14. **"Don't be an idiot"** · BOFU — Brand small on top, serif "Don't Be An" + huge red "IDIOT.", "don't pay full price!", black pill button, product with speech tags "buy 3 / 2 free". Only with a real offer; tone it down for serious industries. **Template: `dont-be-an-idiot.html`** · preview `examples/formats/dont-be-an-idiot.jpg`.
15. **Double meaning** · TOFU — Grey, huge headline with ellipsis ("SIZE MATTERS…"), subline "but not how you think!", product flat lay, short paragraph. **Template: `double-meaning.html`** · preview `examples/formats/double-meaning.jpg`.
16. **Don't buy this** · BOFU — Navy, condensed bold caps "DON'T BUY THIS", "if you …", struck-through price + new price, product, feature icons, button. **Template: `dont-buy-this.html`** · preview `examples/formats/dont-buy-this.jpg`.
17. **Not for everyone** · MOFU/BOFU — Light blue, serif caps "THIS ISN'T FOR EVERYONE", product in hand, "IT'S FOR THE:" + list of who it's for. **Template: `not-for-everyone.html`** · preview `examples/formats/not-for-everyone.jpg`.
18. **Breaking / drop / low stock** · BOFU — Red megaphone badge "BREAKING:" + "nearly gone", product photo, "ORDER NOW" — or product with zoom circle, red "BREAKING NEWS" tag, condensed caps "THE MOST WANTED … JUST DROPPED — ONLY $40". Only with real news / real scarcity. **Template: `breaking-drop.html`** · preview `examples/formats/breaking-drop.jpg`.
19. **News article** · TOFU/MOFU — Article screenshot, red "BREAKING NEWS" tag, serif headline with a fact, reportage photo, small body text. Never imitate a real newspaper. **Template: `advertorial-article.html`** · preview `examples/formats/advertorial-article.jpg`.
20. **Zero stars** · TOFU — Photo of a poster: "Zero stars. ☆☆☆☆☆ Would not recommend. — [the villain]". Services: "— your competition". **Template: `zero-stars.html`** · preview `examples/formats/zero-stars.jpg`.

## C. Comparison & proof (MOFU core)

21. **Split comparison (meme)** · MOFU — Two columns with images (sad vs happy state), black labels "Before:" / "After:", red ✗ list vs green ✓ list, one benefit huge in green. Images: dull vs bright photo. **Template: `split-comparison.html`** · preview `examples/formats/split-comparison.jpg`.
22. **Before/after photo** · MOFU — Split photo, "BEFORE" red, "AFTER" green. Services: old vs new website in phone mockups. Real results only. **Template: `before-after.html`** · preview `examples/formats/before-after.jpg`.
23. **Myth vs fact** · MOFU — Photo background, purple "MYTH" card + blue "FACT" card in typewriter font, white CTA line below. **Template: `myth-vs-fact.html`** · preview `examples/formats/myth-vs-fact.jpg`.
24. **5 reasons why (table)** · MOFU — White table card over a photo, "5 REASONS WHY [brand] > [others]", rows with green checks vs red crosses, handwritten font. **Template: `reasons-table.html`** · preview `examples/formats/reasons-table.jpg`.
25. **Same job, different ingredients** · MOFU — Bold blue, "Same job. Very different ingredients.", two white cards: old (grey) vs new (highlighted). **Template: `same-job.html`** · preview `examples/formats/same-job.jpg`.
26. **Receipt / price comparison** · BOFU — "Same result. Different receipt." Two options, each with a receipt + barcode and price. **Template: `receipt.html`** · preview `examples/formats/receipt.jpg`.
27. **Let's talk numbers** · MOFU — "FACE THE FACTS", product left, three huge percentages right with one-liners. Real numbers with a source only. **Template: `lets-talk-numbers.html`** · preview `examples/formats/lets-talk-numbers.jpg`.
28. **Stat headline** · MOFU/BOFU — White, huge condensed bold: "A sick day costs $400. [Product] costs $1.99.", product, yellow button. **Template: `stat-headline.html`** · preview `examples/formats/stat-headline.jpg`.
29. **Venn (2 circles)** · MOFU — Blue gradient, "1 X THAT DOES BOTH", two circles with benefits, product in the overlap. **Template: `venn.html`** · preview `examples/formats/venn.jpg`.
30. **Daily use does X (3 circles)** · MOFU — Bright yellow, "WHAT YOUR [X] NEEDS DAILY", three circles, product in the centre. **Template: `three-circles.html`** · preview `examples/formats/three-circles.jpg`.
31. **Problem → solution** · MOFU — Serif "Goodbye, [problem]. Hello, [result].", ingredient/feature list with images, product, badge. **Template: `problem-solution.html`** · preview `examples/formats/problem-solution.jpg`.
32. **Day 1 → day 30** · MOFU — Hand-drawn curve red → green, "How to become …", first-person story below. **Template: `day1-day30.html`** · preview `examples/formats/day1-day30.jpg`.
33. **Demographic callout** · MOFU — Whiteboard chart "X drops by 50 % between 40 and 60", curve, product + "Restore …". **Template: `demographic-callout.html`** · preview `examples/formats/demographic-callout.jpg`.

## D. Interaction & play (comments, saves, taps)

34. **Tap your goal** · TOFU/MOFU — Teal, serif "Tap your goal …", 3×3 glossy round buttons with options. Services: "Tap your goal: 5 / 10 / 20 inquiries a month". **Template: `tap-your-goal.html`** · preview `examples/formats/tap-your-goal.jpg`.
35. **Quiz "Guess who I am?"** · TOFU — Sunburst background, bold headline, window card with a riddle, green answer button, question marks. **Template: `quiz.html`** · preview `examples/formats/quiz.jpg`.
36. **Tier list** · TOFU — Coloured S–F rows with options placed. Invites disagreement in the comments. **Template: `tier-list.html`** · preview `examples/formats/tier-list.jpg`.
37. **Whiteboard poll** · TOFU — Photo of a whiteboard, handwritten question, three answers with tally marks. **Template: `whiteboard-poll.html`** · preview `examples/formats/whiteboard-poll.jpg`.
38. **Audience question** · MOFU — Coral pink, light card with "?" icon, first-person question ("Fine lines at 30?"), chip with check "[cause] red flag", product photo. **Template: `audience-question.html`** · preview `examples/formats/audience-question.jpg`.

## E. Analogy, curiosity, handmade

39. **"Like X, but for Y"** · TOFU — "Like [popular app], but for [topic]" with a mascot icon, numbered steps, illustrated map — or pastel gradient, serif headline, first-person story, "Might as well try it. It's free." **Template: `x-but-for-y.html`** · preview `examples/formats/x-but-for-y.jpg`.
40. **Text on texture** · TOFU — Macro photo of the surface (skin, wood, fabric, concrete), centred "Your skin has 3 PIGMENTS", small "you probably only know one." **Template: `text-on-texture.html`** · preview `examples/formats/text-on-texture.jpg`.
41. **Doodle** · TOFU — Fully drawn in red crayon, "Our designer is on a break". Charming, handmade. **Template: `doodle.html`** · preview `examples/formats/doodle.jpg`.
42. **Cartoon** · TOFU — Real product photo with a white line-art character jumping out of it. **Template: `cartoon.html`** · preview `examples/formats/cartoon.jpg`.
43. **Recipe / how-to** · TOFU — Photo of hands making something, sticker label "How to make: …". **Template: `recipe-howto.html`** · preview `examples/formats/recipe-howto.jpg`.
44. **"X signs you …"** · MOFU — Sky blue, "5 SIGNS YOU BOUGHT THE WRONG …", product photo, numbered list. **Template: `x-signs.html`** · preview `examples/formats/x-signs.jpg`.
45. **Listicle with faces** · TOFU — Two close-ups (problem/solution), bold caps with one word highlighted in yellow: "THE ONLY 5 … THAT ACTUALLY WORK". **Template: `listicle-faces.html`** · preview `examples/formats/listicle-faces.jpg`.

## F. People, origin, trust (real people only)

46. **Native UGC photo** · TOFU — Lifestyle photo without text, looks like an organic post. **Template: `ugc-photo.html`** · preview `examples/formats/ugc-photo.jpg`.
47. **Behind the scenes / sourcing** · MOFU — Real photo from the workshop or production, "Inside our factory". **Template: `behind-scenes.html`** · preview `examples/formats/behind-scenes.jpg`.
48. **Partner carousel** · MOFU — Expert selfie, "I'm a pro … These are my TOP FIVES". **Template: `partner-carousel.html`** · preview `examples/formats/partner-carousel.jpg`.
49. **Testimonial video** · BOFU — UGC video with serif subtitle "The best purchase I've ever made …". **Template: `testimonial-video.html`** · preview `examples/formats/testimonial-video.jpg`.

## G. Offer (BOFU)

50. **Bundle** · BOFU — Dark green, "12 for $24 · Sampler pack", products fanned out, badge "Try all flavours". **Template: `bundle.html`** · preview `examples/formats/bundle.jpg`.
51. **Coupon / ticket** · BOFU — Minimal white, serif "50 % off / 50 minutes / @ 5pm", product row, torn coupon "USE CODE". **Template: `coupon.html`** · preview `examples/formats/coupon.jpg`.
52. **"WANTED" offer** · BOFU — see 10, used for warm audiences with a concrete offer. **Template: `wanted-offer.html`** · preview `examples/formats/wanted-offer.jpg`.
53. **Price anchor** · BOFU — Old way vs your way as two prices side by side, the cheaper/clearer one highlighted. Agencies and services: prefer a free call, audit, trial or fixed-price package over discounts. **Template: `price-anchor.html`** · preview `examples/formats/price-anchor.jpg`.

## H. Price and offer formats seen in German feeds (Dec 2026)

From current German ads (lead-gen platforms, agencies, trades, DIY retail, shop comparison sites). Mechanics only.

54. **Fixed-price offer card** · BOFU — Audience badge ("Für Haushalte in Dresden", "Für Handwerksbetriebe"), two-line headline (problem + promise in the accent colour), one big price in a dark box with what it buys, two checkable trust points with icons, a full-width CTA button in the image and a footnote with what the price includes. Works for services with a clear package (cleaning, inspection, first appointment, lead packages for B2B). The footnote does the legal work: total price incl. VAT, limits, "a lead is no order guarantee". Image: the company's van, workshop or tool, not a smiling stock person. **Template: `fixed-price.html`** · preview `examples/formats/fixed-price.jpg`.
55. **Calculation example ("Rechenbeispiel")** · MOFU/BOFU — Label RECHENBEISPIEL, headline with one highlighted word, 3–5 rows with amounts, a thick rule, the result huge in the accent colour, a note "example with assumed values / your fixed price after the visit" and a CTA to the free check or appointment. Takes the fear out of price, positions as honest. Rows must add up (check the arithmetic). Image: none (pure type). **Template: `calc-example.html`** · preview `examples/formats/calc-example.jpg`.
56. **"This is what X costs in 2026"** · TOFU/MOFU — Full-bleed photo of the result, two stacked black label lines "Das kostet ein / neues Bad 2026" with the year highlighted, a small white pill button "Preise ansehen ›". Price curiosity plus the current year; the ad does not answer the question, the page does (price ranges, calculator, form). Pair with primary text that lists the variants as a ✅ list. Image: result photo, portrait. **Template: `cost-year.html`** · preview `examples/formats/cost-year.jpg`.
57. **Deal price tag** · BOFU — Retail look: brand colour background, product, stacked yellow tags (deal name, price with asterisk, "solange der Vorrat reicht"), product name and size in a condensed face, footnote with VAT, shipping, validity, base price (PAngV). For shops and local retail with a real limited offer; never fake scarcity. Image: product photo or cut-out. **Template: `deal-tag.html`** · preview `examples/formats/deal-tag.jpg`.

**Segment carousel (combination, no own template):** one carousel, one card per concern or segment ("Angstpatienten", "Implantate", "Kinder"), each card built from any template above with its own headline and 2–3 benefit chips, the card headline repeated as the carousel card title. One ad covers several motives; Andromeda can show the right card first. Keep the wording about the offer ("Behandlung in Ihrem Tempo"), never about the viewer's condition.
