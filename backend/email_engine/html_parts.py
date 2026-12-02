from dataclasses import dataclass

from email_engine.escaping import esc, href, rich
from email_engine.schema import ButtonFields, ImageFields
from email_engine.theme import Theme

Merge = dict[str, str] | None


@dataclass(frozen=True)
class Ctx:
    theme: Theme
    merge: Merge
    surface: str
    align: str
    width: int

    @property
    def heading_ink(self) -> str:
        return self.theme.ink(self.surface)[0]

    @property
    def body_ink(self) -> str:
        return self.theme.ink(self.surface)[1]


def table(inner: str, align: str = "left", width: str = "100%") -> str:
    return (
        f'<table role="presentation" width="{width}" align="{align}" cellpadding="0" cellspacing="0" border="0" '
        f'style="border-collapse:collapse;">{inner}</table>'
    )


def image(img: ImageFields, ctx: Ctx, max_width: int | None = None) -> str:
    width = min(img.width or ctx.width, max_width or ctx.width, ctx.width)
    radius = "border-radius:12px;" if img.rounded else ""
    if not img.url:
        box = (
            f'<td width="{width}" height="{round(width * 0.66)}" align="center" valign="middle" bgcolor="{ctx.theme.soft}" '
            f'style="width:{width}px;height:{round(width * 0.66)}px;background-color:{ctx.theme.soft};{radius}'
            f'font-family:{ctx.theme.stack("body")};font-size:13px;color:{ctx.theme.text};">{esc(img.alt)}</td>'
        )
        tag = table(f"<tr>{box}</tr>", ctx.align, str(width))
    else:
        tag = (
            f'<img src="{href(img.url, ctx.merge)}" alt="{esc(img.alt)}" width="{width}" class="sm-fluid" '
            f'style="display:block;width:100%;max-width:{width}px;height:auto;border:0;outline:none;{radius}">'
        )
        if img.link:
            tag = f'<a href="{href(img.link, ctx.merge)}" target="_blank" style="text-decoration:none;">{tag}</a>'
    return tag + caption(img, ctx, width)


def caption(img: ImageFields, ctx: Ctx, width: int) -> str:
    if not img.caption and not img.caption_right:
        return ""
    style = f'font-family:{ctx.theme.stack("body")};font-size:12px;letter-spacing:1px;text-transform:uppercase;color:{ctx.body_ink};padding-top:10px;'
    left = f'<td align="left" style="{style}">{rich(img.caption or "", ctx.merge)}</td>'
    right = f'<td align="right" style="{style}">{rich(img.caption_right or "", ctx.merge)}</td>'
    return table(f"<tr>{left}{right}</tr>", ctx.align, str(width))


def button(btn: ButtonFields, ctx: Ctx) -> str:
    color = ctx.theme.primary
    filled = btn.style == "filled"
    bg = f'bgcolor="{color}" ' if filled else ""
    text_color = ctx.theme.dark if filled else (ctx.theme.primary if ctx.surface == "dark" else ctx.theme.dark)
    cell = (
        f'<td {bg}style="border:1px solid {color};border-radius:2px;{"background-color:" + color + ";" if filled else ""}">'
        f'<a href="{href(btn.url, ctx.merge)}" target="_blank" style="display:inline-block;padding:14px 28px;'
        f'font-family:{ctx.theme.stack("body")};font-size:13px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;'
        f'color:{text_color};text-decoration:none;">{rich(btn.label, ctx.merge)}</a></td>'
    )
    return f'<table role="presentation" align="{ctx.align}" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 16px;"><tr>{cell}</tr></table>'
