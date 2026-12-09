# Landing page copy that sounds like the business, not like a model

AI text is recognised by **sentence patterns**, not single words. Pangram counted per 10,000 words (human vs AI): em dashes 2 vs 17, triads 5 vs 19, "not just X but Y" 1 vs 3, bullet lists 3 vs 28 **[Study]**. For German, t3n names "nicht nur, sondern auch", Gedankenstriche, "Es ist nicht X, es ist Y", "mehr als ein X, es ist ein Y" (about 100× more frequent in Claude Opus 5.5 than in human text), explaining why something matters (also ~100×), "zuverlässig" (~23×) **[Study, journalistic]**. Labs remove known patterns and new ones appear with each model, so a ban list alone is not enough. **Precision is the real fix.**

## Write from material, not from adjectives

Before writing, collect from the client (or mark as TBD and ask):
- the customer's own words for the problem (reviews, emails, call notes: "Heizung macht Geräusche", not "Heizungsoptimierung")
- numbers with unit and period (response time, years, team size, jobs per year, review count + date)
- places (districts, towns in the service area), names (who answers the phone)
- real prices or price ranges, real process with durations
- what makes them different that a competitor can't say

Every section must contain at least one thing only this business can say. Swap test: if a competitor's name fits, rewrite.

## Rules

1. Plain language (grade 5–7). Short sentences, active verbs, everyday words; explain trade terms in a few words.
2. H1 = the ad's sentence (Meta) or service + place (Search). Subline: what, for whom, where, how fast.
3. Buttons say action + result. Micro-copy under buttons removes a real risk, only if true.
4. Proof replaces adjectives: "erstklassig" → "4,9 aus 230 Google-Bewertungen"; "schnell" → "meist in 45 Minuten".
5. Form of address consistent (Sie or du) from ad to thank-you page.
6. FAQ answers the real objections in one or two sentences, starting with yes/no where possible.
7. No hedging ("kann helfen", "unter Umständen"), no superlatives without proof, no guarantees you can't keep (and none at all for lawyers, tax advisors, health).

## Ban list (DE + EN)

Never: dashes (—, –) as sentence glue · "nicht nur … sondern auch" · "mehr als nur" · "Es ist nicht X, es ist Y" · more than one triad per page · emojis and arrows as decoration.

Avoid: nahtlos, maßgeschneidert, ganzheitlich, innovativ, zuverlässig, "Entdecken Sie", "auf das nächste Level", "eine neue Dimension", "Ihr Partner für …", "In der heutigen (schnelllebigen) Welt", "Rundum-sorglos", "aus einer Hand", "spielend leicht", "Wir freuen uns auf Ihre Anfrage" · unlock, elevate, seamless, tailored, leverage, delve, game-changer, revolutionary, holistic, empower, "look no further".

`scripts/qa.py` flags these.

## Procedure (after the first draft)

1. Strike every banned word and pattern.
2. Replace each adjective with a fact from the material list, or delete the sentence.
3. Add one concrete detail per section (place, number, name, duration).
4. Cut 20 %.
5. Read the hero aloud: would the owner say it like that on the phone?

## Before / after

| Before | After |
|---|---|
| Ihr zuverlässiger Partner für Sanitär – schnell, kompetent und maßgeschneidert. | Rohrbruch? In 45 Minuten sind wir da. Den Festpreis hören Sie vorher am Telefon. |
| Entdecken Sie ganzheitliche Physiotherapie, die nicht nur lindert, sondern auch stärkt. | Rückenschmerzen? Bewegung hilft meist mehr als Schonung. Termine noch diese Woche, auch abends. |
| Werde Teil unseres innovativen Teams und bring deine Karriere aufs nächste Level! | Freitag hast du frei. Bei vollem Gehalt. 3.400 bis 4.100 € brutto, 36 Stunden, Mo bis Do. |
| Kontaktieren Sie uns noch heute – wir freuen uns auf Ihre Anfrage! | Rufen Sie an. Ein Monteur geht ran, kein Callcenter. |
