from pydantic import BaseModel


class LinkStats(BaseModel):
    url: str
    label: str
    unique_clickers: int
    total_clicks: int


class ContactClick(BaseModel):
    contact: str
    url: str
    label: str
    clicks: int


class CampaignReport(BaseModel):
    id: str
    name: str
    links: list[LinkStats]
    clickers: list[ContactClick]
