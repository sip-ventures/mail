from pydantic import BaseModel


class TemplateSummary(BaseModel):
    id: str
    name: str
    category: str | None
    is_system: bool
    block_count: int


class TemplatePreview(BaseModel):
    id: str
    name: str
    preview_text: str
    html: str
    text: str
