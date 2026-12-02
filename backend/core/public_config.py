from fastapi import APIRouter
from pydantic import BaseModel

from core.config import settings

router = APIRouter(prefix="/config", tags=["config"])


class PublicConfig(BaseModel):
    supabase_url: str
    supabase_anon_key: str


# Serves only the public anon key so the browser never needs a key of its own.
@router.get("", response_model=PublicConfig)
async def public_config() -> PublicConfig:
    return PublicConfig(supabase_url=settings.supabase_url, supabase_anon_key=settings.supabase_anon_key)
