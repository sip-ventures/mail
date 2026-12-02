from dataclasses import dataclass

from email_engine.escaping import esc, href, rich
from email_engine.schema import SHAPE_RATIO, ButtonFields, ImageFields
from email_engine.theme import Theme

Merge = dict[str, str] | None
TITLE_PX, SECTION_PX, LABEL_PX, BODY_PX = 32, 24, 12, 16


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
    height = round(width / SHAPE_RATIO[img.shape])
    radius = "border-radius:8px;" if img.rounded else ""
    if not img.url:
        box = (
            f'<td height="{height}" align="center" valign="middle" bgcolor="{ctx.theme.soft}" '
            f'style="max-width:{width}px;height:{height}px;background-color:{ctx.theme.soft};{radius}'
            f'font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX}px;color:{ctx.theme.text};">{esc(img.alt)}</td>'
        )
        tag = table(f"<tr>{box}</tr>", ctx.align, "100%")
    else:
        tag = (
            f'<img src="{href(img.url, ctx.merge)}" alt="{esc(img.alt)}" width="{width}" height="{height}" class="sm-fluid" '
            f'style="display:block;width:100%;max-width:{width}px;height:auto;border:0;outline:none;{radius}">'
        )
        if img.link:
            tag = f'<a href="{href(img.link, ctx.merge)}" target="_blank" style="text-decoration:none;">{tag}</a>'
    return tag + caption(img, ctx)


def caption(img: ImageFields, ctx: Ctx) -> str:
    if not img.caption and not img.caption_right:
        return ""
    style = f'font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX}px;letter-spacing:1px;text-transform:uppercase;color:{ctx.body_ink};padding-top:10px;'
    left = f'<td align="left" style="{style}">{rich(img.caption or "", ctx.merge)}</td>'
    right = f'<td align="right" style="{style}">{rich(img.caption_right or "", ctx.merge)}</td>'
    return table(f"<tr>{left}{right}</tr>", ctx.align, "100%")


def button(btn: ButtonFields, ctx: Ctx) -> str:
    color = ctx.theme.primary
    filled = btn.style == "filled"
    bg = f'bgcolor="{color}" ' if filled else ""
    text_color = ctx.theme.dark if filled else (ctx.theme.primary if ctx.surface == "dark" else ctx.theme.dark)
    link = f'href="{href(btn.url, ctx.merge)}" target="_blank" ' if btn.url else ""
    cell = (
        f'<td {bg}nowrap style="white-space:nowrap;border:1px solid {color};border-radius:2px;{"background-color:" + color + ";" if filled else ""}">'
        f'<a {link}style="display:inline-block;padding:14px 24px;white-space:nowrap;'
        f'font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX + 1}px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;'
        f'color:{text_color};text-decoration:none;">{rich(btn.label, ctx.merge)}</a></td>'
    )
    return f'<table role="presentation" align="{ctx.align}" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 16px;"><tr>{cell}</tr></table>'
