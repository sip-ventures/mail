import re
from datetime import date
from typing import Annotated, Literal, Union

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, model_validator

MERGE_URL_FIELDS = ("{{unsubscribe_url}}",)
_URL_RE = re.compile(r"^(https://|mailto:)\S+$", re.IGNORECASE)
BUTTON_LABEL_MAX = 24


def _check_url(value: str) -> str:
    value = value.strip()
    if value in MERGE_URL_FIELDS or _URL_RE.match(value):
        return value
    raise ValueError("Link must start with https:// or mailto:")


SafeUrl = Annotated[str, AfterValidator(_check_url)]
Surface = Literal["background", "soft", "dark", "primary"]
Align = Literal["left", "center"]
Shape = Literal["hero", "work", "banner"]
SHAPE_RATIO: dict[str, float] = {"hero": 3 / 2, "work": 1.0, "banner": 2.0}
ShortText = Annotated[str, Field(max_length=200)]
LongText = Annotated[str, Field(max_length=6000)]


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Link(Strict):
    label: Annotated[str, Field(min_length=1, max_length=40)]
    url: SafeUrl


class ButtonFields(Strict):
    label: Annotated[str, Field(min_length=1, max_length=BUTTON_LABEL_MAX)]
    url: SafeUrl | None = None
    style: Literal["filled", "outline"] = "filled"


class ImageFields(Strict):
    url: SafeUrl | None = None
    alt: Annotated[str, Field(min_length=1, max_length=200)]
    shape: Shape = "work"
    link: SafeUrl | None = None
    caption: ShortText | None = None
    caption_right: ShortText | None = None
    rounded: bool = False
    width: Annotated[int, Field(ge=40, le=600)] | None = None


class BlockBase(Strict):
    id: Annotated[str, Field(pattern=r"^[a-z0-9][a-z0-9-]{0,39}$")]
    surface: Surface = "background"
    align: Align = "left"


class HeaderBlock(BlockBase):
    type: Literal["header"]
    layout: Literal["center", "split"] = "center"
    links: Annotated[list[Link], Field(max_length=3)] = []


class EyebrowBlock(BlockBase):
    type: Literal["eyebrow"]
    text: Annotated[str, Field(max_length=80)]


class HeadingBlock(BlockBase):
    type: Literal["heading"]
    level: Literal[1, 2] = 1
    text: ShortText
    italic: bool = False
    uppercase: bool = False


class TextBlock(BlockBase):
    type: Literal["text"]
    text: LongText


class BulletListBlock(BlockBase):
    type: Literal["bullet_list"]
    items: Annotated[list[ShortText], Field(max_length=12)] = []
    marker: Literal["dot", "check"] = "dot"


class ImageBlock(BlockBase, ImageFields):
    type: Literal["image"]


class ButtonBlock(BlockBase, ButtonFields):
    type: Literal["button"]


class DividerBlock(BlockBase):
    type: Literal["divider"]
    style: Literal["line", "dotted"] = "line"
    short: bool = False


class SpacerBlock(BlockBase):
    type: Literal["spacer"]
    height: Annotated[int, Field(ge=4, le=120)] = 32


class QuoteBlock(BlockBase):
    type: Literal["quote"]
    text: Annotated[str, Field(max_length=400)]
    attribution: ShortText | None = None


class EventDetailsBlock(BlockBase):
    type: Literal["event_details"]
    date_start: date
    date_end: date | None = None
    time: ShortText
    venue: ShortText
    access: ShortText
    button: ButtonFields

    @model_validator(mode="after")
    def _ordered(self) -> "EventDetailsBlock":
        if self.date_end and self.date_end < self.date_start:
            raise ValueError("End date must be on or after the start date")
        return self


StackBlock = Annotated[
    Union[EyebrowBlock, HeadingBlock, TextBlock, BulletListBlock, ButtonBlock, DividerBlock, SpacerBlock, EventDetailsBlock],
    Field(discriminator="type"),
]


class SplitBlock(BlockBase):
    type: Literal["split"]
    image: ImageFields
    image_position: Literal["left", "right"] = "left"
    children: Annotated[list[StackBlock], Field(min_length=1, max_length=8)]


class ImageGridBlock(BlockBase):
    type: Literal["image_grid"]
    images: Annotated[list[ImageFields], Field(min_length=2, max_length=4)]
    staggered: bool = True


class FooterBlock(BlockBase):
    type: Literal["footer"]
    note: ShortText | None = None
    unsubscribe_label: Annotated[str, Field(min_length=1, max_length=60)] = "Unsubscribe"


Block = Annotated[
    Union[
        HeaderBlock, EyebrowBlock, HeadingBlock, TextBlock, BulletListBlock, ImageBlock, ButtonBlock,
        SplitBlock, ImageGridBlock, DividerBlock, SpacerBlock, QuoteBlock, EventDetailsBlock, FooterBlock,
    ],
    Field(discriminator="type"),
]


class Design(Strict):
    preview_text: Annotated[str, Field(max_length=200)] = ""
    blocks: Annotated[list[Block], Field(max_length=80)]
    # "block_id.field" entries still holding sample content; shown in the app only, never in the email.
    sample_fields: list[str] = []

    def all_blocks(self) -> list:
        return [x for b in self.blocks for x in ([b, *b.children] if isinstance(b, SplitBlock) else [b])]

    @model_validator(mode="after")
    def _unique_ids(self) -> "Design":
        ids = [b.id for b in self.all_blocks()]
        if len(ids) != len(set(ids)):
            raise ValueError("Every block id must be unique")
        return self
