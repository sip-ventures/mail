from dataclasses import dataclass

from email_engine.library.exhibition_invitation import EXHIBITION_INVITATION
from email_engine.library.new_artwork_release import NEW_ARTWORK_RELEASE
from email_engine.library.studio_update import STUDIO_UPDATE


@dataclass(frozen=True)
class SystemTemplate:
    name: str
    replaces: str
    category: str
    tags: list[str]
    design: dict


# `replaces` is the name of the existing empty system row each template fills.
SYSTEM_TEMPLATES = [
    SystemTemplate("Exhibition invitation", "Exhibition announcement", "announcement", ["exhibition", "event"], EXHIBITION_INVITATION),
    SystemTemplate("New artwork release", "New artwork", "artwork", ["release"], NEW_ARTWORK_RELEASE),
    SystemTemplate("Studio update", "Studio update", "newsletter", ["update"], STUDIO_UPDATE),
]
