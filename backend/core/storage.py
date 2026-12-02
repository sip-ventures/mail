from core.config import settings
from core.supabase import http_client, user_headers

BUCKET = "workspace-assets"


async def upload(token: str, path: str, data: bytes, content_type: str) -> None:
    headers = {**user_headers(token), "Content-Type": content_type, "x-upsert": "true"}
    response = await http_client.post(f"/storage/v1/object/{BUCKET}/{path}", headers=headers, content=data)
    response.raise_for_status()


async def download(token: str, path: str) -> bytes | None:
    response = await http_client.get(f"/storage/v1/object/authenticated/{BUCKET}/{path}", headers=user_headers(token))
    if response.status_code in (400, 404):
        return None
    response.raise_for_status()
    return response.content


async def list_names(token: str, folder: str) -> list[str]:
    body = {"prefix": f"{folder}/", "limit": 200}
    response = await http_client.post(f"/storage/v1/object/list/{BUCKET}", headers=user_headers(token), json=body)
    response.raise_for_status()
    return [item["name"] for item in response.json()]


async def remove(token: str, paths: list[str]) -> None:
    response = await http_client.request(
        "DELETE", f"/storage/v1/object/{BUCKET}", headers=user_headers(token), json={"prefixes": paths}
    )
    response.raise_for_status()


async def sign(token: str, paths: list[str], expires_in: int) -> dict[str, str]:
    body = {"expiresIn": expires_in, "paths": paths}
    response = await http_client.post(f"/storage/v1/object/sign/{BUCKET}", headers=user_headers(token), json=body)
    response.raise_for_status()
    return {
        item["path"]: f"{settings.supabase_url}/storage/v1{item['signedURL']}"
        for item in response.json()
        if item.get("signedURL")
    }
