import asyncio
import re
from datetime import datetime, timedelta, timezone
from io import BytesIO

import pytest
from PIL import Image
from pydantic import ValidationError

from brand.icons import render_social_icon
from email_engine.library.registry import SYSTEM_TEMPLATES
from email_engine.pending import pending_fields
from email_engine.render import render
from email_engine.schema import Design
from email_engine.theme import SocialIcon, Theme
from images.processor import crop_to_shape, prepare_image, trim_white_border
from tracking.clicks import record_click
from tracking.rewrite import track_links
from tracking.tokens import ClickTarget, sign_click, verify_click

THEME = Theme(brand_name="KD Kaur Gallery", mailing_address="1 Art Street")
SECRET = "test-secret"
PLACEHOLDER_RE = re.compile(r"\((edit|add|todo)[^)]*\)|\bedit (dates?|title|month)\b|lorem ipsum", re.IGNORECASE)


def event(**extra) -> Design:
    block = {"id": "ev", "type": "event_details", "date_start": "2027-05-13", "date_end": "2027-05-16",
             "time": "10 am to 6 pm", "venue": "Studio", "access": "Tickets", "button": {"label": "Book"}} | extra
    return Design.model_validate({"blocks": [block]})


def test_date_and_time_render_on_separate_lines():
    email = render(event(), THEME)
    assert "Thursday, May 13 to Sunday, May 16</td></tr><tr><td" in email.html
    assert "Thursday, May 13 to Sunday, May 16\n10 am to 6 pm" in email.text
    assert "(" not in email.text


@pytest.mark.parametrize("template", SYSTEM_TEMPLATES, ids=lambda t: t.name)
def test_no_placeholder_text_in_rendered_output(template):
    email = render(Design.model_validate(template.design), THEME, {"first_name": "Amrit", "unsubscribe_url": "https://x.test/u"})
    for output in (email.html, email.text):
        assert not PLACEHOLDER_RE.search(output)
        assert "needs your input" not in output.lower()


def _png(img: Image.Image) -> bytes:
    out = BytesIO()
    img.save(out, "PNG")
    return out.getvalue()


def test_white_border_is_trimmed_before_crop():
    canvas = Image.new("RGB", (400, 200), (255, 255, 255))
    canvas.paste(Image.new("RGB", (200, 200), (30, 60, 200)), (100, 0))
    trimmed = trim_white_border(canvas)
    assert trimmed.size == (200, 200)
    with Image.open(BytesIO(prepare_image(_png(canvas), "work"))) as result:
        assert result.size == (800, 800)
        assert all(result.getpixel(p)[2] > 150 for p in ((2, 400), (797, 400)))  # no white side edges


@pytest.mark.parametrize("shape,ratio", [("hero", 1.5), ("work", 1.0), ("banner", 2.0)])
def test_crop_matches_slot_shape_without_stretching(shape, ratio):
    tall = Image.new("RGB", (300, 900), (10, 10, 10))
    result = crop_to_shape(tall, shape)
    assert round(result.width / result.height, 2) == ratio


def test_button_label_limit_is_24():
    Design.model_validate({"blocks": [{"id": "b", "type": "button", "label": "x" * 24}]})
    with pytest.raises(ValidationError):
        Design.model_validate({"blocks": [{"id": "b", "type": "button", "label": "x" * 25}]})


def test_empty_button_link_is_flagged_by_pre_send_check():
    pending = pending_fields(event(), Theme(brand_name="B"))
    assert {(p.reason, p.field) for p in pending} == {("link_needed", "url"), ("brand", "mailing_address")}


def test_social_icons_only_for_filled_links():
    footer = Design.model_validate({"blocks": [{"id": "f", "type": "footer", "surface": "dark"}]})
    themed = Theme(brand_name="B", social=(SocialIcon("instagram", "https://instagram.com/b", "https://cdn.test/ig.png"),))
    html = render(footer, themed).html
    assert html.count('alt="Instagram"') == 1 and "Facebook" not in html
    assert "<img" not in render(footer, Theme(brand_name="B", logo_on_dark=None)).html
    with Image.open(BytesIO(render_social_icon("instagram", "#C9AB81"))) as icon:
        assert icon.format == "PNG" and icon.size == (56, 56)


TARGET = ClickTarget("ws-1", "camp-1", "contact-1", "https://kdkaurgallery.com/work", "View work")


def test_signed_token_accepted_and_tampered_token_rejected():
    token = sign_click(TARGET, SECRET)
    assert verify_click(token, SECRET) == TARGET
    body, mac = token.split(".")
    assert verify_click(f"{body[:-2]}xx.{mac}", SECRET) is None
    assert verify_click(f"{body}.{mac[:-1]}A", SECRET) is None
    assert verify_click(token, "other-secret") is None
    assert verify_click("garbage", SECRET) is None


def test_redirect_target_is_only_the_signed_url():
    rewritten = track_links(
        '<a href="https://kdkaurgallery.com/work" target="_blank">View work</a>'
        '<a href="mailto:hi@kd.test">Mail</a><a href="https://x.test/u" data-unsubscribe="1">Unsubscribe</a>',
        base_url="https://app.test", secret=SECRET, workspace_id="ws-1", campaign_id="camp-1", contact_id="contact-1",
    )
    token = re.search(r'href="https://app.test/api/r/([^"]+)"', rewritten).group(1)
    assert verify_click(token, SECRET).url == "https://kdkaurgallery.com/work"
    assert 'href="mailto:hi@kd.test"' in rewritten and 'href="https://x.test/u"' in rewritten
    evil = sign_click(ClickTarget("w", "c", "k", "javascript:alert(1)", "x"), SECRET)
    assert verify_click(evil, SECRET) is None


class MemoryStore:
    def __init__(self) -> None:
        self.clicks: list[datetime] = []
        self.now = datetime(2027, 1, 1, tzinfo=timezone.utc)

    async def last_click(self, target: ClickTarget) -> datetime | None:
        return self.clicks[-1] if self.clicks else None

    async def add_click(self, target: ClickTarget) -> None:
        self.clicks.append(self.now)


def test_duplicate_clicks_within_10_seconds_count_once():
    store = MemoryStore()
    t0 = store.now
    assert asyncio.run(record_click(store, TARGET, t0))
    assert not asyncio.run(record_click(store, TARGET, t0 + timedelta(seconds=9)))
    store.now = t0 + timedelta(seconds=11)
    assert asyncio.run(record_click(store, TARGET, store.now))
    assert len(store.clicks) == 2
