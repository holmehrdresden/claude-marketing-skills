# Meta Ads Setup: Rohrwerk Sanitär (fictional example)

Alles in der Reihenfolge, in der Ads Manager fragt. Werte mit Kopier-Knopf 1:1 übernehmen, Hinweise in Grau erklären die Einstellung.

_Bezeichnungen wie im englischen Ads Manager, deutsche Begriffe in Klammern. Meta verschiebt Felder gelegentlich; der Wert bleibt gleich._

## Bevor Sie anfangen

- **Business Portfolio:** Rohrwerk Sanitär GmbH (Agentur mit Partnerzugriff)
- **Facebook-Seite / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden  
  _mit Portfolio und Werbekonto verbunden_
- **Tracking:** Für Sofortformulare nicht nötig. Für Website-Leads: Pixel + Conversions API Gateway  
  _Pixel nur nach Einwilligung (CMP), Conversions API mit derselben Event-ID_
- **Lead-Weiterleitung:** Zapier: Meta Lead Ads → Pipedrive, dazu WhatsApp-Nachricht an Frank und Vertretung  
  _vor dem Start mit einem Testlead prüfen_
- **Creatives:** alle Dateien aus den Anzeigen unten liegen bereit (4:5 und 9:16)

## Tracking einrichten: Formular-Leads

- **Leads ins CRM:** Zapier: Meta Lead Ads → Pipedrive, dazu WhatsApp-Nachricht an Frank und Vertretung  
  _Meta speichert Formular-Leads nur 90 Tage_
- **Testen:** `https://developers.facebook.com/tools/lead-ads-testing`  
  _Testlead erzeugen, muss im CRM ankommen, Benachrichtigung an die Person, die anruft, und Vertretung_
- **CRM-Status:** neu → erreicht → qualifiziert → Termin → Auftrag → verloren  
  _täglich pflegen; ab 2 bis 3 Stufen und täglichem Upload ist 'Conversion leads' möglich_
**Feld im CRM speichern**

```text
lead_id, created_time, campaign_name, adset_name, ad_name, Antworten, Einwilligungstext-Version
```

## UTM-Parameter und Zuordnung

**URL-Parameter (bei jeder Anzeige)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Anzeige → Tracking → URL parameters. Namen vor dem ersten Veröffentlichen festlegen, spätere Umbenennungen ändern die Werte nicht._
- **GA4-Kanal:** utm_source=meta · utm_medium=paid_social  
  _landet in GA4 als 'Paid Social'_

## Kampagne: Rohrwerk_Leads_Badsanierung_DD25km_2612

- **Campaign objective (Kampagnenziel):** Leads _(auswählen)_  
  _Bei Leads und Verkäufen nie Traffic oder Bekanntheit_
- **Setup:** Advantage+ on (Advantage+ Leads/Sales campaign) _(auswählen)_  
  _Advantage+ bleibt nur an, solange Zielgruppe, Platzierungen und Budget auf Advantage+ stehen_
- **Campaign name (Kampagnenname):** `Rohrwerk_Leads_Badsanierung_DD25km_2612`  
  _vor dem ersten Veröffentlichen festlegen, wird in den UTM-Parametern gespeichert_
- **Special ad categories (Besondere Anzeigenkategorien):** None / Keine _(auswählen)_  
  _Stellenanzeigen: Employment. Finanzierung: Credit prüfen_
- **Campaign budget (Advantage+ Kampagnenbudget):** On / An _(auswählen)_
- **Daily budget (Tagesbudget):** `50`  
  _Betrag in EUR eintragen_
- **Bid strategy (Gebotsstrategie):** Highest volume _(auswählen)_  
  _Highest volume = Höchstes Volumen_
- **A/B test:** Off / Aus

## Anzeigengruppe: Broad_AdvPlus_Leads

- **Ad set name (Name der Anzeigengruppe):** `Broad_AdvPlus_Leads`
- **Conversion location (Conversion-Ort):** Instant forms (Sofortformulare) _(auswählen)_
- **Performance goal (Leistungsziel):** Maximize number of leads _(auswählen)_
- **Facebook Page (Facebook-Seite):** Rohrwerk Sanitär Dresden _(auswählen)_
- **Dynamic creative:** Off / Aus
- **Attribution setting (Attributionseinstellung):** 7-day click, 1-day engage-through, no view-through _(auswählen)_  
  _Zahlen vor dem 3. März 2026 sind nicht vergleichbar (Klick = nur Link-Klicks)_
- **Schedule (Zeitplan):** Start nach Freigabe, kein Enddatum
- **Audience (Zielgruppe):** Advantage+ audience _(auswählen)_  
  _Meta findet die Leute über die Anzeigen_
- **Locations (Orte):** `Dresden`  
  _eingeben, Ort aus der Liste wählen; nur das echte Einzugsgebiet_
- **Radius:** `25 km`  
  _Pin anklicken → Radius_
- **Minimum age (Mindestalter):** 25 _(auswählen)_  
  _Höchstalter und Geschlecht nicht einschränken_
- **Exclude these custom audiences (Ausschließen):** `Bestandskunden (CRM-Upload, mit Rechtsgrundlage)`
- **Languages (Sprachen):** – leer lassen –
- **Audience suggestions (Vorschläge):** – leer lassen –
- **Placements (Platzierungen):** Advantage+ placements _(auswählen)_

## Anzeige 1: 916_Problem-Wanne_Inhaber_Baujahr_v1

_problem · owner · video_9x16_

- **Ad name (Anzeigenname):** `916_Problem-Wanne_Inhaber_Baujahr_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Single image or video → Video 9:16 (Reels/Stories) + 4:5 (Feed)
- **Dateien:** creatives/problem-wanne-916.mp4  
  _hochladen, für jede Platzierung den passenden Zuschnitt wählen_
**Primary text (Primärer Text) Option 1**

```text
Die Wanne steht seit Jahren nur rum? Wir bauen daraus eine bodengleiche Dusche. In Dresden meist in 3 Wochen fertig, zum Festpreis nach dem Vor-Ort-Termin.
```
**Primary text (Primärer Text) Option 2**

```text
Bad von 1995, Fliesen in Beige, Wanne ungenutzt: Das ist der häufigste Fall, den wir sehen. Drei Fragen beantworten, wir rufen noch am selben Tag zurück.
```
- **Headline (Überschrift) Option 1:** `Bad neu in 3 Wochen`
- **Headline (Überschrift) Option 2:** `Festpreis nach Vor-Ort-Termin`
- **Description (Beschreibung):** `Meisterbetrieb seit 1998`
- **Call to action:** Angebot einholen _(auswählen)_
- **Instant form (Sofortformular):** Badsanierung Anfrage v1 _(auswählen)_  
  _beim ersten Ad neu anlegen (siehe unten), danach auswählen_
- **Website URL:** `https://example.com/badsanierung`  
  _bei Sofortformularen: Link auf dem Abschluss-Bildschirm_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_
- **Drehplan:** 0-2 s: Inhaber steht in einem alten Bad, klopft auf die Wanne: 'Die nutzt hier seit Jahren keiner mehr.' Dann: was wir rausnehmen, was reinkommt, wie lange es dauert (3 Wochen). CTA: Formular, Rückruf am selben Tag.

## Anzeige 2: 916_Problem-Wanne_Inhaber_Dusche_v2

_problem · owner · video_9x16 · Variante von 916_Problem-Wanne_Inhaber_Baujahr_v1_

- **Ad name (Anzeigenname):** `916_Problem-Wanne_Inhaber_Dusche_v2`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Single image or video → Video 9:16 (Reels/Stories) + 4:5 (Feed)
- **Dateien:** creatives/problem-wanne-916-hook2.mp4  
  _hochladen, für jede Platzierung den passenden Zuschnitt wählen_
**Primary text (Primärer Text) Option 1**

```text
Einsteigen statt drübersteigen: Aus der alten Wanne wird eine bodengleiche Dusche. Festpreis nach dem Termin bei Ihnen, Umbau meist in 3 Wochen.
```
- **Headline (Überschrift) Option 1:** `Wanne raus, Dusche rein`
- **Description (Beschreibung):** `Rückruf am selben Tag`
- **Call to action:** Angebot einholen _(auswählen)_
- **Instant form (Sofortformular):** Badsanierung Anfrage v1 _(auswählen)_  
  _beim ersten Ad neu anlegen (siehe unten), danach auswählen_
- **Website URL:** `https://example.com/badsanierung`  
  _bei Sofortformularen: Link auf dem Abschluss-Bildschirm_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_

## Anzeige 3: 45car_Outcome-Vorher-Nachher_Arbeit_Striesen_v1

_outcome · work · carousel_4x5_

- **Ad name (Anzeigenname):** `45car_Outcome-Vorher-Nachher_Arbeit_Striesen_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Carousel → 2–10 cards 4:5
- **Dateien:** creatives/vorher-nachher-striesen.jpg, (+3 more project photos)  
  _hochladen, für jede Platzierung den passenden Zuschnitt wählen_
**Primary text (Primärer Text) Option 1**

```text
Bad in Striesen, 6 m², vorher Wanne und Fliesen von 1992. Nach 17 Arbeitstagen: bodengleiche Dusche, großformatige Fliesen, Waschtisch mit Unterschrank. Wischen Sie durch.
```
**Primary text (Primärer Text) Option 2**

```text
17 Arbeitstage, ein Ansprechpartner, ein Festpreis. So sah das Bad in Striesen vorher aus und so jetzt.
```
- **Headline (Überschrift) Option 1:** `17 Arbeitstage bis zum neuen Bad`
- **Headline (Überschrift) Option 2:** `Vorher, nachher: Striesen`
- **Description (Beschreibung):** `Festpreis nach Termin`
- **Call to action:** Angebot einholen _(auswählen)_
- **Instant form (Sofortformular):** Badsanierung Anfrage v1 _(auswählen)_  
  _beim ersten Ad neu anlegen (siehe unten), danach auswählen_
- **Website URL:** `https://example.com/badsanierung`  
  _bei Sofortformularen: Link auf dem Abschluss-Bildschirm_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_

## Anzeige 4: 45img_Objection-Preis_Text_Mythos_v1

_objection · text · image_4x5_

- **Ad name (Anzeigenname):** `45img_Objection-Preis_Text_Mythos_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Single image or video → Image 4:5 (Feed) + 9:16 (Stories/Reels)
- **Dateien:** creatives/mythos-preis-45.jpg  
  _hochladen, für jede Platzierung den passenden Zuschnitt wählen_
**Primary text (Primärer Text) Option 1**

```text
Viele rechnen bei einem neuen Bad mit 40.000 €. Unsere Bäder in Dresden lagen 2026 meist zwischen 14.000 und 22.000 € inklusive Material und Montage. Den Festpreis nennen wir nach dem Termin bei Ihnen.
```
**Primary text (Primärer Text) Option 2**

```text
Was kostet ein neues Bad wirklich? Die Spanne unserer Dresdner Projekte 2026, ehrlich aufgeschlüsselt. Drei Fragen, dann rufen wir an.
```
**Primary text (Primärer Text) Option 3**

```text
Was kostet ein neues Bad in Dresden 2026? 👉 Unsere Spannen, ehrlich aufgeschlüsselt:
✅ Wanne gegen Dusche: meist 7.500 bis 10.000 €
✅ Komplettbad 6 m²: meist 14.000 bis 22.000 €
✅ Festpreis nach dem Termin bei Ihnen
📍 Dresden und 25 km drumherum
```
- **Headline (Überschrift) Option 1:** `Neues Bad: meist 14.000 bis 22.000 €`
- **Headline (Überschrift) Option 2:** `Was ein Bad wirklich kostet`
- **Description (Beschreibung):** `inkl. Material und Montage`
- **Call to action:** Mehr dazu _(auswählen)_
- **Instant form (Sofortformular):** Badsanierung Anfrage v1 _(auswählen)_  
  _beim ersten Ad neu anlegen (siehe unten), danach auswählen_
- **Website URL:** `https://example.com/badsanierung`  
  _bei Sofortformularen: Link auf dem Abschluss-Bildschirm_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_

## Anzeige 5: 45img_Offer-Termine_Text_Push_v1

_offer · text · image_4x5_

- **Ad name (Anzeigenname):** `45img_Offer-Termine_Text_Push_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Single image or video → Image 4:5 (Feed) + 9:16 (Stories/Reels)
- **Dateien:** creatives/push-termine-45.jpg  
  _hochladen, für jede Platzierung den passenden Zuschnitt wählen_
**Primary text (Primärer Text) Option 1**

```text
Für März und April haben wir noch 4 Starttermine für Badsanierungen frei. Wer jetzt anfragt, bekommt den Vor-Ort-Termin noch diese oder nächste Woche.
```
- **Headline (Überschrift) Option 1:** `Noch 4 Starttermine im Frühjahr`
- **Description (Beschreibung):** `Vor-Ort-Termin kostenlos`
- **Call to action:** Angebot einholen _(auswählen)_
- **Instant form (Sofortformular):** Badsanierung Anfrage v1 _(auswählen)_  
  _beim ersten Ad neu anlegen (siehe unten), danach auswählen_
- **Website URL:** `https://example.com/badsanierung`  
  _bei Sofortformularen: Link auf dem Abschluss-Bildschirm_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_
- **Prüfen:** Anzahl freier Starttermine wöchentlich mit dem Kunden abgleichen

## Anzeige 6: 916_Proof-Baustelle_Team_Tag3_v1

_proof · employee · video_9x16_

- **Ad name (Anzeigenname):** `916_Proof-Baustelle_Team_Tag3_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Single image or video → Video 9:16 (Reels/Stories) + 4:5 (Feed)
- **Dateien:** creatives/baustelle-tag3-916.mp4  
  _hochladen, für jede Platzierung den passenden Zuschnitt wählen_
**Primary text (Primärer Text) Option 1**

```text
Tag 3 von 17 in einem Bad in Klotzsche. Staubschutzwand, abgeklebter Flur, Tagesplan an der Tür. So arbeiten wir in bewohnten Wohnungen.
```
**Primary text (Primärer Text) Option 2**

```text
Die meisten fürchten beim Badumbau den Dreck mehr als die Kosten. Tom zeigt, wie es bei uns an Tag 3 aussieht.
```
- **Headline (Überschrift) Option 1:** `So sieht Tag 3 aus`
- **Headline (Überschrift) Option 2:** `Umbau in bewohnter Wohnung`
- **Description (Beschreibung):** `Ein Ansprechpartner`
- **Call to action:** Angebot einholen _(auswählen)_
- **Instant form (Sofortformular):** Badsanierung Anfrage v1 _(auswählen)_  
  _beim ersten Ad neu anlegen (siehe unten), danach auswählen_
- **Website URL:** `https://example.com/badsanierung`  
  _bei Sofortformularen: Link auf dem Abschluss-Bildschirm_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_
- **Drehplan:** Handyvideo von Geselle Tom: Staubschutzwand, abgeklebter Flur, Tagesplan an der Tür. 'Tag 3 von 17. Morgen kommen die Fliesen.' Untertitel, keine Musik.
- **Einwilligung:** schriftliche Einwilligung von Tom und dem Kunden liegt vor

## Sofortformular (Instant Form): Badsanierung Anfrage v1

- **Form name (Formularname):** `Badsanierung Anfrage v1`
- **Form type (Formulartyp):** Higher intent (Höhere Kaufabsicht) _(auswählen)_
- **Intro: Headline:** `Neues Bad in Dresden: Festpreis nach Vor-Ort-Termin`
**Intro: Description (Liste)**

```text
Drei kurze Fragen
Rückruf am selben Werktag
Vor-Ort-Termin kostenlos
```
- **Frage 1 (Multiple choice):** `Was soll gemacht werden?`
- **Antworten:** `Komplettes Bad`
- **Antworten:** `Wanne gegen Dusche`
- **Antworten:** `Nur Fliesen oder Sanitärobjekte`
- **Antworten:** `Weiß ich noch nicht`
- **Frage 2 (Multiple choice):** `Wann soll es losgehen?`
- **Antworten:** `In den nächsten 3 Monaten`
- **Antworten:** `In 3 bis 6 Monaten`
- **Antworten:** `Später`
- **Antworten:** `Ich informiere mich nur`
- **Frage 3 (Multiple choice):** `Wo liegt die Wohnung oder das Haus?`
- **Antworten:** `Dresden`
- **Antworten:** `Bis 25 km um Dresden`
- **Antworten:** `Weiter weg`  
  _→ Formular schließen, kein Lead_
- **Contact information (Kontaktdaten):** Full name, Phone number, Email
- **Autofill (Vorausfüllen):** an
- **SMS verification:** an, falls im Konto verfügbar  
  _falls im Konto verfügbar_
- **Privacy policy URL (Datenschutzerklärung):** `https://example.com/datenschutz`
- **Ending: Headline:** `Danke, wir rufen Sie heute noch an`
**Ending: Description**

```text
Anfragen bis 16 Uhr rufen wir am selben Tag zurück, spätere am nächsten Morgen.
```
- **Ending: Button:** Call business (Unternehmen anrufen)
- **Close-form ending: Headline:** `Leider außerhalb unseres Gebiets`
- **Close-form ending: Description:** `Wir arbeiten in Dresden und bis 25 km drumherum.`

## Vor dem Veröffentlichen

- **Status:** Alles pausiert anlegen, erst nach Freigabe aktivieren
- **Advantage+ creative:** Bei jeder Anzeige prüfen: Text, Musik, Hintergrund, Animation aus
- **Testlead:** Formular einmal selbst ausfüllen, Lead kommt im CRM an, Benachrichtigung kommt an
- **Rechtliches:** Texte gegen legal-de.md geprüft (persönliche Merkmale, AGG, HWG, UWG, Preise)
- **Erste 72 Stunden:** Nichts ändern. Jeden Lead am selben Tag anrufen
