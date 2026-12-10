# Meta Ads Setup: Rohrwerk Sanitär (fictional example, leads via landing page)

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

## Tracking einrichten: Pixel + Conversions API

- **1 · Dataset (Datensatz):** `Rohrwerk Website`  
  _Events Manager → Datenquellen verbinden → Web → Name eintragen. Mit dem Werbekonto verbinden._
- **2 · Domain verifizieren:** `example.com`  
  _Business-Einstellungen → Brand Safety → Domains → Domain hinzufügen, per DNS-TXT-Eintrag bestätigen_
- **3 · Einbau:** Eigene/statische Seite (z. B. vom landing-page-Skill): Pixel über Google Tag Manager mit CMP-Auslöser, Conversions API über Conversions API Gateway oder Stape (server-side GTM).
- **4 · Einwilligung zuerst (vor dem Basiscode):** `fbq('consent', 'revoke');`  
  _Meta in der CMP als Anbieter eintragen. Ohne Einwilligung lädt nichts (§ 25 TDDDG)._
- **Nach Einwilligung:** `fbq('consent', 'grant');`  
  _im CMP-Callback bzw. als GTM-Tag mit Einwilligungs-Auslöser_
- **5 · Basiscode-ID:** `fbq('init', 'DATASET_ID'); fbq('track', 'PageView');`  
  _DATASET_ID aus Events Manager einsetzen_
- **6 · Event 'Lead' auf Danke-Zustand nach dem Absenden (/badsanierung#danke):** `fbq('track', 'Lead', {}, {eventID: EVENT_ID});`  
  _feuert erst beim echten Absenden bzw. Kauf, nicht beim Button-Klick. EVENT_ID ist pro Absendung eindeutig und geht identisch an die Conversions API._
- **7 · Conversions API:** Conversions API Gateway (Events Manager → Einstellungen) oder Stape (server-side GTM)  
  _gleicher Event-Name 'Lead' und gleiche event_id; gehashte E-Mail/Telefon, fbp/fbc mitsenden. Nur mit Einwilligung._
- **8 · Test:** Events Manager → Test events → Testcode → Formular absenden  
  _Browser- und Server-Event sichtbar, Status 'Dedupliziert'_
- **9 · Datensatz-Kategorie prüfen:** Events Manager → Datensatz → Einstellungen  
  _Gesundheit/Finanzen = 'Core Setup': keine URL-Conversions ('/danke'), nur Standard-Events_

## UTM-Parameter und Zuordnung

**URL-Parameter (bei jeder Anzeige)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Anzeige → Tracking → URL parameters. Namen vor dem ersten Veröffentlichen festlegen, spätere Umbenennungen ändern die Werte nicht._
- **GA4-Kanal:** utm_source=meta · utm_medium=paid_social  
  _landet in GA4 als 'Paid Social'_
**Landingpage: versteckte Felder**

```text
utm_source, utm_medium, utm_campaign, utm_term, utm_content, fbclid, event_id, fbp, fbc
```  
  _beim Absenden ins CRM mitgeben (der landing-page-Skill macht das automatisch). So sieht man pro Anzeige, welche Leads Kunden werden._
- **Cookie fbc/fbp:** _fbc aus fbclid, _fbp vom Pixel  
  _an die Conversions API mitsenden, verbessert die Zuordnung_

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
- **Conversion location (Conversion-Ort):** Website _(auswählen)_
- **Performance goal (Leistungsziel):** Maximize number of leads _(auswählen)_
- **Facebook Page (Facebook-Seite):** Rohrwerk Sanitär Dresden _(auswählen)_
- **Dataset (Datensatz):** Rohrwerk Website _(auswählen)_
- **Conversion event (Conversion-Ereignis):** Lead _(auswählen)_  
  _Standard-Event, keine URL-basierte Custom Conversion_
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
- **Destination (Ziel):** Website _(auswählen)_
- **Website URL:** `https://example.com/badsanierung`  
  _Landingpage dieser Anzeige_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Tracking: Website events:** Rohrwerk Website _(auswählen)_  
  _Haken bei Website-Events, Datensatz wählen_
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
- **Destination (Ziel):** Website _(auswählen)_
- **Website URL:** `https://example.com/badsanierung`  
  _Landingpage dieser Anzeige_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Tracking: Website events:** Rohrwerk Website _(auswählen)_  
  _Haken bei Website-Events, Datensatz wählen_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_

## Anzeige 3: 45car_Outcome-Vorher-Nachher_Arbeit_Striesen_v1

_outcome · work · carousel_4x5_

- **Ad name (Anzeigenname):** `45car_Outcome-Vorher-Nachher_Arbeit_Striesen_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Carousel → 2–10 cards 4:5
- **Dateien:** ../rohrwerk-badsanierung/creatives/striesen-01.jpg, ../rohrwerk-badsanierung/creatives/striesen-02.jpg, ../rohrwerk-badsanierung/creatives/striesen-03.jpg, ../rohrwerk-badsanierung/creatives/striesen-04.jpg  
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
- **Destination (Ziel):** Website _(auswählen)_
- **Website URL:** `https://example.com/badsanierung`  
  _Landingpage dieser Anzeige_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Tracking: Website events:** Rohrwerk Website _(auswählen)_  
  _Haken bei Website-Events, Datensatz wählen_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_

## Anzeige 4: 45img_Objection-Preis_Text_Mythos_v1

_objection · text · image_4x5_

- **Ad name (Anzeigenname):** `45img_Objection-Preis_Text_Mythos_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Single image or video → Image 4:5 (Feed) + 9:16 (Stories/Reels)
- **Dateien:** creatives/mythos-preis-45.png  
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
- **Destination (Ziel):** Website _(auswählen)_
- **Website URL:** `https://example.com/badsanierung`  
  _Landingpage dieser Anzeige_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Tracking: Website events:** Rohrwerk Website _(auswählen)_  
  _Haken bei Website-Events, Datensatz wählen_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_

## Anzeige 5: 45img_Offer-Termine_Text_Push_v1

_offer · text · image_4x5_

- **Ad name (Anzeigenname):** `45img_Offer-Termine_Text_Push_v1`
- **Identity: Facebook Page / Instagram:** Rohrwerk Sanitär Dresden / @rohrwerk.dresden
- **Ad setup (Anzeigeneinrichtung):** Create ad → Single image or video → Image 4:5 (Feed) + 9:16 (Stories/Reels)
- **Dateien:** creatives/push-termine-45.png  
  _hochladen, für jede Platzierung den passenden Zuschnitt wählen_
**Primary text (Primärer Text) Option 1**

```text
Für März und April haben wir noch 4 Starttermine für Badsanierungen frei. Wer jetzt anfragt, bekommt den Vor-Ort-Termin noch diese oder nächste Woche.
```
- **Headline (Überschrift) Option 1:** `Noch 4 Starttermine im Frühjahr`
- **Description (Beschreibung):** `Vor-Ort-Termin kostenlos`
- **Call to action:** Angebot einholen _(auswählen)_
- **Destination (Ziel):** Website _(auswählen)_
- **Website URL:** `https://example.com/badsanierung`  
  _Landingpage dieser Anzeige_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Tracking: Website events:** Rohrwerk Website _(auswählen)_  
  _Haken bei Website-Events, Datensatz wählen_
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
- **Destination (Ziel):** Website _(auswählen)_
- **Website URL:** `https://example.com/badsanierung`  
  _Landingpage dieser Anzeige_
**URL parameters (URL-Parameter)**

```text
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}
```  
  _Tracking → URL parameters_
- **Tracking: Website events:** Rohrwerk Website _(auswählen)_  
  _Haken bei Website-Events, Datensatz wählen_
- **Advantage+ creative → aus:** Text improvements / Text-Optimierungen · Music / Musik · Background generation / Hintergrund generieren · Image animation, 3D animation / Bildanimation  
  _nach jedem Duplizieren erneut prüfen_
- **Drehplan:** Handyvideo von Geselle Tom: Staubschutzwand, abgeklebter Flur, Tagesplan an der Tür. 'Tag 3 von 17. Morgen kommen die Fliesen.' Untertitel, keine Musik.
- **Einwilligung:** schriftliche Einwilligung von Tom und dem Kunden liegt vor

## Vor dem Veröffentlichen

- **Status:** Alles pausiert anlegen, erst nach Freigabe aktivieren
- **Advantage+ creative:** Bei jeder Anzeige prüfen: Text, Musik, Hintergrund, Animation aus
- **Testlead:** Formular einmal selbst ausfüllen, Lead kommt im CRM an, Benachrichtigung kommt an
- **Rechtliches:** Texte gegen legal-de.md geprüft (persönliche Merkmale, AGG, HWG, UWG, Preise)
- **Erste 72 Stunden:** Nichts ändern. Jeden Lead am selben Tag anrufen
