from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import ValidationError

from brand.service import build_theme
from core.supabase import select_rows
from email_engine.render import render
from email_engine.schema import Design
from templates.models import TemplatePreview, TemplateSummary
from workspace.deps import WorkspaceCtx, current_workspace

router = APIRouter(prefix="/templates", tags=["templates"])

PREVIEW_MERGE = {"first_name": "Amrit", "unsubscribe_url": "#unsubscribe"}


def _design(row: dict) -> Design | None:
    try:
        design = Design.model_validate(row.get("design_json") or {})
    except ValidationError:
        return None
    return design if design.blocks else None


@router.get("", response_model=list[TemplateSummary])
async def list_templates(ws: WorkspaceCtx = Depends(current_workspace)) -> list[TemplateSummary]:
    rows = await select_rows(ws.token, "templates", {"select": "id,name,category,is_system,design_json", "order": "created_at.asc,name.asc"})
    return [
        TemplateSummary(id=r["id"], name=r["name"], category=r["category"], is_system=r["is_system"], block_count=len(design.blocks))
        for r in rows
        if (design := _design(r))
    ]


@router.get("/{template_id}/preview", response_model=TemplatePreview)
async def preview_template(template_id: UUID, ws: WorkspaceCtx = Depends(current_workspace)) -> TemplatePreview:
    rows = await select_rows(ws.token, "templates", {"select": "id,name,design_json", "id": f"eq.{template_id}"})
    design = _design(rows[0]) if rows else None
    if design is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Template not found")
    theme, _ = await build_theme(ws)
    email = render(design, theme, PREVIEW_MERGE)
    return TemplatePreview(id=rows[0]["id"], name=rows[0]["name"], preview_text=design.preview_text, html=email.html, text=email.text)
