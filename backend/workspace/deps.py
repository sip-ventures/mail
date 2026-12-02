from dataclasses import dataclass

from fastapi import Depends, HTTPException, status

from core.auth import CurrentUser, current_user
from core.supabase import select_rows


@dataclass(frozen=True)
class WorkspaceCtx:
    user: CurrentUser
    workspace_id: str
    name: str
    role: str

    @property
    def token(self) -> str:
        return self.user.token


# The workspace always comes from the signed-in user's membership, never from the request.
async def current_workspace(user: CurrentUser = Depends(current_user)) -> WorkspaceCtx:
    memberships = await select_rows(
        user.token,
        "workspace_members",
        {"select": "role,workspaces(id,name)", "user_id": f"eq.{user.id}", "order": "created_at.asc", "limit": "1"},
    )
    if not memberships or not memberships[0].get("workspaces"):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "No workspace found for this account")
    workspace = memberships[0]["workspaces"]
    return WorkspaceCtx(user=user, workspace_id=workspace["id"], name=workspace["name"], role=memberships[0]["role"])
