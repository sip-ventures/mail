from typing import Annotated, Literal

from pydantic import BaseModel, Field, model_validator

from email_engine.theme import DISPLAY_FONTS

HexColor = Annotated[str, Field(pattern=r"^#[0-9A-Fa-f]{6}$")]
HttpsUrl = Annotated[str, Field(pattern=r"^https://[^\s]+\.[^\s]+$", max_length=300)]
Email = Annotated[str, Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=200)]
DisplayFont = Literal[DISPLAY_FONTS]  # type: ignore[valid-type]


class WordmarkBand(BaseModel):
    swatch: Literal["gold", "dark", "light", "custom"]
    custom: HexColor | None = None

    @model_validator(mode="after")
    def _custom_needs_colour(self) -> "WordmarkBand":
        if self.swatch == "custom" and not self.custom:
            raise ValueError("Pick a custom colour")
        return self


class SocialLinks(BaseModel):
    instagram: HttpsUrl | None = None
    facebook: HttpsUrl | None = None
    tiktok: HttpsUrl | None = None
    youtube: HttpsUrl | None = None
    linkedin: HttpsUrl | None = None
    x: HttpsUrl | None = None
    pinterest: HttpsUrl | None = None
    website: HttpsUrl | None = None


class BrandSettings(BaseModel):
    display_name: Annotated[str, Field(min_length=1, max_length=80)]
    sender_name: Annotated[str, Field(max_length=80)] | None = None
    reply_to_email: Email | None = None
    mailing_address: Annotated[str, Field(max_length=300)] | None = None
    text_color: HexColor
    primary_color: HexColor
    secondary_color: HexColor
    display_font: DisplayFont
    wordmark_dark_band: WordmarkBand = WordmarkBand(swatch="light")
    wordmark_light_band: WordmarkBand = WordmarkBand(swatch="dark")
    social: SocialLinks = SocialLinks()


class BrandOut(BrandSettings):
    logo_url: str | None
    wordmark_on_dark_url: str | None
    wordmark_on_light_url: str | None
    warnings: list[str]
