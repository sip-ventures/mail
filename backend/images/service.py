import asyncio
import hashlib

import httpx
from PIL import UnidentifiedImageError

from core import storage
from email_engine.image_slots import image_slots
from email_engine.schema import Design
from images.processor import prepare_image
from workspace.deps import WorkspaceCtx

SIGNED_URL_SECONDS = 7 * 24 * 3600
_fetcher = httpx.AsyncClient(timeout=15.0, follow_redirects=True, headers={"User-Agent": "Mozilla/5.0 (StudioMail image preparer)"})


def _name(url: str, shape: str) -> str:
    return f"{hashlib.sha1(f'{url}|{shape}'.encode()).hexdigest()[:16]}-{shape}.jpg"


async def _prepare(ws: WorkspaceCtx, folder: str, url: str, shape: str) -> bool:
    try:
        response = await _fetcher.get(url)
        response.raise_for_status()
        data = prepare_image(response.content, shape)
    except (httpx.HTTPError, UnidentifiedImageError, OSError):
        return False
    await storage.upload(ws.token, f"{folder}/{_name(url, shape)}", data, "image/jpeg")
    return True


async def prepare_design_images(ws: WorkspaceCtx, design: Design) -> tuple[dict[tuple[str, str], str], bool]:
    """Crop every image to its slot (cached in storage). Returns ({(url, shape): signed url}, all_ok)."""
    folder = f"{ws.workspace_id}/images"
    keys = {(img.url, img.shape) for img in image_slots(design)}
    existing = set(await storage.list_names(ws.token, folder))
    missing = [k for k in keys if _name(*k) not in existing]
    results = await asyncio.gather(*(_prepare(ws, folder, url, shape) for url, shape in missing))
    ready = [k for k in keys if k not in missing] + [k for k, ok in zip(missing, results) if ok]
    signed = await storage.sign(ws.token, [f"{folder}/{_name(*k)}" for k in ready], SIGNED_URL_SECONDS) if ready else {}
    mapping = {k: signed[f"{folder}/{_name(*k)}"] for k in ready if f"{folder}/{_name(*k)}" in signed}
    return mapping, len(mapping) == len(keys)
