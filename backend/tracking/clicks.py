from datetime import datetime, timedelta
from typing import Protocol

from tracking.tokens import ClickTarget

DEDUP_WINDOW = timedelta(seconds=10)


class ClickStore(Protocol):
    async def last_click(self, target: ClickTarget) -> datetime | None: ...
    async def add_click(self, target: ClickTarget) -> None: ...


async def record_click(store: ClickStore, target: ClickTarget, now: datetime) -> bool:
    """Writes a click unless the same contact clicked the same link within 10 seconds."""
    last = await store.last_click(target)
    if last is not None and now - last < DEDUP_WINDOW:
        return False
    await store.add_click(target)
    return True
