from typing import Literal

from pydantic import BaseModel


class TemplateSummary(BaseModel):
    id: str
    name: str
    category: str | None
    is_system: bool
    block_count: int


class ButtonOverride(BaseModel):
    label: str | None = None
    url: str | None = None
    style: Literal["filled", "outline"] | None = None


class PreviewRequest(BaseModel):
    buttons: dict[str, ButtonOverride] = {}


class PendingOut(BaseModel):
    block_id: str
    field: str
    label: str
    reason: str


class ButtonOut(BaseModel):
    id: str
    label: str
    url: str | None
    style: str


class TemplatePreview(BaseModel):
    id: str
    name: str
    preview_text: str
    html: str
    text: str
    pending: list[PendingOut]
    buttons: list[ButtonOut]
    warnings: list[str]
