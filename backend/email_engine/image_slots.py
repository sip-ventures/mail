from email_engine.schema import Design, ImageFields, ImageGridBlock, ImageBlock, SplitBlock


def image_slots(design: Design) -> list[ImageFields]:
    slots: list[ImageFields] = []
    for b in design.blocks:
        if isinstance(b, ImageBlock):
            slots.append(b)
        elif isinstance(b, SplitBlock):
            slots.append(b.image)
        elif isinstance(b, ImageGridBlock):
            slots += [img.model_copy(update={"shape": "work"}) for img in b.images]
    return [s for s in slots if s.url]


def with_image_urls(design: Design, mapping: dict[tuple[str, str], str]) -> Design:
    """Swap each (original url, shape) for its prepared, cropped copy."""
    def swap(img: dict, shape: str | None = None) -> dict:
        key = (img.get("url"), shape or img.get("shape", "work"))
        return {**img, "url": mapping.get(key, img.get("url"))}

    data = design.model_dump(mode="json")
    for b in data["blocks"]:
        if b["type"] == "image":
            b.update(swap(b))
        elif b["type"] == "split":
            b["image"] = swap(b["image"])
        elif b["type"] == "image_grid":
            b["images"] = [swap(i, "work") for i in b["images"]]
    return Design.model_validate(data)
