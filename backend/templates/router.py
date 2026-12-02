from dataclasses import asdict
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import ValidationError

from brand.service import load_bundle
from core.supabase import select_rows
from email_engine.image_slots import with_image_urls
from email_engine.overrides import apply_button_overrides
from email_engine.pending import buttons_of, pending_fields
from email_engine.render import render
from email_engine.schema import Design
from images.service import prepare_design_images
from templates.models import PreviewRequest, TemplatePreview, TemplateSummary
from workspace.deps import WorkspaceCtx, current_workspace

router = APIRouter(prefix="/templates", tags=["templates"])

PREVIEW_MERGE = {"first_name": "Amrit", "unsubscribe_url": "https://example.com/unsubscribe"}
IMAGE_WARNING = "Some images couldn't be prepared, so they're shown uncropped."


def _visible(ws: WorkspaceCtx) -> dict[str, str]:
    return {"or": f"(is_system.eq.true,workspace_id.eq.{ws.workspace_id})"}


def _design(row: dict) -> Design | None:
    try:
        design = Design.model_validate(row.get("design_json") or {})
    except ValidationError:
        return None
    return design if design.blocks else None


@router.get("", response_model=list[TemplateSummary])
async def list_templates(ws: WorkspaceCtx = Depends(current_workspace)) -> list[TemplateSummary]:
    params = {"select": "id,name,category,is_system,design_json", "order": "created_at.asc,name.asc", **_visible(ws)}
    rows = await select_rows(ws.token, "templates", params)
    return [
        TemplateSummary(id=r["id"], name=r["name"], category=r["category"], is_system=r["is_system"], block_count=len(d.blocks))
        for r in rows
        if (d := _design(r))
    ]


@router.post("/{template_id}/preview", response_model=TemplatePreview)
async def preview_template(template_id: UUID, body: PreviewRequest, ws: WorkspaceCtx = Depends(current_workspace)) -> TemplatePreview:
    params = {"select": "id,name,design_json", "id": f"eq.{template_id}", **_visible(ws)}
    rows = await select_rows(ws.token, "templates", params)
    if not rows or _design(rows[0]) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Template not found")
    overrides = {k: v.model_dump(exclude_none=True) for k, v in body.buttons.items()}
    try:
        design = apply_button_overrides(rows[0]["design_json"], overrides)
    except ValidationError as error:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, error.errors()[0]["msg"].removeprefix("Value error, "))
    bundle = await load_bundle(ws)
    mapping, images_ok = await prepare_design_images(ws, design)
    email = render(with_image_urls(design, mapping), bundle.theme, PREVIEW_MERGE)
    return TemplatePreview(
        id=rows[0]["id"], name=rows[0]["name"], preview_text=design.preview_text, html=email.html, text=email.text,
        pending=[asdict(p) for p in pending_fields(design, bundle.theme)], buttons=buttons_of(design),
        warnings=[*bundle.warnings, *([] if images_ok else [IMAGE_WARNING])],
    )
