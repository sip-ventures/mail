import base64
import hashlib
import hmac
import json
from dataclasses import dataclass


@dataclass(frozen=True)
class ClickTarget:
    workspace_id: str
    campaign_id: str
    contact_id: str
    url: str
    label: str


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _unb64(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def _mac(body: str, secret: str) -> str:
    return _b64(hmac.new(secret.encode(), body.encode(), hashlib.sha256).digest())


def sign_click(target: ClickTarget, secret: str) -> str:
    payload = {"w": target.workspace_id, "c": target.campaign_id, "k": target.contact_id, "u": target.url, "l": target.label}
    body = _b64(json.dumps(payload, separators=(",", ":")).encode())
    return f"{body}.{_mac(body, secret)}"


def verify_click(token: str, secret: str) -> ClickTarget | None:
    """Returns the signed target, or None for anything tampered or malformed."""
    body, _, mac = token.partition(".")
    if not body or not mac or not hmac.compare_digest(mac, _mac(body, secret)):
        return None
    try:
        p = json.loads(_unb64(body))
        target = ClickTarget(p["w"], p["c"], p["k"], p["u"], p["l"])
    except (ValueError, KeyError, TypeError):
        return None
    return target if target.url.startswith("https://") else None
