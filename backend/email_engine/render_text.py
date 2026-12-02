import re

from email_engine import schema as s
from email_engine.dates import format_date_range
from email_engine.escaping import plain
from email_engine.theme import Theme

Merge = dict[str, str] | None


def _image(img: s.ImageFields, m: Merge) -> list[str]:
    lines = [f"[Image: {plain(img.alt, m)}]"]
    if img.link:
        lines.append(plain(img.link, m))
    if img.caption or img.caption_right:
        lines.append(" · ".join(plain(c, m) for c in (img.caption, img.caption_right) if c))
    return lines


def _button(btn: s.ButtonFields, m: Merge) -> list[str]:
    return [f"{plain(btn.label, m)}: {plain(btn.url, m)}" if btn.url else plain(btn.label, m)]


def _block(b, theme: Theme, m: Merge) -> list[str]:
    match b.type:
        case "header":
            return [theme.brand_name, *[f"{plain(l.label, m)}: {plain(l.url, m)}" for l in b.links]]
        case "eyebrow":
            return [plain(b.text, m).upper()]
        case "heading":
            text = plain(b.text, m)
            return [text.upper() if b.level == 1 else text]
        case "text":
            return [plain(b.text, m)]
        case "bullet_list":
            mark = "✓" if b.marker == "check" else "-"
            return [f"{mark} {plain(item, m)}" for item in b.items]
        case "image":
            return _image(b, m)
        case "button":
            return _button(b, m)
        case "split":
            return [*_image(b.image, m), *[line for c in b.children for line in _block(c, theme, m)]]
        case "image_grid":
            return [line for img in b.images for line in _image(img, m)]
        case "divider":
            return ["-" * 24]
        case "spacer":
            return []
        case "quote":
            who = f" — {plain(b.attribution, m)}" if b.attribution else ""
            return [f"“{plain(b.text, m)}”{who}"]
        case "event_details":
            when = format_date_range(b.date_start, b.date_end)
            return ["When:", when, plain(b.time, m), f"Where: {plain(b.venue, m)}", f"Access: {plain(b.access, m)}", *_button(b.button, m)]
        case "footer":
            lines = [theme.sender_name or theme.brand_name]
            lines += [x for x in (theme.mailing_address, b.note) if x]
            lines += [f"{x.network.capitalize()}: {x.url}" for x in theme.social]
            lines.append(f"{b.unsubscribe_label}: {plain('{{unsubscribe_url}}', m)}")
            return [plain(line, m) for line in lines]
    raise ValueError(f"Unknown block type {b.type}")


def render_text(design: s.Design, theme: Theme, merge: Merge = None) -> str:
    chunks = ["\n".join(lines) for b in design.blocks if (lines := _block(b, theme, merge))]
    return re.sub(r"\n{3,}", "\n\n", "\n\n".join(chunks)).strip() + "\n"
