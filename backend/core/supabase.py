from typing import Any

import httpx

from core.config import settings

# Every call carries the user's own JWT, so Postgres and Storage RLS decide what is visible.
http_client = httpx.AsyncClient(base_url=settings.supabase_url, timeout=15.0)


def user_headers(token: str) -> dict[str, str]:
    return {"apikey": settings.supabase_anon_key, "Authorization": f"Bearer {token}"}


async def fetch_user(token: str) -> dict[str, Any] | None:
    response = await http_client.get("/auth/v1/user", headers=user_headers(token))
    return response.json() if response.status_code == 200 else None


async def select_rows(token: str, table: str, params: dict[str, str]) -> list[dict[str, Any]]:
    response = await http_client.get(f"/rest/v1/{table}", headers=user_headers(token), params=params)
    response.raise_for_status()
    return response.json()


async def update_rows(token: str, table: str, filters: dict[str, str], body: dict[str, Any]) -> list[dict[str, Any]]:
    headers = {**user_headers(token), "Prefer": "return=representation"}
    response = await http_client.patch(f"/rest/v1/{table}", headers=headers, params=filters, json=body)
    response.raise_for_status()
    return response.json()


async def close_client() -> None:
    await http_client.aclose()
