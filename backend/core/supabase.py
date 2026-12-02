from typing import Any

import httpx

from core.config import settings

# Every call carries the user's own JWT, so Postgres RLS decides what is visible.
_client = httpx.AsyncClient(base_url=settings.supabase_url, timeout=10.0)


def _headers(token: str) -> dict[str, str]:
    return {"apikey": settings.supabase_anon_key, "Authorization": f"Bearer {token}"}


async def fetch_user(token: str) -> dict[str, Any] | None:
    response = await _client.get("/auth/v1/user", headers=_headers(token))
    return response.json() if response.status_code == 200 else None


async def select_rows(token: str, table: str, params: dict[str, str]) -> list[dict[str, Any]]:
    response = await _client.get(f"/rest/v1/{table}", headers=_headers(token), params=params)
    response.raise_for_status()
    return response.json()


async def close_client() -> None:
    await _client.aclose()
