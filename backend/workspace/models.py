from pydantic import BaseModel


class WorkspaceOut(BaseModel):
    id: str
    name: str
    role: str
    email: str
    full_name: str | None
