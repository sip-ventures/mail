from dataclasses import dataclass

from email_engine import schema as s
from email_engine.theme import Theme

FIELD_LABELS = {
    "text": "Text", "label": "Button text", "date_start": "Event date", "time": "Event time",
    "venue": "Venue", "access": "Access note", "items": "List", "url": "Image",
}


@dataclass(frozen=True)
class PendingField:
    block_id: str
    field: str
    label: str
    reason: str  # "sample" | "link_needed" | "brand"


def _buttons(design: s.Design) -> list[tuple[str, s.ButtonFields]]:
    found: list[tuple[str, s.ButtonFields]] = []
    for b in design.all_blocks():
        if isinstance(b, s.ButtonBlock):
            found.append((b.id, b))
        elif isinstance(b, s.EventDetailsBlock):
            found.append((b.id, b.button))
    return found


def pending_fields(design: s.Design, theme: Theme) -> list[PendingField]:
    """Pre-send check: everything that must be filled in before this email can be sent."""
    out = []
    for entry in design.sample_fields:
        block_id, _, field = entry.partition(".")
        out.append(PendingField(block_id, field, FIELD_LABELS.get(field, field.replace("_", " ").capitalize()), "sample"))
    out += [PendingField(bid, "url", f'Link for "{btn.label}"', "link_needed") for bid, btn in _buttons(design) if not btn.url]
    if not theme.mailing_address:
        out.append(PendingField("brand", "mailing_address", "Mailing address (Brand settings)", "brand"))
    return out


def buttons_of(design: s.Design) -> list[dict]:
    return [{"id": bid, "label": btn.label, "url": btn.url, "style": btn.style} for bid, btn in _buttons(design)]
