import hashlib
from dataclasses import replace

from core import storage
from core.supabase import select_rows
from brand.wordmark import render_wordmark
from email_engine.theme import LogoImage, Theme, theme_from_brand
from workspace.deps import WorkspaceCtx

SIGNED_URL_SECONDS = 7 * 24 * 3600
LOGO_WIDTH = 180
VARIANTS = ("on-dark", "on-light")


def _folder(ws: WorkspaceCtx) -> str:
    return f"{ws.workspace_id}/brand"


def _size_from_name(name: str) -> tuple[int, int]:
    width, height = name.rsplit("-", 1)[1].split(".")[0].split("x")
    return int(width), int(height)


async def get_brand(ws: WorkspaceCtx) -> dict:
    rows = await select_rows(ws.token, "brand_profiles", {"select": "*", "workspace_id": f"eq.{ws.workspace_id}"})
    return rows[0] if rows else {}


async def ensure_wordmarks(ws: WorkspaceCtx, theme: Theme) -> dict[str, str]:
    """Returns {variant: storage path}; regenerates when brand name or colours change."""
    key = hashlib.sha1(f"{theme.brand_name}|{theme.primary}|{theme.dark}".encode()).hexdigest()[:10]
    folder = _folder(ws)
    names = await storage.list_names(ws.token, folder)
    found = {v: n for n in names for v in VARIANTS if n.startswith(f"wordmark-{key}-{v}-")}
    if len(found) < len(VARIANTS):
        for variant, color in zip(VARIANTS, (theme.primary, theme.dark)):
            png, width, height = render_wordmark(theme.brand_name, color)
            found[variant] = f"wordmark-{key}-{variant}-{width}x{height}.png"
            await storage.upload(ws.token, f"{folder}/{found[variant]}", png, "image/png")
        stale = [f"{folder}/{n}" for n in names if n.startswith("wordmark-") and not n.startswith(f"wordmark-{key}-")]
        if stale:
            await storage.remove(ws.token, stale)
    return {variant: f"{folder}/{name}" for variant, name in found.items()}


async def build_theme(ws: WorkspaceCtx, brand: dict | None = None) -> tuple[Theme, dict[str, str]]:
    """Theme with signed logo URLs, plus the signed URLs of logo and wordmarks for display."""
    brand = brand if brand is not None else await get_brand(ws)
    theme = theme_from_brand(brand, ws.name)
    wordmarks = await ensure_wordmarks(ws, theme)
    logo_path = brand.get("logo_url")
    signed = await storage.sign(ws.token, [*wordmarks.values(), *([logo_path] if logo_path else [])], SIGNED_URL_SECONDS)
    urls = {variant: signed.get(path, "") for variant, path in wordmarks.items()}
    if logo_path and logo_path in signed:
        width, height = _size_from_name(logo_path)
        logo = LogoImage(url=signed[logo_path], width=LOGO_WIDTH, height=round(LOGO_WIDTH * height / width))
        urls["logo"] = signed[logo_path]
        return replace(theme, logo_on_dark=logo, logo_on_light=logo), urls

    def mark(variant: str) -> LogoImage | None:
        if not urls.get(variant):
            return None
        width, height = _size_from_name(wordmarks[variant])
        return LogoImage(url=urls[variant], width=width, height=height)

    return replace(theme, logo_on_dark=mark("on-dark"), logo_on_light=mark("on-light")), urls
