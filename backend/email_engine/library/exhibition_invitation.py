from email_engine.library.sample_assets import BLOOM, LANDSCAPE, NEW_WORK_A, SITE, SOCIAL, STUDIO_PAINTING

TICKETS = f"{SITE}/"

EXHIBITION_INVITATION = {
    "preview_text": "Four days, new work shown live, and subscriber-only tickets. Edit dates before sending.",
    "blocks": [
        {"id": "header", "type": "header", "surface": "dark", "layout": "center"},
        {"id": "hero-top", "type": "spacer", "surface": "soft", "height": 40},
        {
            "id": "hero", "type": "split", "surface": "soft", "image_position": "left",
            "image": {"url": LANDSCAPE, "alt": "Painting in the studio, ready for the exhibition"},
            "children": [
                {"id": "hero-title", "type": "heading", "level": 1, "weight": "bold", "text": "Four days. New work. You see it first."},
                {"id": "hero-body", "type": "text", "text": "Dear {{first_name}}, I'm opening the gallery for four days, just for subscribers. You'll see my newest paintings live, before anyone else."},
                {"id": "hero-cta", "type": "button", "label": "Get your ticket", "url": TICKETS, "style": "filled"},
            ],
        },
        {"id": "intro-gap", "type": "spacer", "surface": "soft", "height": 48},
        {"id": "details-title", "type": "heading", "surface": "soft", "align": "center", "level": 2, "text": "The exhibition"},
        {
            "id": "details", "type": "split", "surface": "soft", "image_position": "right",
            "image": {"url": STUDIO_PAINTING, "alt": "New painting from the exhibition"},
            "children": [
                {"id": "details-body", "type": "text", "text": "A small, unhurried show of new paintings, hung for a few days only. Tickets are limited, so every visit stays quiet and personal."},
                {"id": "details-list", "type": "bullet_list", "items": [
                    "When: Thu 14 – Sun 17 May 2027 (Edit dates)",
                    "Where: KD Kaur Gallery (full address sent with your ticket)",
                    "Access: Exclusive paid tickets, for subscribers only",
                ]},
                {"id": "details-cta", "type": "button", "label": "Book a subscriber ticket", "url": TICKETS, "style": "filled"},
            ],
        },
        {"id": "details-gap", "type": "spacer", "surface": "soft", "height": 24},
        {"id": "rule", "type": "divider", "surface": "soft", "style": "dotted"},
        {"id": "works-title", "type": "heading", "surface": "soft", "align": "center", "level": 2, "text": "Featured works"},
        {
            "id": "work-1", "type": "split", "surface": "soft", "image_position": "left",
            "image": {"url": BLOOM, "alt": "Bloom of the Blue Hour, painting by KD Kaur", "link": SITE},
            "children": [
                {"id": "work-1-name", "type": "heading", "level": 2, "italic": True, "text": "Bloom of the Blue Hour"},
                {"id": "work-1-rule", "type": "divider", "style": "line", "short": True},
                {"id": "work-1-body", "type": "text", "text": "Painted in the last light of the day, when every colour turns quietly blue."},
                {"id": "work-1-cta", "type": "button", "label": "View work", "url": SITE, "style": "filled"},
            ],
        },
        {"id": "works-gap", "type": "spacer", "surface": "soft", "height": 32},
        {
            "id": "work-2", "type": "split", "surface": "soft", "image_position": "right",
            "image": {"url": NEW_WORK_A, "alt": "New painting, 2026, by KD Kaur", "link": SITE},
            "children": [
                {"id": "work-2-name", "type": "heading", "level": 2, "italic": True, "text": "New work, 2026 (Edit title)"},
                {"id": "work-2-rule", "type": "divider", "style": "line", "short": True},
                {"id": "work-2-body", "type": "text", "text": "Shown for the first time at the exhibition, and seen first by subscribers."},
                {"id": "work-2-cta", "type": "button", "label": "View work", "url": SITE, "style": "filled"},
            ],
        },
        {"id": "works-end", "type": "spacer", "surface": "soft", "height": 48},
        {"id": "footer", "type": "footer", "surface": "dark", "social": SOCIAL,
         "note": "You're receiving this because you subscribed to studio news."},
    ],
}
