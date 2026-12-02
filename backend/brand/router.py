import uuid
from io import BytesIO

import httpx
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from PIL import Image, UnidentifiedImageError

from brand.extras import save_extras
from brand.models import BrandOut, BrandSettings
from brand.service import STORAGE_WARNING, load_bundle, social_links
from core import storage
from core.supabase import update_rows
from workspace.deps import WorkspaceCtx, current_workspace

router = APIRouter(prefix="/brand", tags=["brand"])

MAX_LOGO_BYTES = 2 * 1024 * 1024
LOGO_FORMATS = {"PNG": ("png", "image/png"), "JPEG": ("jpg", "image/jpeg"), "WEBP": ("webp", "image/webp")}
COLUMNS = ("display_name", "sender_name", "reply_to_email", "mailing_address", "primary_color", "secondary_color")


async def _brand_out(ws: WorkspaceCtx, extra_warnings: list[str] | None = None) -> BrandOut:
    b = await load_bundle(ws)
    theme, extras = b.theme, b.extras
    return BrandOut(
        display_name=theme.brand_name,
        sender_name=b.brand.get("sender_name"),
        reply_to_email=b.brand.get("reply_to_email"),
        mailing_address=b.brand.get("mailing_address"),
        text_color=theme.text,
        primary_color=theme.primary,
        secondary_color=theme.soft,
        display_font=theme.display_font,
        wordmark_dark_band=extras.get("wordmark_dark_band") or {"swatch": "light"},
        wordmark_light_band=extras.get("wordmark_light_band") or {"swatch": "dark"},
        social=social_links(b.brand, extras),
        logo_url=b.urls.get("logo"),
        wordmark_on_dark_url=b.urls.get("on-dark"),
        wordmark_on_light_url=b.urls.get("on-light"),
        warnings=[*(extra_warnings or []), *b.warnings],
    )


async def _update(ws: WorkspaceCtx, body: dict) -> None:
    rows = await update_rows(ws.token, "brand_profiles", {"workspace_id": f"eq.{ws.workspace_id}"}, body)
    if not rows:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "You can't change this workspace's brand")


@router.get("", response_model=BrandOut)
async def read_brand(ws: WorkspaceCtx = Depends(current_workspace)) -> BrandOut:
    return await _brand_out(ws)


@router.put("", response_model=BrandOut)
async def save_brand(body: BrandSettings, ws: WorkspaceCtx = Depends(current_workspace)) -> BrandOut:
    data = body.model_dump(mode="json")
    social = data.pop("social")
    await _update(ws, {**{k: data[k] for k in COLUMNS}, "website_url": social.pop("website")})
    try:
        await save_extras(ws, {
            "text_color": data["text_color"], "display_font": data["display_font"], "social": social,
            "wordmark_dark_band": data["wordmark_dark_band"], "wordmark_light_band": data["wordmark_light_band"],
        })
    except httpx.HTTPError:
        return await _brand_out(ws, ["Your main brand details were saved, but colours, font and social links couldn't be stored. Please save again."])
    return await _brand_out(ws)


@router.post("/logo", response_model=BrandOut)
async def upload_logo(file: UploadFile = File(...), ws: WorkspaceCtx = Depends(current_workspace)) -> BrandOut:
    data = await file.read(MAX_LOGO_BYTES + 1)
    if len(data) > MAX_LOGO_BYTES:
        raise HTTPException(status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, "Logo must be 2 MB or smaller")
    try:
        with Image.open(BytesIO(data)) as image:
            fmt, (width, height) = image.format, image.size
    except UnidentifiedImageError:
        fmt = None
    if fmt not in LOGO_FORMATS:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Logo must be a PNG, JPG or WebP image")
    ext, mime = LOGO_FORMATS[fmt]
    previous = (await load_bundle(ws)).brand.get("logo_url")
    path = f"{ws.workspace_id}/brand/logo-{uuid.uuid4().hex[:8]}-{width}x{height}.{ext}"
    try:
        await storage.upload(ws.token, path, data, mime)
    except httpx.HTTPError:
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, STORAGE_WARNING)
    await _update(ws, {"logo_url": path})
    await _remove_quietly(ws, previous)
    return await _brand_out(ws)


@router.delete("/logo", response_model=BrandOut)
async def remove_logo(ws: WorkspaceCtx = Depends(current_workspace)) -> BrandOut:
    previous = (await load_bundle(ws)).brand.get("logo_url")
    await _update(ws, {"logo_url": None})
    await _remove_quietly(ws, previous)
    return await _brand_out(ws)


async def _remove_quietly(ws: WorkspaceCtx, path: str | None) -> None:
    # An orphaned old file must never turn a saved change into an error.
    if path:
        try:
            await storage.remove(ws.token, [path])
        except httpx.HTTPError:
            pass
