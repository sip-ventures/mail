from fastapi import APIRouter, Depends

from core.supabase import select_rows
from workspace.deps import WorkspaceCtx, current_workspace
from workspace.models import WorkspaceOut

router = APIRouter(prefix="/workspace", tags=["workspace"])


@router.get("", response_model=WorkspaceOut)
async def my_workspace(ws: WorkspaceCtx = Depends(current_workspace)) -> WorkspaceOut:
    profiles = await select_rows(ws.token, "profiles", {"select": "full_name", "id": f"eq.{ws.user.id}"})
    return WorkspaceOut(
        id=ws.workspace_id,
        name=ws.name,
        role=ws.role,
        email=ws.user.email,
        full_name=profiles[0]["full_name"] if profiles else None,
    )
