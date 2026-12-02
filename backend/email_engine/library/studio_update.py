from email_engine.library.sample_assets import BLOOM, LANDSCAPE, NEW_WORK_A, NEW_WORK_B, SITE, SOCIAL, STUDIO_PAINTING

STUDIO_UPDATE = {
    "preview_text": "What's on the easel this month, and a few works in progress.",
    "blocks": [
        {"id": "header", "type": "header", "surface": "soft", "layout": "center"},
        {"id": "eyebrow", "type": "eyebrow", "surface": "soft", "align": "center", "text": "Studio notes · May 2027 (Edit month)"},
        {"id": "title", "type": "heading", "surface": "soft", "align": "center", "level": 1, "weight": "bold", "text": "What's on the easel this month"},
        {"id": "cta", "type": "button", "surface": "soft", "align": "center", "label": "Visit the studio", "url": SITE},
        {"id": "hero-gap", "type": "spacer", "surface": "soft", "height": 16},
        {"id": "hero", "type": "image", "surface": "soft", "align": "center", "url": STUDIO_PAINTING, "alt": "Painting in progress on the easel", "rounded": True, "width": 420},
        {"id": "hero-end", "type": "spacer", "surface": "soft", "height": 32},
        {"id": "news-gap", "type": "spacer", "height": 40},
        {
            "id": "news", "type": "split", "image_position": "right",
            "image": {"url": BLOOM, "alt": "Finished painting from the studio", "rounded": True},
            "children": [
                {"id": "news-eyebrow", "type": "eyebrow", "text": "This month"},
                {"id": "news-title", "type": "heading", "level": 2, "text": "A season of blue"},
                {"id": "news-body", "type": "text", "text": "Hello {{first_name}}, here's a short look at what I've been painting and what's coming next."},
                {"id": "news-list", "type": "bullet_list", "marker": "check", "items": [
                    "Two new canvases finished",
                    "Studio open day planned for June (Edit date)",
                    "Prints of earlier work coming soon",
                ]},
                {"id": "news-cta", "type": "button", "label": "Read the full update", "url": SITE},
            ],
        },
        {"id": "news-end", "type": "spacer", "height": 40},
        {"id": "wip-top", "type": "spacer", "surface": "soft", "height": 40},
        {"id": "wip-eyebrow", "type": "eyebrow", "surface": "soft", "align": "center", "text": "Works in progress"},
        {"id": "wip-title", "type": "heading", "surface": "soft", "align": "center", "level": 2, "text": "From the studio wall"},
        {"id": "wip-grid", "type": "image_grid", "surface": "soft", "staggered": True, "images": [
            {"url": NEW_WORK_A, "alt": "Work in progress, first study", "rounded": True},
            {"url": NEW_WORK_B, "alt": "Work in progress, second study", "rounded": True},
            {"url": BLOOM, "alt": "Bloom of the Blue Hour", "rounded": True},
            {"url": STUDIO_PAINTING, "alt": "Painting on the easel", "rounded": True},
        ]},
        {"id": "wip-end", "type": "spacer", "surface": "soft", "height": 24},
        {"id": "feature-gap", "type": "spacer", "height": 48},
        {
            "id": "feature", "type": "split", "image_position": "left", "image_backdrop": True,
            "image": {"url": LANDSCAPE, "alt": "Paintings hung in the gallery"},
            "children": [
                {"id": "feature-title", "type": "heading", "level": 2, "text": "Open studio day"},
                {"id": "feature-meta", "type": "text", "size": "small", "text": "Saturday 14 June 2027 · 11am – 5pm (Edit date)"},
                {"id": "feature-body", "type": "text", "text": "Come and see the new work, ask questions, and have a cup of tea in the studio."},
                {"id": "feature-cta", "type": "button", "label": "Save the date", "url": SITE, "style": "outline"},
            ],
        },
        {"id": "feature-end", "type": "spacer", "height": 48},
        {"id": "footer", "type": "footer", "surface": "dark", "social": SOCIAL,
         "note": "You're receiving this because you subscribed to studio news."},
    ],
}
