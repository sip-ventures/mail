import re

import pytest
from pydantic import ValidationError

from email_engine.library.registry import SYSTEM_TEMPLATES
from email_engine.render import render
from email_engine.schema import Design
from email_engine.theme import LogoImage, Theme

THEME = Theme(brand_name="KD Kaur Gallery", logo_on_dark=LogoImage("https://cdn.test/dark.png", 160, 48), logo_on_light=LogoImage("https://cdn.test/light.png", 160, 48))
MERGE = {"first_name": "Amrit", "unsubscribe_url": "https://example.com/u/1"}
IMG = {"url": "https://cdn.test/a.jpg", "alt": "Artwork"}
BTN = {"label": "View", "url": "https://example.com"}


def design(*blocks: dict, preview: str = "Preview line") -> Design:
    return Design.model_validate({"preview_text": preview, "blocks": list(blocks)})


EVERY_BLOCK = [
    {"id": "h", "type": "header", "layout": "split", "links": [{"label": "Works", "url": "https://example.com/w"}]},
    {"id": "e", "type": "eyebrow", "text": "New"},
    {"id": "t1", "type": "heading", "level": 1, "text": "Title"},
    {"id": "t2", "type": "heading", "level": 2, "text": "Sub", "italic": True},
    {"id": "p", "type": "text", "text": "Hello"},
    {"id": "b", "type": "bullet_list", "items": ["One", "Two"], "marker": "check"},
    {"id": "i", "type": "image", **IMG, "caption": "Left", "caption_right": "Right", "rounded": True},
    {"id": "btn", "type": "button", **BTN, "style": "outline"},
    {"id": "s", "type": "split", "image": IMG, "image_position": "right", "image_backdrop": True,
     "children": [{"id": "s-t", "type": "text", "text": "In split"}]},
    {"id": "g", "type": "image_grid", "images": [IMG, IMG, IMG]},
    {"id": "d", "type": "divider", "style": "dotted"},
    {"id": "sp", "type": "spacer", "height": 24},
    {"id": "q", "type": "quote", "text": "Light lives here", "attribution": "KD"},
    {"id": "ev", "type": "event_details", "when": "May", "where": "Gallery", "access": "Tickets", "button": BTN},
    {"id": "f", "type": "footer", "social": [{"network": "instagram", "url": "https://instagram.com/x"}], "mailing_address": "1 Art St"},
]


def test_every_block_type_renders_html_and_text():
    email = render(design(*EVERY_BLOCK), THEME, MERGE)
    for marker in ("Works", "NEW", "Title", "Sub", "Hello", "&#10003;", "Artwork", "In split", "Light lives here", "When", "1 Art St"):
        assert marker in email.html or marker in email.text
    assert "Preview line" in email.html
    assert 'width="600"' in email.html
    assert "@media only screen and (max-width:620px)" in email.html
    assert "display:flex" not in email.html and "display:grid" not in email.html
    for line in ("WORKS", "NEW", "TITLE", "✓ One", "[Image: Artwork]", "View: https://example.com", "When: May", "Unsubscribe: https://example.com/u/1"):
        assert line.upper() in email.text.upper()


def test_images_always_have_alt_and_explicit_width():
    html = render(design(*EVERY_BLOCK), THEME, MERGE).html
    for tag in re.findall(r"<img [^>]*>", html):
        assert re.search(r'alt="[^"]+"', tag), tag
        assert re.search(r'width="\d+"', tag), tag


def test_missing_image_renders_placeholder_with_alt_text():
    email = render(design({"id": "i", "type": "image", "alt": "Painting coming soon"}), THEME)
    assert "<img" not in email.html
    assert "Painting coming soon" in email.html
    assert "[Image: Painting coming soon]" in email.text


def test_very_long_text_is_kept_whole():
    long = "word " * 590
    email = render(design({"id": "p", "type": "text", "text": long}), THEME)
    assert long.strip() in email.text
    assert email.html.count("word") == 590
    with pytest.raises(ValidationError):
        design({"id": "p", "type": "text", "text": "x" * 3001})


def test_merge_fields_fill_when_values_given_and_stay_otherwise():
    block = {"id": "p", "type": "text", "text": "Dear {{first_name}}, leave: {{unsubscribe_url}} {{unknown}}"}
    filled = render(design(block), THEME, MERGE)
    assert "Dear Amrit, leave: https://example.com/u/1 {{unknown}}" in filled.text
    assert "Dear Amrit" in filled.html
    raw = render(design(block), THEME)
    assert "{{first_name}}" in raw.html and "{{first_name}}" in raw.text
    assert 'href="{{unsubscribe_url}}"' in render(design(EVERY_BLOCK[-1]), THEME).html


def test_merge_values_are_escaped():
    email = render(design({"id": "p", "type": "text", "text": "Hi {{first_name}}"}), THEME, {"first_name": "<b>Eve</b>"})
    assert "<b>Eve" not in email.html and "&lt;b&gt;Eve" in email.html


def test_empty_list_renders_nothing():
    email = render(design({"id": "b", "type": "bullet_list", "items": []}), THEME)
    assert "&#8226;" not in email.html
    assert email.text.strip() == ""


EVIL = '<script>alert("x")</script><img src=x onerror=alert(1)>'


def test_no_script_tags_or_unescaped_user_text():
    blocks = [
        {"id": "e", "type": "eyebrow", "text": EVIL[:80]},
        {"id": "t", "type": "heading", "text": EVIL},
        {"id": "p", "type": "text", "text": EVIL},
        {"id": "b", "type": "bullet_list", "items": [EVIL]},
        {"id": "i", "type": "image", "url": "https://cdn.test/a.jpg", "alt": EVIL, "caption": EVIL},
        {"id": "btn", "type": "button", "label": EVIL[:60], "url": "https://example.com/?a=1&b=<x>"},
        {"id": "q", "type": "quote", "text": EVIL, "attribution": EVIL},
        {"id": "ev", "type": "event_details", "when": EVIL, "where": EVIL, "access": EVIL, "button": BTN},
        {"id": "f", "type": "footer", "note": EVIL, "sender_name": EVIL, "mailing_address": EVIL},
    ]
    email = render(design(*blocks, preview=EVIL), Theme(brand_name=EVIL), MERGE)
    for output in (email.html, email.text):
        assert "<script" not in output.lower()
        assert "<img src=x" not in output
    assert "&lt;script&gt;" in email.html


@pytest.mark.parametrize("url", ["javascript:alert(1)", "data:text/html,hi", "ftp://x", ""])
def test_unsafe_urls_are_rejected(url):
    with pytest.raises(ValidationError):
        design({"id": "btn", "type": "button", "label": "Go", "url": url})


def test_duplicate_ids_and_unknown_fields_are_rejected():
    with pytest.raises(ValidationError):
        design({"id": "a", "type": "spacer"}, {"id": "a", "type": "spacer"})
    with pytest.raises(ValidationError):
        design({"id": "a", "type": "text", "text": "x", "html": "<b>"})
    with pytest.raises(ValidationError):
        design({"id": "h", "type": "header", "links": [BTN | {"label": str(i)} for i in range(4)]})


def test_render_is_deterministic_and_theme_driven():
    d = design(*EVERY_BLOCK)
    assert render(d, THEME, MERGE) == render(d, THEME, MERGE)
    recoloured = render(d, Theme(brand_name="KD Kaur Gallery", primary="#112233"), MERGE).html
    assert "#112233" in recoloured and "#C9AB81" not in recoloured


@pytest.mark.parametrize("template", SYSTEM_TEMPLATES, ids=lambda t: t.name)
def test_system_templates_validate_and_render(template):
    email = render(Design.model_validate(template.design), THEME, MERGE)
    assert email.html.startswith("<!DOCTYPE html>")
    assert "KD Kaur Gallery" in email.html
    assert "Unsubscribe" in email.text
