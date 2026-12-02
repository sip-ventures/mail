import copy

from email_engine.schema import Design


def apply_button_overrides(raw: dict, overrides: dict[str, dict]) -> Design:
    """Apply {block_id: {label, url, style}} to a stored design and re-validate it."""
    data = copy.deepcopy(raw)
    blocks = [x for b in data["blocks"] for x in ([b, *b.get("children", [])] if b["type"] == "split" else [b])]
    for block in blocks:
        change = overrides.get(block["id"])
        if not change:
            continue
        target = block["button"] if block["type"] == "event_details" else block
        target.update({k: v for k, v in change.items() if k in ("label", "url", "style")})
        if "label" in change:
            data["sample_fields"] = [f for f in data.get("sample_fields", []) if f != f'{block["id"]}.label']
    return Design.model_validate(data)
