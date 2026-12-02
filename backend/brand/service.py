import hashlib
from dataclasses import dataclass, field, replace

import httpx

from brand.extras import load_extras
from brand.icons import NETWORKS, render_social_icon
from brand.wordmark import render_wordmark
from core import storage
from core.supabase import select_rows
from email_engine.theme import LogoImage, SocialIcon, Theme, theme_from_brand
from workspace.deps import WorkspaceCtx

SIGNED_URL_SECONDS = 7 * 24 * 3600
LOGO_WIDTH = 180
LOGO_WARNING = "Your logo couldn't be loaded, so emails show your wordmark for now."
STORAGE_WARNING = "Brand images couldn't be prepared right now, so emails show your brand name as text. Try again in a moment."


@dataclass
class BrandBundle:
    brand: dict
    extras: dict
    theme: Theme
    urls: dict[str, str] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)


def _size_from_name(name: str) -> tuple[int, int]:
    width, height = name.rsplit("-", 1)[1].split(".")[0].split("x")
    return int(width), int(height)


def band_color(band: dict | None, default: str, theme: Theme) -> str:
    band = band or {"swatch": default}
    return {"gold": theme.primary, "dark": theme.dark, "light": "#FFFFFF"}.get(band["swatch"]) or band.get("custom") or theme.dark


def social_links(brand: dict, extras: dict) -> dict[str, str]:
    links = {**(extras.get("social") or {}), "website": brand.get("website_url")}
    return {n: links[n] for n in NETWORKS if links.get(n)}


async def _ensure_assets(ws: WorkspaceCtx, theme: Theme, on_dark: str, on_light: str, networks: list[str]) -> dict[str, str]:
    """Generate any missing wordmark and social icon PNGs; returns {asset key: storage path}."""
    folder = f"{ws.workspace_id}/brand"
    names = await storage.list_names(ws.token, folder)
    key = hashlib.sha1(f"{theme.brand_name}|{on_dark}|{on_light}".encode()).hexdigest()[:10]
    paths: dict[str, str] = {}
    for variant, color in (("on-dark", on_dark), ("on-light", on_light)):
        name = next((n for n in names if n.startswith(f"wordmark-{key}-{variant}-")), None)
        if name is None:
            png, width, height = render_wordmark(theme.brand_name, color)
            name = f"wordmark-{key}-{variant}-{width}x{height}.png"
            await storage.upload(ws.token, f"{folder}/{name}", png, "image/png")
        paths[variant] = f"{folder}/{name}"
    for network in networks:
        name = f"social-{network}-{theme.primary[1:].lower()}.png"
        if name not in names:
            await storage.upload(ws.token, f"{folder}/{name}", render_social_icon(network, theme.primary), "image/png")
        paths[f"social-{network}"] = f"{folder}/{name}"
    stale = [f"{folder}/{n}" for n in names if n.startswith("wordmark-") and not n.startswith(f"wordmark-{key}-")]
    if stale:
        await storage.remove(ws.token, stale)
    return paths


async def load_bundle(ws: WorkspaceCtx) -> BrandBundle:
    rows = await select_rows(ws.token, "brand_profiles", {"select": "*", "workspace_id": f"eq.{ws.workspace_id}"})
    brand = rows[0] if rows else {}
    extras = await load_extras(ws)
    bundle = BrandBundle(brand, extras, theme_from_brand(brand, extras, ws.name))
    try:
        await _attach_images(ws, bundle)
    except httpx.HTTPError:
        bundle.warnings.append(STORAGE_WARNING)
    return bundle


async def _attach_images(ws: WorkspaceCtx, b: BrandBundle) -> None:
    theme = b.theme
    links = social_links(b.brand, b.extras)
    on_dark = band_color(b.extras.get("wordmark_dark_band"), "light", theme)
    on_light = band_color(b.extras.get("wordmark_light_band"), "dark", theme)
    paths = await _ensure_assets(ws, theme, on_dark, on_light, list(links))
    logo_path = b.brand.get("logo_url")
    signed = await storage.sign(ws.token, [*paths.values(), *([logo_path] if logo_path else [])], SIGNED_URL_SECONDS)
    b.urls = {k: signed[p] for k, p in paths.items() if p in signed}
    icons = tuple(SocialIcon(n, url, b.urls[f"social-{n}"]) for n, url in links.items() if f"social-{n}" in b.urls)

    def mark(variant: str) -> LogoImage | None:
        if variant not in b.urls:
            return None
        width, height = _size_from_name(paths[variant])
        return LogoImage(b.urls[variant], width, height)

    on_dark_logo, on_light_logo = mark("on-dark"), mark("on-light")
    if logo_path and logo_path in signed:
        width, height = _size_from_name(logo_path)
        on_dark_logo = on_light_logo = LogoImage(signed[logo_path], LOGO_WIDTH, round(LOGO_WIDTH * height / width))
        b.urls["logo"] = signed[logo_path]
    elif logo_path:
        b.warnings.append(LOGO_WARNING)
    b.theme = replace(theme, logo_on_dark=on_dark_logo, logo_on_light=on_light_logo, social=icons)
