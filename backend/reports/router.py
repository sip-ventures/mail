from fastapi import APIRouter, Depends

from core.supabase import select_rows
from reports.aggregate import build_reports
from reports.models import CampaignReport
from workspace.deps import WorkspaceCtx, current_workspace

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/clicks", response_model=list[CampaignReport])
async def click_reports(ws: WorkspaceCtx = Depends(current_workspace)) -> list[CampaignReport]:
    scope = {"workspace_id": f"eq.{ws.workspace_id}"}
    clicks = await select_rows(ws.token, "send_events", {"select": "campaign_id,contact_id,meta", "type": "eq.clicked", "campaign_id": "not.is.null", **scope})
    if not clicks:
        return []
    campaigns = await select_rows(ws.token, "campaigns", {"select": "id,name", "order": "created_at.desc", **scope})
    ids = ",".join(sorted({c["contact_id"] for c in clicks if c["contact_id"]}))
    people = await select_rows(ws.token, "contacts", {"select": "id,email,first_name,last_name", "id": f"in.({ids})", **scope}) if ids else []
    names = {p["id"]: " ".join(x for x in (p["first_name"], p["last_name"]) if x) or p["email"] for p in people}
    return build_reports(campaigns, clicks, names)
