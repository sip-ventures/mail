from fastapi import APIRouter, Depends, HTTPException, status

from core.auth import CurrentUser, current_user
from core.supabase import select_rows
from workspace.models import WorkspaceOut

router = APIRouter(prefix="/workspace", tags=["workspace"])


@router.get("", response_model=WorkspaceOut)
async def my_workspace(user: CurrentUser = Depends(current_user)) -> WorkspaceOut:
    memberships = await select_rows(
        user.token,
        "workspace_members",
        {
            "select": "role,workspaces(id,name)",
            "user_id": f"eq.{user.id}",
            "order": "created_at.asc",
            "limit": "1",
        },
    )
    if not memberships or not memberships[0].get("workspaces"):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "No workspace found for this account")
    profiles = await select_rows(user.token, "profiles", {"select": "full_name", "id": f"eq.{user.id}"})
    workspace = memberships[0]["workspaces"]
    return WorkspaceOut(
        id=workspace["id"],
        name=workspace["name"],
        role=memberships[0]["role"],
        email=user.email,
        full_name=profiles[0]["full_name"] if profiles else None,
    )
