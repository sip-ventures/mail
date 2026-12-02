from dataclasses import dataclass

from email_engine.render_html import render_html
from email_engine.render_text import render_text
from email_engine.schema import Design
from email_engine.theme import Theme


@dataclass(frozen=True)
class RenderedEmail:
    html: str
    text: str


def render(design: Design, theme: Theme, merge: dict[str, str] | None = None) -> RenderedEmail:
    return RenderedEmail(html=render_html(design, theme, merge), text=render_text(design, theme, merge))
