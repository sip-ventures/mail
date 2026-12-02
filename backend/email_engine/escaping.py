import html
import re

MERGE_FIELDS = ("first_name", "unsubscribe_url")
_TAG_RE = re.compile(r"<[^>]*>")


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def merge(value: str, values: dict[str, str] | None, *, escape: bool) -> str:
    """Escape user text (HTML only), then fill known merge fields; unknown {{tags}} stay literal."""
    out = esc(value) if escape else _TAG_RE.sub("", value)
    for field in MERGE_FIELDS:
        token = "{{" + field + "}}"
        if values is not None and field in values:
            replacement = esc(values[field]) if escape else _TAG_RE.sub("", values[field])
            out = out.replace(token, replacement)
    return out


def rich(value: str, values: dict[str, str] | None) -> str:
    return merge(value, values, escape=True).replace("\n", "<br>")


def href(url: str, values: dict[str, str] | None) -> str:
    return merge(url, values, escape=True)


def plain(value: str, values: dict[str, str] | None) -> str:
    return merge(value, values, escape=False)
