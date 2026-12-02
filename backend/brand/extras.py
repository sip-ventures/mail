import json

from core import storage
from workspace.deps import WorkspaceCtx

# Brand settings with no column in brand_profiles live in a small JSON file in the workspace's private folder.
def _path(ws: WorkspaceCtx) -> str:
    return f"{ws.workspace_id}/brand/settings.json"


async def load_extras(ws: WorkspaceCtx) -> dict:
    raw = await storage.download(ws.token, _path(ws))
    return json.loads(raw) if raw else {}


async def save_extras(ws: WorkspaceCtx, extras: dict) -> None:
    await storage.upload(ws.token, _path(ws), json.dumps(extras).encode(), "application/json")
