#!/usr/bin/env python3
"""Build the Meta Ads setup document from meta-plan.json.

Usage: python3 build_setup.py meta-plan.json out/

Writes ONE document in Ads Manager click order, in two renderings of the same content:
  meta-ads-setup.html   self-contained page, every value has a copy button (deliver this)
  meta-ads-setup.md     same content as Markdown (for a doc, Notion, email)

Order: before you start → campaign (name + every setting) → ad set (name + every
setting) → ad 1, 2, 3 … (name + every setting, texts, form) → instant form → checks
before publishing. Values are written exactly as they are typed or picked in Ads Manager,
so the user can copy them one by one. meta-plan.json stays the working file for
check_plan.py; the user never needs to open it.
"""
import html, json, os, sys

L = {
    "de": {
        "title": "Meta Ads Setup", "before": "Bevor Sie anfangen", "campaign": "Kampagne",
        "adset": "Anzeigengruppe", "ad": "Anzeige", "form": "Sofortformular (Instant Form)",
        "final": "Vor dem Veröffentlichen", "copy": "Kopieren", "copied": "Kopiert",
        "where": "Ads Manager → Erstellen", "pick": "auswählen", "on": "an", "off": "aus",
        "none": "keine", "intro": "Alles in der Reihenfolge, in der Ads Manager fragt. Werte mit Kopier-Knopf 1:1 übernehmen, Hinweise in Grau erklären die Einstellung.",
        "option": "Option", "creative": "Creative", "files": "Dateien",
        "q": "Frage", "answers": "Antworten", "close": "→ Formular schließen, kein Lead",
        "labels_note": "Bezeichnungen wie im englischen Ads Manager, deutsche Begriffe in Klammern. Meta verschiebt Felder gelegentlich; der Wert bleibt gleich.",
    },
    "en": {
        "title": "Meta Ads setup", "before": "Before you start", "campaign": "Campaign",
        "adset": "Ad set", "ad": "Ad", "form": "Instant form", "final": "Before publishing",
        "copy": "Copy", "copied": "Copied", "where": "Ads Manager → Create", "pick": "select",
        "on": "on", "off": "off", "none": "none",
        "intro": "Everything in the order Ads Manager asks for it. Copy values 1:1; grey notes explain the setting.",
        "option": "Option", "creative": "Creative", "files": "Files", "q": "Question",
        "answers": "Answers", "close": "→ close form, no lead",
        "labels_note": "Labels as in Ads Manager. Meta moves fields from time to time; the value stays the same.",
    },
}

ENH = {
    "text_improvements": "Text improvements / Text-Optimierungen",
    "music": "Music / Musik",
    "background_generation": "Background generation / Hintergrund generieren",
    "image_animation": "Image animation, 3D animation / Bildanimation",
    "relevant_comments": "Relevant comments / Relevante Kommentare",
    "image_expansion": "Image expansion / Bild erweitern",
    "visual_touch_ups": "Visual touch-ups / Visuelle Optimierungen",
}

FORMAT = {
    "video_9x16": "Single image or video → Video 9:16 (Reels/Stories) + 4:5 (Feed)",
    "image_4x5": "Single image or video → Image 4:5 (Feed) + 9:16 (Stories/Reels)",
    "carousel_4x5": "Carousel → 2–10 cards 4:5",
    "flexible": "Flexible format",
}

CONV = {
    "profile": "Instagram profile (Profilbesuche)",
    "instant_form": "Instant forms (Sofortformulare)",
    "website": "Website",
    "website_and_instant_form": "Website and instant forms",
    "messaging": "Messaging apps (WhatsApp)",
    "calls": "Calls (Anrufe)",
}


def item(label, value, note="", copy=True, pick=False):
    return {"label": label, "value": "" if value is None else str(value), "note": note,
            "copy": copy and not pick, "pick": pick}


def pick(label, value, note=""):
    return item(label, value, note, pick=True)


CMS_HINT = {
    "shopify": "Shopify: App 'Facebook & Instagram' (Meta Sales Channel) installieren, Datenfreigabe auf 'Maximum'. Pixel und Conversions API laufen dann ohne Code, Einwilligung über Shopify Customer Privacy.",
    "woocommerce": "WooCommerce: Plugin 'Facebook for WooCommerce' oder Pixel/CAPI über Google Tag Manager + Stape.",
    "wordpress": "WordPress: Pixel über Google Tag Manager mit CMP-Auslöser, Conversions API über das offizielle Meta-Plugin, Conversions API Gateway oder Stape.",
    "wix": "Wix: Marketing-Integrationen → Facebook Pixel & CAPI, Einwilligung über das Wix-Cookie-Banner.",
    "static": "Eigene/statische Seite (z. B. vom landing-page-Skill): Pixel über Google Tag Manager mit CMP-Auslöser, Conversions API über Conversions API Gateway oder Stape (server-side GTM).",
}


def site_tracking(p, sets, objective):
    trk = p.get("tracking", {})
    ident = p.get("identity", {})
    ds = ident.get("dataset", "Firmenname Website")
    dom = trk.get("domain") or (p.get("website", "").split("//")[-1].split("/")[0])
    sales = objective.lower() == "sales"
    ev = "Purchase" if sales else (sets[0].get("conversion_event") or "Lead")
    ty = trk.get("thank_you", "/danke" if not sales else "Bestellbestätigung (Order confirmation)")
    cms = (trk.get("cms") or "static").lower()
    val = ", {value: BESTELLWERT, currency: 'EUR'}" if sales else ", {}"
    its = [
        item("1 · Dataset (Datensatz)", ds, "Events Manager → Datenquellen verbinden → Web → Name eintragen. Mit dem Werbekonto verbinden."),
        item("2 · Domain verifizieren", dom, "Business-Einstellungen → Brand Safety → Domains → Domain hinzufügen, per DNS-TXT-Eintrag bestätigen"),
        item("3 · Einbau", CMS_HINT.get(cms, CMS_HINT["static"]), copy=False),
        item("4 · Einwilligung zuerst (vor dem Basiscode)", "fbq('consent', 'revoke');",
             "Meta in der CMP als Anbieter eintragen. Ohne Einwilligung lädt nichts (§ 25 TDDDG)."),
        item("   Nach Einwilligung", "fbq('consent', 'grant');", "im CMP-Callback bzw. als GTM-Tag mit Einwilligungs-Auslöser"),
        item("5 · Basiscode-ID", "fbq('init', 'DATASET_ID'); fbq('track', 'PageView');", "DATASET_ID aus Events Manager einsetzen"),
        item(f"6 · Event '{ev}' auf {ty}",
             f"fbq('track', '{ev}'{val}, {{eventID: EVENT_ID}});",
             "feuert erst beim echten Absenden bzw. Kauf, nicht beim Button-Klick. EVENT_ID ist pro Absendung eindeutig und geht identisch an die Conversions API."),
        item("7 · Conversions API", trk.get("capi_method", "Conversions API Gateway (Events Manager → Einstellungen) oder Stape (server-side GTM)"),
             f"gleicher Event-Name '{ev}' und gleiche event_id; gehashte E-Mail/Telefon, fbp/fbc mitsenden. Nur mit Einwilligung.", copy=False),
        item("8 · Test", "Events Manager → Test events → Testcode → Formular absenden", "Browser- und Server-Event sichtbar, Status 'Dedupliziert'", copy=False),
        item("9 · Datensatz-Kategorie prüfen", "Events Manager → Datensatz → Einstellungen", "Gesundheit/Finanzen = 'Core Setup': keine URL-Conversions ('/danke'), nur Standard-Events", copy=False),
    ]
    if sales:
        its.append(item("10 · Shop-Events", "ViewContent, AddToCart, InitiateCheckout, Purchase (mit value + currency)", "Optimierung auf Wert erst ab ~30 Käufen mit mindestens 5 verschiedenen Werten in 14 Tagen", copy=False))
    return its


def utm_items(p, has_web):
    up = "utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{campaign.id}}"
    its = [
        item("URL-Parameter (bei jeder Anzeige)", up, "Anzeige → Tracking → URL parameters. Namen vor dem ersten Veröffentlichen festlegen, spätere Umbenennungen ändern die Werte nicht."),
        item("GA4-Kanal", "utm_source=meta · utm_medium=paid_social", "landet in GA4 als 'Paid Social'", copy=False),
    ]
    if has_web:
        its += [
            item("Landingpage: versteckte Felder", "utm_source, utm_medium, utm_campaign, utm_term, utm_content, fbclid, event_id, fbp, fbc",
                 "beim Absenden ins CRM mitgeben (der landing-page-Skill macht das automatisch). So sieht man pro Anzeige, welche Leads Kunden werden."),
            item("Cookie fbc/fbp", "_fbc aus fbclid, _fbp vom Pixel", "an die Conversions API mitsenden, verbessert die Zuordnung", copy=False),
        ]
    return its


def form_tracking(p):
    trk = p.get("tracking", {})
    return [
        item("Leads ins CRM", trk.get("lead_routing", "native CRM-Integration, Zapier oder Make"), "Meta speichert Formular-Leads nur 90 Tage", copy=False),
        item("Testen", "https://developers.facebook.com/tools/lead-ads-testing", "Testlead erzeugen, muss im CRM ankommen, Benachrichtigung an die Person, die anruft, und Vertretung"),
        item("CRM-Status", " → ".join(trk.get("crm_stages", ["neu", "erreicht", "qualifiziert", "Termin", "Kunde", "verloren"])), "täglich pflegen; ab 2 bis 3 Stufen und täglichem Upload ist 'Conversion leads' möglich", copy=False),
        item("Feld im CRM speichern", "lead_id, created_time, campaign_name, adset_name, ad_name, Antworten, Einwilligungstext-Version"),
    ]


def msg_tracking(s):
    m = s.get("messaging", {})
    its = [
        item("WhatsApp-Nummer verbinden", m.get("number", "TBD"), "Facebook-Seite → Einstellungen → Verknüpfte Konten → WhatsApp; WhatsApp Business App oder API"),
        item("Begrüßungsnachricht", m.get("greeting", "TBD")),
    ]
    for k, q in enumerate(m.get("questions", []), 1):
        its.append(item(f"Schnellfrage {k}", q))
    its += [item("Antwortzeit", m.get("response", "innerhalb von 1 Stunde während der Öffnungszeiten"), copy=False),
            item("Leads zählen", "WhatsApp Business: Label 'Neuer Lead' / 'Termin' setzen, wöchentlich ins CRM übertragen", copy=False)]
    return its


def call_tracking(s):
    return [
        item("Telefonnummer", s.get("phone", "TBD"), "in der Anzeige: Call now → Nummer mit +49"),
        item("Erreichbarkeit", s.get("call_hours", "Anzeigen nur, wenn jemand rangeht"), "Zeitplan geht nur mit Laufzeitbudget; sonst Rufumleitung/Mailbox mit Rückrufversprechen", copy=False),
        item("Anrufe zählen", "Meta zählt nur Klicks auf 'Anrufen'. Echte Anrufe im CRM/Anrufliste mit Quelle 'Instagram/Facebook' erfassen", copy=False),
    ]


def plan_sections(p, t):
    secs = []
    sac = p.get("special_ad_category")
    ident = p.get("identity", {})
    trk = p.get("tracking", {})

    secs.append({"h": t["before"], "kind": "check", "items": [
        item("Business Portfolio", ident.get("business_portfolio", "Business Portfolio des Kunden, Agentur mit Partnerzugriff"), copy=False),
        item("Facebook-Seite / Instagram", f"{ident.get('facebook_page', 'TBD')} / {ident.get('instagram', 'TBD')}", "mit Portfolio und Werbekonto verbunden", copy=False),
        item("Tracking", trk.get("pixel_capi", ""), "Pixel nur nach Einwilligung (CMP), Conversions API mit derselben Event-ID", copy=False),
        item("Lead-Weiterleitung", trk.get("lead_routing", ""), "vor dem Start mit einem Testlead prüfen", copy=False),
        item("Creatives", "alle Dateien aus den Anzeigen unten liegen bereit (4:5 und 9:16)", copy=False),
    ]})

    all_sets = [(c, x) for c in p.get("campaigns", []) for x in c.get("ad_sets", [])]
    locs = {x.get("conversion_location") for _, x in all_sets}
    web_sets = [x for _, x in all_sets if x.get("conversion_location") in ("website", "website_and_instant_form")]
    if web_sets:
        obj = next(c.get("objective", "Leads") for c, x in all_sets if x in web_sets)
        secs.append({"h": "Tracking einrichten: Pixel + Conversions API" if obj.lower() != "sales" else "Tracking einrichten: Shop-Events", "kind": "tracking", "items": site_tracking(p, web_sets, obj)})
    if locs & {"instant_form", "website_and_instant_form"}:
        secs.append({"h": "Tracking einrichten: Formular-Leads", "kind": "tracking", "items": form_tracking(p)})
    for _, x in all_sets:
        if x.get("conversion_location") == "messaging":
            secs.append({"h": "Einrichten: WhatsApp", "kind": "tracking", "items": msg_tracking(x)})
        if x.get("conversion_location") == "calls":
            secs.append({"h": "Einrichten: Anrufe", "kind": "tracking", "items": call_tracking(x)})
    has_url = any(a.get("url") for _, x in all_sets for a in x.get("ads", []))
    if has_url:
        secs.append({"h": "UTM-Parameter und Zuordnung", "kind": "tracking", "items": utm_items(p, bool(web_sets))})

    for c in p.get("campaigns", []):
        bud = c.get("daily_budget")
        secs.append({"h": f"{t['campaign']}: {c.get('name')}", "kind": "campaign", "items": [
            pick("Campaign objective (Kampagnenziel)", c.get("objective"), "Bei Leads und Verkäufen nie Traffic oder Bekanntheit"),
            pick("Setup", "Advantage+ on (Advantage+ Leads/Sales campaign)" if c.get("advantage_plus") else "Manual", "Advantage+ bleibt nur an, solange Zielgruppe, Platzierungen und Budget auf Advantage+ stehen"),
            item("Campaign name (Kampagnenname)", c.get("name"), "vor dem ersten Veröffentlichen festlegen, wird in den UTM-Parametern gespeichert"),
            pick("Special ad categories (Besondere Anzeigenkategorien)", sac.upper() if sac else "None / Keine", "Stellenanzeigen: Employment. Finanzierung: Credit prüfen" if not sac else "schränkt Targeting automatisch ein"),
            pick("Campaign budget (Advantage+ Kampagnenbudget)", "On / An" if c.get("budget_type") == "campaign" else "Off / Aus"),
            item("Daily budget (Tagesbudget)", (f"{bud:g}".replace(".", ",") if isinstance(bud, (int, float)) else bud), "Betrag in EUR eintragen"),
            pick("Bid strategy (Gebotsstrategie)", c.get("bid_strategy"), "Highest volume = Höchstes Volumen"),
            item("A/B test", "Off / Aus", copy=False),
        ] + [item("Value rule (Wertregel)", json.dumps(v, ensure_ascii=False), "nur mit CRM-Nachweis über 4 Wochen") for v in c.get("value_rules", [])]})

        for s in c.get("ad_sets", []):
            loc = s.get("location", {})
            loc_txt = f"{loc.get('center')} + {loc.get('km')} km" if loc.get("type") == "radius" else ", ".join(loc.get("places", [])) or json.dumps(loc, ensure_ascii=False)
            ex = s.get("excluded_placements", [])
            items = [
                item("Ad set name (Name der Anzeigengruppe)", s.get("name")),
                pick("Conversion location (Conversion-Ort)", CONV.get(s.get("conversion_location"), s.get("conversion_location"))),
                pick("Performance goal (Leistungsziel)", s.get("performance_goal")),
                pick("Facebook Page (Facebook-Seite)", ident.get("facebook_page", "TBD")),
            ]
            if s.get("conversion_location") in ("website", "website_and_instant_form"):
                ev = s.get("conversion_event") or ("Purchase" if c.get("objective", "").lower() == "sales" else "Lead")
                items.append(pick("Dataset (Datensatz)", ident.get("dataset", "TBD")))
                items.append(pick("Conversion event (Conversion-Ereignis)", ev, "Standard-Event, keine URL-basierte Custom Conversion"))
            if s.get("conversion_location") == "messaging":
                items.append(pick("Messaging app", s.get("messaging", {}).get("app", "WhatsApp") + " · " + s.get("messaging", {}).get("number", "TBD")))
            if s.get("conversion_location") == "profile":
                items.append(pick("Instagram account", ident.get("instagram", "TBD")))
            items += [
                item("Dynamic creative", "Off / Aus", copy=False),
                pick("Attribution setting (Attributionseinstellung)", s.get("attribution"), "Zahlen vor dem 3. März 2026 sind nicht vergleichbar (Klick = nur Link-Klicks)"),
                item("Schedule (Zeitplan)", s.get("schedule", "Start nach Freigabe, kein Enddatum"), copy=False),
                pick("Audience (Zielgruppe)", "Advantage+ audience" if s.get("advantage_audience", True) else "Original audience", "Meta findet die Leute über die Anzeigen"),
                item("Locations (Orte)", loc.get("center") if loc.get("type") == "radius" else loc_txt, "eingeben, Ort aus der Liste wählen; nur das echte Einzugsgebiet"),
            ] + ([item("Radius", f"{loc.get('km')} km", "Pin anklicken → Radius")] if loc.get("type") == "radius" else []) + [
                pick("Minimum age (Mindestalter)", s.get("min_age") or "18", "Höchstalter und Geschlecht nicht einschränken"),
                item("Exclude these custom audiences (Ausschließen)", ", ".join(s.get("exclude_audiences", [])) or t["none"]),
                item("Languages (Sprachen)", s.get("language") or "– leer lassen –", copy=bool(s.get("language"))),
                item("Audience suggestions (Vorschläge)", ", ".join(s.get("audience_suggestions", [])) or "– leer lassen –", copy=bool(s.get("audience_suggestions"))),
                pick("Placements (Platzierungen)", "Advantage+ placements" if s.get("placements") == "advantage_plus" else s.get("placements")),
            ]
            if ex:
                items += [item("Excluded placements", ", ".join(ex)),
                          item("Allow limited spending to excluded placements", "Off / Haken entfernen", "sonst bis zu 5 % pro ausgeschlossener Platzierung")]
            secs.append({"h": f"{t['adset']}: {s.get('name')}", "kind": "adset", "items": items})

            for i, a in enumerate(s.get("ads", []), 1):
                cr = a.get("creative", {})
                its = [
                    item("Ad name (Anzeigenname)", a.get("name")),
                    item("Identity: Facebook Page / Instagram", f"{ident.get('facebook_page', 'TBD')} / {ident.get('instagram', 'TBD')}", copy=False),
                    item("Ad setup (Anzeigeneinrichtung)", "Create ad → " + FORMAT.get(a.get("format"), a.get("format", "")), copy=False),
                    item(t["files"], ", ".join(cr.get("files", [])), "hochladen, für jede Platzierung den passenden Zuschnitt wählen", copy=False),
                ]
                for k, pt in enumerate(a.get("primary_texts", []), 1):
                    its.append(item(f"Primary text (Primärer Text) {t['option']} {k}", pt))
                for k, h in enumerate(a.get("headlines", []), 1):
                    its.append(item(f"Headline (Überschrift) {t['option']} {k}", h))
                if a.get("description"):
                    its.append(item("Description (Beschreibung)", a["description"]))
                its.append(pick("Call to action", a.get("cta")))
                if s.get("conversion_location") == "instant_form":
                    its.append(pick("Instant form (Sofortformular)", s.get("instant_form"), "beim ersten Ad neu anlegen (siehe unten), danach auswählen"))
                cl = s.get("conversion_location")
                if cl in ("website", "website_and_instant_form"):
                    its.append(pick("Destination (Ziel)", "Website" if cl == "website" else "Website + Instant form"))
                if cl == "messaging":
                    m = s.get("messaging", {})
                    its.append(pick("Destination (Ziel)", m.get("app", "WhatsApp")))
                    if m.get("greeting"):
                        its.append(item("Message template: Greeting (Begrüßung)", m["greeting"]))
                if cl == "calls":
                    its.append(item("Phone number (Telefonnummer)", s.get("phone", "TBD")))
                if cl == "profile":
                    its.append(pick("Destination (Ziel)", "Instagram profile"))
                if a.get("url"):
                    its.append(item("Website URL", a.get("url"), "bei Sofortformularen: Link auf dem Abschluss-Bildschirm" if cl == "instant_form" else "Landingpage dieser Anzeige"))
                if a.get("url_params"):
                    its.append(item("URL parameters (URL-Parameter)", a.get("url_params"), "Tracking → URL parameters"))
                if cl in ("website", "website_and_instant_form"):
                    its.append(pick("Tracking: Website events", ident.get("dataset", "TBD"), "Haken bei Website-Events, Datensatz wählen"))
                off = [ENH.get(e, e) for e in a.get("enhancements_off", [])]
                if off:
                    its.append(item("Advantage+ creative → aus", " · ".join(off), "nach jedem Duplizieren erneut prüfen", copy=False))
                note = []
                if a.get("iteration_of"):
                    note.append(f"Variante von {a['iteration_of']}")
                if cr.get("script"):
                    its.append(item("Drehplan", cr["script"], copy=False))
                for key in ("fact_check", "consent"):
                    if a.get(key):
                        its.append(item("Prüfen" if key == "fact_check" else "Einwilligung", a[key], copy=False))
                secs.append({"h": f"{t['ad']} {i}: {a.get('name')}",
                             "sub": f"{a.get('pillar', '')} · {a.get('sender', '')} · {a.get('format', '')}" + (" · " + note[0] if note else ""),
                             "kind": "ad", "items": its})

    for f in p.get("instant_forms", []):
        its = [
            item("Form name (Formularname)", f.get("name")),
            pick("Form type (Formulartyp)", {"higher_intent": "Higher intent (Höhere Kaufabsicht)", "more_volume": "More volume (Mehr Volumen)", "rich_creative": "Rich creative"}.get(f.get("type"), f.get("type"))),
            item("Intro: Headline", f.get("intro_headline")),
        ]
        intro = f.get("intro_text", [])
        its.append(item("Intro: Description (Liste)", "\n".join(intro) if isinstance(intro, list) else intro))
        for k, q in enumerate(f.get("questions", []), 1):
            qt = {"multiple_choice": "Multiple choice", "short_answer": "Short answer", "appointment": "Appointment request"}.get(q.get("type"), q.get("type"))
            its.append(item(f"{t['q']} {k} ({qt})", q.get("text")))
            for o in q.get("options", []):
                tag = f"  {t['close']}" if o in q.get("close_form_on", []) else ""
                its.append(item(f"   {t['answers']}", o, tag.strip()))
        its += [
            item("Contact information (Kontaktdaten)", ", ".join({"full_name": "Full name", "phone_number": "Phone number", "email": "Email", "work_email": "Work email", "city": "City", "zip_code": "Zip code"}.get(c, c) for c in f.get("contact_fields", [])), copy=False),
            item("Autofill (Vorausfüllen)", t["on"] if f.get("autofill", True) else t["off"], copy=False),
            item("SMS verification", f.get("sms_verification", ""), "falls im Konto verfügbar", copy=False),
            item("Privacy policy URL (Datenschutzerklärung)", f.get("privacy_url")),
        ]
        e = f.get("ending", {})
        its += [item("Ending: Headline", e.get("headline")), item("Ending: Description", e.get("text")),
                item("Ending: Button", {"call_business": "Call business (Unternehmen anrufen)", "website": "View website (Website ansehen)", "whatsapp": "WhatsApp", "download": "Download"}.get(e.get("button"), e.get("button")), copy=False)]
        ce = f.get("close_form_ending")
        if ce:
            its += [item("Close-form ending: Headline", ce.get("headline")), item("Close-form ending: Description", ce.get("text"))]
        secs.append({"h": f"{t['form']}: {f.get('name')}", "kind": "form", "items": its})

    secs.append({"h": t["final"], "kind": "check", "items": [
        item("Status", "Alles pausiert anlegen, erst nach Freigabe aktivieren", copy=False),
        item("Advantage+ creative", "Bei jeder Anzeige prüfen: Text, Musik, Hintergrund, Animation aus", copy=False),
        item("Testlead", "Formular einmal selbst ausfüllen, Lead kommt im CRM an, Benachrichtigung kommt an", copy=False),
        item("Rechtliches", "Texte gegen legal-de.md geprüft (persönliche Merkmale, AGG, HWG, UWG, Preise)", copy=False),
        item("Erste 72 Stunden", "Nichts ändern. Jeden Lead am selben Tag anrufen", copy=False),
    ]})
    return secs


def to_md(p, secs, t):
    out = [f"# {t['title']}: {p.get('business', '')}", "", t["intro"], "", f"_{t['labels_note']}_", ""]
    for s in secs:
        out += [f"## {s['h']}", ""]
        if s.get("sub"):
            out += [f"_{s['sub']}_", ""]
        for it in s["items"]:
            v = it["value"]
            if it.get("pick"):
                line = f"- **{it['label'].strip()}:** {v} _(auswählen)_"
            elif s["kind"] == "check" or not it["copy"]:
                line = f"- **{it['label'].strip()}:** {v}"
            elif "\n" in v or len(v) > 60:
                line = f"**{it['label'].strip()}**\n\n```text\n{v}\n```"
            else:
                line = f"- **{it['label'].strip()}:** `{v}`"
            if it["note"]:
                line += f"  \n  _{it['note']}_"
            out.append(line)
        out.append("")
    return "\n".join(out)


CSS = """
:root{--bg:#F4F5F7;--card:#fff;--ink:#14212B;--mute:#6B7781;--line:#E4E7EA;--acc:#1877F2;--ok:#1E9E5A;--tint:#EEF4FF}
@media (prefers-color-scheme:dark){:root{--bg:#0F1419;--card:#182129;--ink:#E8EDF1;--mute:#93A1AD;--line:#26323C;--acc:#4C9AFF;--ok:#4CC38A;--tint:#16263A}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 -apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}
.wrap{max-width:920px;margin:0 auto;padding:32px 16px 80px}
h1{font-size:30px;line-height:1.15;margin:0 0 8px;letter-spacing:-.01em}.lead{color:var(--mute);margin:0 0 6px}
nav{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 0;margin:14px 0 8px;display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line)}
nav a{font-size:13px;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:999px;padding:5px 11px;white-space:nowrap}
section{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:18px 0;overflow:hidden}
section>header{padding:14px 18px;border-bottom:1px solid var(--line);display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
section>header b{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:var(--acc);border-radius:6px;padding:3px 8px}
section.campaign>header b{background:#14212B}section.adset>header b{background:#5B48D9}section.ad>header b{background:var(--acc)}section.form>header b{background:#C2571A}section.check>header b{background:var(--ok)}section.tracking>header b{background:#0E7C86}
section>header h2{font-size:18px;margin:0;word-break:break-word}section>header small{color:var(--mute);width:100%}
.row{display:grid;grid-template-columns:minmax(150px,240px) 1fr;gap:6px 16px;padding:11px 18px;border-top:1px solid var(--line)}
.row:first-of-type{border-top:0}
.lab{font-size:14px;color:var(--mute);padding-top:3px}
.val{display:flex;gap:8px;align-items:flex-start}
.v{flex:1;white-space:pre-wrap;word-break:break-word;font-size:15px}
.cp .v{background:var(--tint);border-radius:8px;padding:6px 10px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14px}
.pk .v{font-weight:650}.pk .v:after{content:"  auswählen";font-weight:400;font-size:12px;color:var(--mute)}
.note{grid-column:2;font-size:13px;color:var(--mute)}
button{flex:none;font:600 13px/1 inherit;font-family:inherit;color:var(--acc);background:transparent;border:1px solid var(--acc);border-radius:8px;padding:7px 10px;cursor:pointer;min-width:84px}
button.done{color:#fff;background:var(--ok);border-color:var(--ok)}
.check .v:before{content:"☐ ";color:var(--mute)}
@media (max-width:640px){nav{position:static}.row{grid-template-columns:1fr}.note{grid-column:1}}
@media print{nav,button{display:none}section{break-inside:avoid}}
"""

JS = """
document.querySelectorAll('button[data-c]').forEach(b=>b.addEventListener('click',async()=>{
 const v=b.parentElement.querySelector('.v').innerText;
 try{await navigator.clipboard.writeText(v)}catch(e){const t=document.createElement('textarea');t.value=v;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove()}
 const o=b.textContent;b.textContent=b.dataset.d;b.classList.add('done');setTimeout(()=>{b.textContent=o;b.classList.remove('done')},1400)}));
"""


def to_html(p, secs, t):
    e = html.escape
    nav, body = [], []
    for n, s in enumerate(secs):
        sid = f"s{n}"
        short = s["h"].split(":")[0]
        nav.append(f'<a href="#{sid}">{e(short)}</a>')
        rows = []
        for it in s["items"]:
            cp = it["copy"] and s["kind"] != "check" and it["value"] not in ("",)
            btn = f'<button data-c data-d="{e(t["copied"])}">{e(t["copy"])}</button>' if cp else ""
            note = f'<div class="note">{e(it["note"])}</div>' if it["note"] else ""
            rows.append(f'<div class="row{" cp" if cp else ""}{" pk" if it.get("pick") else ""}"><div class="lab">{e(it["label"].strip())}</div>'
                        f'<div class="val"><div class="v">{e(it["value"])}</div>{btn}</div>{note}</div>')
        sub = f"<small>{e(s['sub'])}</small>" if s.get("sub") else ""
        tag = {"campaign": t["campaign"], "adset": t["adset"], "ad": t["ad"], "form": "Form", "check": "Check", "tracking": "Tracking"}[s["kind"]]
        title = s["h"].split(":", 1)[1].strip() if ":" in s["h"] else s["h"]
        body.append(f'<section id="{sid}" class="{s["kind"]}"><header><b>{e(tag)}</b><h2>{e(title)}</h2>{sub}</header>{"".join(rows)}</section>')
    return (f'<!doctype html><html lang="{e(p.get("language", "de"))}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t["title"])}: {e(p.get("business", ""))}</title>'
            f'<style>{CSS}</style></head><body><div class="wrap"><h1>{e(t["title"])}: {e(p.get("business", ""))}</h1>'
            f'<p class="lead">{e(t["intro"])}</p><p class="lead" style="font-size:13px">{e(t["labels_note"])}</p>'
            f'<nav>{"".join(nav)}</nav>{"".join(body)}</div><script>{JS}</script></body></html>')


def main(src, out):
    p = json.load(open(src, encoding="utf-8"))
    t = L.get(p.get("language", "de"), L["en"])
    secs = plan_sections(p, t)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "meta-ads-setup.md"), "w", encoding="utf-8") as f:
        f.write(to_md(p, secs, t))
    with open(os.path.join(out, "meta-ads-setup.html"), "w", encoding="utf-8") as f:
        f.write(to_html(p, secs, t))
    n_ads = sum(1 for s in secs if s["kind"] == "ad")
    print(f"Wrote meta-ads-setup.html and meta-ads-setup.md ({len(secs)} sections, {n_ads} ads) to {out}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
