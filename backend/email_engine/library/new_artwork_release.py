from email_engine.library.sample_assets import BLOOM, LANDSCAPE, NEW_WORK_A, NEW_WORK_B, SITE, SOCIAL, STUDIO_PAINTING

NEW_ARTWORK_RELEASE = {
    "preview_text": "A new original leaves the studio. Subscribers see it first.",
    "blocks": [
        {"id": "header", "type": "header", "layout": "split", "links": [
            {"label": "Works", "url": SITE}, {"label": "Visit", "url": SITE},
        ]},
        {"id": "date", "type": "eyebrow", "align": "center", "text": "Released 1 June 2027 (Edit date)"},
        {"id": "title", "type": "heading", "align": "center", "level": 1, "text": "A new painting leaves the studio"},
        {"id": "hero", "type": "image", "align": "center", "url": BLOOM, "alt": "Bloom of the Blue Hour, new painting by KD Kaur", "link": SITE},
        {"id": "hero-name", "type": "heading", "align": "center", "level": 2, "weight": "light", "uppercase": True, "text": "Bloom of the Blue Hour"},
        {"id": "hero-line", "type": "text", "align": "center", "text": "One original, offered to subscribers before it is listed anywhere else."},
        {"id": "about-top", "type": "spacer", "surface": "soft", "height": 40},
        {
            "id": "about", "type": "split", "surface": "soft", "image_position": "right",
            "image": {"url": STUDIO_PAINTING, "alt": "Detail of the new painting", "rounded": True},
            "children": [
                {"id": "about-eyebrow", "type": "eyebrow", "text": "About the work"},
                {"id": "about-title", "type": "heading", "level": 2, "text": "Painted slowly, over one season"},
                {"id": "about-body", "type": "text", "text": "Hi {{first_name}}, this piece took a whole season of layering colour. Reply to this email if you'd like to see it in person."},
                {"id": "about-cta", "type": "button", "label": "Ask about this work", "url": SITE, "style": "outline"},
            ],
        },
        {"id": "about-end", "type": "spacer", "surface": "soft", "height": 40},
        {"id": "works-gap", "type": "spacer", "height": 40},
        {"id": "works-title", "type": "heading", "align": "center", "level": 2, "text": "Featured works"},
        {"id": "wide", "type": "image", "url": LANDSCAPE, "alt": "Paintings from the series", "caption": "KD Kaur", "caption_right": "Blue Hour series (Edit)"},
        {"id": "row-gap", "type": "spacer", "height": 24},
        {
            "id": "row-1", "type": "split", "image_position": "left",
            "image": {"url": NEW_WORK_A, "alt": "New painting, 2026"},
            "children": [
                {"id": "row-1-title", "type": "heading", "level": 2, "text": "Study in warm light (Edit title)"},
                {"id": "row-1-body", "type": "text", "text": "A smaller companion piece, painted alongside the main work."},
                {"id": "row-1-cta", "type": "button", "label": "View", "url": SITE, "style": "outline"},
            ],
        },
        {"id": "row-gap-2", "type": "spacer", "height": 32},
        {
            "id": "row-2", "type": "split", "image_position": "right",
            "image": {"url": NEW_WORK_B, "alt": "Painting from the new series"},
            "children": [
                {"id": "row-2-title", "type": "heading", "level": 2, "text": "Evening garden (Edit title)"},
                {"id": "row-2-body", "type": "text", "text": "Soft edges, deep blues, and the quiet just before night."},
                {"id": "row-2-cta", "type": "button", "label": "View", "url": SITE, "style": "outline"},
            ],
        },
        {"id": "quote-gap", "type": "spacer", "height": 40},
        {"id": "quote", "type": "quote", "surface": "soft", "align": "center", "text": "Colour is the place where the light lives.", "attribution": "KD Kaur"},
        {"id": "footer", "type": "footer", "surface": "dark", "social": SOCIAL,
         "note": "You're receiving this because you subscribed to new work releases."},
    ],
}
