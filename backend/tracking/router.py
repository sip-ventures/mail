from datetime import datetime, timezone
import logging

import httpx
from fastapi import APIRouter
from fastapi.responses import HTMLResponse, RedirectResponse

from core.config import settings
from tracking.clicks import record_click
from tracking.store import SupabaseClickStore
from tracking.tokens import verify_click

router = APIRouter(tags=["tracking"])
_store = SupabaseClickStore()
_INVALID = "<!doctype html><p style='font-family:sans-serif;padding:32px'>This link isn't valid.</p>"


@router.get("/r/{token}")
async def follow_link(token: str):
    target = verify_click(token, settings.tracking_secret)
    if target is None:
        return HTMLResponse(_INVALID, status_code=400)
    try:
        await record_click(_store, target, datetime.now(timezone.utc))
    except httpx.HTTPError:
        logging.getLogger(__name__).exception("click not recorded")  # the reader still reaches the link
    # Only ever the URL sealed inside a valid token, so this can't be used as an open redirect.
    return RedirectResponse(target.url, status_code=302)
