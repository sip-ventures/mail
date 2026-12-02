from datetime import datetime, timedelta, timezone


from core.config import settings
from core.supabase import http_client
from tracking.clicks import DEDUP_WINDOW
from tracking.tokens import ClickTarget

# Click redirects come from anonymous recipients, so only this store uses the service role.
_HEADERS = {
    "apikey": settings.supabase_service_role_key,
    "Authorization": f"Bearer {settings.supabase_service_role_key}",
}


class SupabaseClickStore:
    async def last_click(self, target: ClickTarget) -> datetime | None:
        since = (datetime.now(timezone.utc) - DEDUP_WINDOW - timedelta(seconds=1)).isoformat()
        params = {
            "select": "created_at", "type": "eq.clicked", "workspace_id": f"eq.{target.workspace_id}",
            "campaign_id": f"eq.{target.campaign_id}", "contact_id": f"eq.{target.contact_id}",
            "meta->>url": f"eq.{target.url}", "created_at": f"gte.{since}", "order": "created_at.desc", "limit": "1",
        }
        response = await http_client.get("/rest/v1/send_events", headers=_HEADERS, params=params)
        response.raise_for_status()
        rows = response.json()
        return datetime.fromisoformat(rows[0]["created_at"]) if rows else None

    async def add_click(self, target: ClickTarget) -> None:
        body = {
            "workspace_id": target.workspace_id, "campaign_id": target.campaign_id, "contact_id": target.contact_id,
            "type": "clicked", "meta": {"url": target.url, "link_label": target.label},
        }
        response = await http_client.post("/rest/v1/send_events", headers=_HEADERS, json=body)
        response.raise_for_status()

