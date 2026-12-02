import uuid
from io import BytesIO

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from PIL import Image, UnidentifiedImageError

from brand.models import BrandOut, BrandUpdate
from brand.service import build_theme, get_brand
from core import storage
from core.supabase import update_rows
from workspace.deps import WorkspaceCtx, current_workspace

router = APIRouter(prefix="/brand", tags=["brand"])

MAX_LOGO_BYTES = 2 * 1024 * 1024
LOGO_FORMATS = {"PNG": ("png", "image/png"), "JPEG": ("jpg", "image/jpeg"), "WEBP": ("webp", "image/webp")}


async def _brand_out(ws: WorkspaceCtx) -> BrandOut:
    brand = await get_brand(ws)
    theme, urls = await build_theme(ws, brand)
    return BrandOut(
        display_name=theme.brand_name,
        primary_color=theme.primary,
        secondary_color=theme.soft,
        logo_url=urls.get("logo"),
        wordmark_on_dark_url=urls.get("on-dark"),
        wordmark_on_light_url=urls.get("on-light"),
    )


async def _set_logo(ws: WorkspaceCtx, path: str | None) -> None:
    rows = await update_rows(ws.token, "brand_profiles", {"workspace_id": f"eq.{ws.workspace_id}"}, {"logo_url": path})
    if not rows:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "You can't change this workspace's brand")


@router.get("", response_model=BrandOut)
async def read_brand(ws: WorkspaceCtx = Depends(current_workspace)) -> BrandOut:
    return await _brand_out(ws)


@router.put("", response_model=BrandOut)
async def save_brand(body: BrandUpdate, ws: WorkspaceCtx = Depends(current_workspace)) -> BrandOut:
    rows = await update_rows(ws.token, "brand_profiles", {"workspace_id": f"eq.{ws.workspace_id}"}, body.cleaned())
    if not rows:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "You can't change this workspace's brand")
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
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Logo must be a PNG, JPG or WebP image")
    if fmt not in LOGO_FORMATS:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Logo must be a PNG, JPG or WebP image")
    ext, mime = LOGO_FORMATS[fmt]
    previous = (await get_brand(ws)).get("logo_url")
    path = f"{ws.workspace_id}/brand/logo-{uuid.uuid4().hex[:8]}-{width}x{height}.{ext}"
    await storage.upload(ws.token, path, data, mime)
    await _set_logo(ws, path)
    if previous:
        await storage.remove(ws.token, [previous])
    return await _brand_out(ws)


@router.delete("/logo", response_model=BrandOut)
async def remove_logo(ws: WorkspaceCtx = Depends(current_workspace)) -> BrandOut:
    previous = (await get_brand(ws)).get("logo_url")
    await _set_logo(ws, None)
    if previous:
        await storage.remove(ws.token, [previous])
    return await _brand_out(ws)
