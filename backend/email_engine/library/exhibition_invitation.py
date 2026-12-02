from email_engine.library.sample_assets import BLOOM, LANDSCAPE, NEW_WORK_A, STUDIO_PAINTING

EXHIBITION_INVITATION = {
    "preview_text": "Four days, new work shown live, and tickets just for subscribers.",
    "sample_fields": ["details.date_start", "details.time", "details.venue", "details.access", "work-2-name.text"],
    "blocks": [
        {"id": "header", "type": "header", "surface": "dark", "layout": "center"},
        {"id": "hero-top", "type": "spacer", "surface": "soft", "height": 40},
        {
            "id": "hero", "type": "split", "surface": "soft", "image_position": "left",
            "image": {"url": LANDSCAPE, "alt": "Painting in the studio, ready for the exhibition", "shape": "hero"},
            "children": [
                {"id": "hero-title", "type": "heading", "level": 1, "text": "Four days of new work, seen first by you"},
                {"id": "hero-body", "type": "text", "text": "Dear {{first_name}}, I'm opening the gallery for four days, just for subscribers, to show my newest paintings live before anyone else."},
                {"id": "hero-cta", "type": "button", "label": "Get your ticket"},
            ],
        },
        {"id": "hero-end", "type": "spacer", "surface": "soft", "height": 48},
        {"id": "details-title", "type": "heading", "surface": "soft", "align": "center", "level": 2, "text": "The exhibition"},
        {"id": "details-intro", "type": "text", "surface": "soft", "align": "center", "text": "A small, unhurried show of new paintings. Tickets are limited, so every visit stays quiet and personal."},
        {
            "id": "details-row", "type": "split", "surface": "soft", "image_position": "right",
            "image": {"url": STUDIO_PAINTING, "alt": "New painting from the exhibition", "shape": "work"},
            "children": [
                {"id": "details", "type": "event_details", "date_start": "2027-05-13", "date_end": "2027-05-16",
                 "time": "10 am to 6 pm", "venue": "KD Kaur Gallery studio", "access": "Paid tickets, for subscribers only",
                 "button": {"label": "Book a ticket"}},
            ],
        },
        {"id": "details-end", "type": "spacer", "surface": "soft", "height": 32},
        {"id": "rule", "type": "divider", "surface": "soft", "style": "dotted"},
        {"id": "works-title", "type": "heading", "surface": "soft", "align": "center", "level": 2, "text": "Featured works"},
        {
            "id": "work-1", "type": "split", "surface": "soft", "image_position": "left",
            "image": {"url": BLOOM, "alt": "Bloom of the Blue Hour, painting by KD Kaur", "shape": "work"},
            "children": [
                {"id": "work-1-name", "type": "heading", "level": 2, "italic": True, "text": "Bloom of the Blue Hour"},
                {"id": "work-1-rule", "type": "divider", "style": "line", "short": True},
                {"id": "work-1-body", "type": "text", "text": "Painted in the last light of the day, when every colour turns quietly blue."},
                {"id": "work-1-cta", "type": "button", "label": "View work"},
            ],
        },
        {"id": "works-gap", "type": "spacer", "surface": "soft", "height": 32},
        {
            "id": "work-2", "type": "split", "surface": "soft", "image_position": "right",
            "image": {"url": NEW_WORK_A, "alt": "New painting by KD Kaur", "shape": "work"},
            "children": [
                {"id": "work-2-name", "type": "heading", "level": 2, "italic": True, "text": "New work, 2026"},
                {"id": "work-2-rule", "type": "divider", "style": "line", "short": True},
                {"id": "work-2-body", "type": "text", "text": "Shown for the first time at the exhibition, and seen first by subscribers."},
                {"id": "work-2-cta", "type": "button", "label": "View work"},
            ],
        },
        {"id": "works-end", "type": "spacer", "surface": "soft", "height": 48},
        {"id": "footer", "type": "footer", "surface": "dark", "note": "You're receiving this because you subscribed to studio news."},
    ],
}
