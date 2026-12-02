"""Fill the existing empty system template rows with the 3 Studio Mail designs (idempotent).

Run from /app/backend: python -m scripts.seed_system_templates
"""
import asyncio
import os

import httpx

from email_engine.library.registry import SYSTEM_TEMPLATES
from email_engine.schema import Design


async def main() -> None:
    url = os.environ["SUPABASE_URL"].rstrip("/")
    key = os.environ["SUPABASE_SERVICE_ROLE_KEY"]
    headers = {"apikey": key, "Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    async with httpx.AsyncClient(base_url=f"{url}/rest/v1", headers=headers, timeout=15) as client:
        rows = (await client.get("/templates", params={"select": "id,name", "is_system": "eq.true"})).json()
        by_name = {row["name"]: row["id"] for row in rows}
        for template in SYSTEM_TEMPLATES:
            Design.model_validate(template.design)
            row_id = by_name.get(template.name) or by_name.get(template.replaces)
            if row_id is None:
                raise SystemExit(f"No system row found for {template.name!r}; refusing to create a duplicate")
            body = {"name": template.name, "category": template.category, "tags": template.tags, "design_json": template.design}
            response = await client.patch("/templates", params={"id": f"eq.{row_id}"}, json=body)
            response.raise_for_status()
            print(f"updated {template.name} ({row_id})")


if __name__ == "__main__":
    asyncio.run(main())
