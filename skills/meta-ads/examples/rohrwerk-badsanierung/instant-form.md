# Instant form: Badsanierung Anfrage v1

- **Type:** higher_intent
- **Intro headline:** Neues Bad in Dresden: Festpreis nach Vor-Ort-Termin
- **Intro:**
  - Drei kurze Fragen
  - Rückruf am selben Werktag
  - Vor-Ort-Termin kostenlos

## Questions

1. **Was soll gemacht werden?** (multiple_choice)
   - Komplettes Bad
   - Wanne gegen Dusche
   - Nur Fliesen oder Sanitärobjekte
   - Weiß ich noch nicht
2. **Wann soll es losgehen?** (multiple_choice)
   - In den nächsten 3 Monaten
   - In 3 bis 6 Monaten
   - Später
   - Ich informiere mich nur
3. **Wo liegt die Wohnung oder das Haus?** (multiple_choice)
   - Dresden
   - Bis 25 km um Dresden
   - Weiter weg  → close form

- **Contact fields:** full_name, phone_number, email
- **Autofill:** True
- **SMS verification:** if available
- **Privacy policy:** https://example.com/datenschutz

## Ending

**Danke, wir rufen Sie heute noch an**

Anfragen bis 16 Uhr rufen wir am selben Tag zurück, spätere am nächsten Morgen.

Button: call_business

## Close-form ending

**Leider außerhalb unseres Gebiets**

Wir arbeiten in Dresden und bis 25 km drumherum.

---
