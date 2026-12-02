import html
import re

from tracking.tokens import ClickTarget, sign_click

_LINK_RE = re.compile(r'<a href="([^"]*)"([^>]*)>(.*?)</a>', re.DOTALL)
_TAG_RE = re.compile(r"<[^>]+>")


def track_links(email_html: str, *, base_url: str, secret: str, workspace_id: str, campaign_id: str, contact_id: str) -> str:
    """Rewrite every https link to a signed per-recipient redirect; skips unsubscribe and mailto."""
    def rewrite(match: re.Match) -> str:
        url, attrs, inner = html.unescape(match.group(1)), match.group(2), match.group(3)
        if "data-unsubscribe" in attrs or not url.startswith("https://"):
            return match.group(0)
        label = html.unescape(_TAG_RE.sub("", inner)).strip() or _alt(inner) or url
        token = sign_click(ClickTarget(workspace_id, campaign_id, contact_id, url, label[:120]), secret)
        return f'<a href="{html.escape(f"{base_url}/api/r/{token}")}"{attrs}>{inner}</a>'

    return _LINK_RE.sub(rewrite, email_html)


def _alt(inner: str) -> str:
    found = re.search(r'alt="([^"]*)"', inner)
    return html.unescape(found.group(1)) if found else ""
