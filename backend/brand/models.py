import re
from typing import Annotated

from pydantic import BaseModel, Field

HexColor = Annotated[str, Field(pattern=r"^#[0-9A-Fa-f]{6}$")]


class BrandUpdate(BaseModel):
    display_name: Annotated[str, Field(min_length=1, max_length=80)]
    primary_color: HexColor
    secondary_color: HexColor

    def cleaned(self) -> dict[str, str]:
        return {
            "display_name": re.sub(r"\s+", " ", self.display_name).strip(),
            "primary_color": self.primary_color.upper(),
            "secondary_color": self.secondary_color.upper(),
        }


class BrandOut(BaseModel):
    display_name: str
    primary_color: str
    secondary_color: str
    logo_url: str | None
    wordmark_on_dark_url: str | None
    wordmark_on_light_url: str | None
