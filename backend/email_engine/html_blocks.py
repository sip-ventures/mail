from dataclasses import replace

from email_engine.escaping import esc, href, rich
from email_engine.html_parts import Ctx, image, table
from email_engine.html_stack import STACK, link_list, quote
from email_engine import schema as s

COL = 250
GAP = 20
SOCIAL_LABELS = {"instagram": "IG", "facebook": "FB", "x": "X", "tiktok": "TT", "youtube": "YT", "pinterest": "PI", "website": "WWW"}


def wordmark(ctx: Ctx) -> str:
    logo = ctx.theme.logo_on_dark if ctx.surface == "dark" else ctx.theme.logo_on_light
    if logo is None:
        color = ctx.theme.primary if ctx.surface == "dark" else ctx.theme.dark
        return (
            f'<p style="margin:0;font-family:{ctx.theme.stack("display")};font-size:28px;color:{color};text-align:{ctx.align};">'
            f"{esc(ctx.theme.brand_name)}</p>"
        )
    height = f' height="{logo.height}"' if logo.height else ""
    return (
        f'<img src="{esc(logo.url)}" alt="{esc(ctx.theme.brand_name)}" width="{logo.width}"{height} '
        f'style="display:inline-block;width:{logo.width}px;max-width:100%;height:auto;border:0;">'
    )


def header(b: s.HeaderBlock, ctx: Ctx) -> str:
    if b.layout == "center" or not b.links:
        links = f'<div style="padding-top:12px;">{link_list(b.links, ctx)}</div>' if b.links else ""
        return f'<div style="text-align:center;">{wordmark(replace(ctx, align="center"))}{links}</div>'
    left = f'<td class="sm-stack" align="left" valign="middle">{wordmark(replace(ctx, align="left"))}</td>'
    right = f'<td class="sm-stack" align="right" valign="middle">{link_list(b.links, ctx)}</td>'
    return table(f"<tr>{left}{right}</tr>")


def image_block(b: s.ImageBlock, ctx: Ctx) -> str:
    return f'<div style="text-align:{ctx.align};padding:0 0 16px;">{image(b, ctx)}</div>'


def stack(children: list, ctx: Ctx) -> str:
    return "".join(STACK[c.type](c, replace(ctx, align=c.align)) for c in children)


def split(b: s.SplitBlock, ctx: Ctx) -> str:
    col = replace(ctx, width=COL)
    pic = image(b.image, col)
    if b.image_backdrop:
        pic = table(f'<tr><td bgcolor="{ctx.theme.primary}" style="background-color:{ctx.theme.primary};padding:0 16px 16px 0;">{pic}</td></tr>')
    img_td = f'<td class="sm-stack" dir="ltr" width="{COL}" valign="middle" style="width:{COL}px;">{pic}</td>'
    gap = f'<td class="sm-gap" width="{GAP}" style="width:{GAP}px;font-size:0;line-height:0;">&nbsp;</td>'
    txt_td = f'<td class="sm-stack" dir="ltr" width="{COL}" valign="middle" style="width:{COL}px;">{stack(b.children, col)}</td>'
    # Image comes first in source so it stacks on top on phones; dir="rtl" moves it right on desktop.
    direction = "rtl" if b.image_position == "right" else "ltr"
    return (
        f'<table role="presentation" width="100%" dir="{direction}" cellpadding="0" cellspacing="0" border="0" '
        f'style="border-collapse:collapse;"><tr>{img_td}{gap}{txt_td}</tr></table>'
    )


def image_grid(b: s.ImageGridBlock, ctx: Ctx) -> str:
    col = replace(ctx, width=COL)
    columns = (b.images[0::2], b.images[1::2])

    def cell(images: list, offset: int) -> str:
        pics = "".join(f'<div style="padding:0 0 {GAP}px;">{image(img, col)}</div>' for img in images)
        return f'<td class="sm-stack" width="{COL}" valign="top" style="width:{COL}px;padding-top:{offset}px;">{pics}</td>'

    gap = f'<td class="sm-gap" width="{GAP}" style="width:{GAP}px;font-size:0;">&nbsp;</td>'
    return table(f"<tr>{cell(columns[0], 0)}{gap}{cell(columns[1], 48 if b.staggered else 0)}</tr>")


def footer(b: s.FooterBlock, ctx: Ctx) -> str:
    c = replace(ctx, align="center")
    small = f'font-family:{ctx.theme.stack("body")};font-size:12px;line-height:20px;color:{ctx.body_ink};margin:0 0 6px;text-align:center;'
    badges = "".join(
        f'<td style="padding:0 4px;"><a href="{href(x.url, ctx.merge)}" target="_blank" style="display:inline-block;width:32px;'
        f'height:32px;line-height:32px;border:1px solid {ctx.theme.primary};border-radius:16px;text-align:center;'
        f'font-family:{ctx.theme.stack("body")};font-size:10px;font-weight:700;color:{ctx.theme.primary};text-decoration:none;">'
        f"{SOCIAL_LABELS[x.network]}</a></td>"
        for x in b.social
    )
    social = f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:20px auto;"><tr>{badges}</tr></table>' if b.social else '<div style="height:20px;"></div>'
    sender = b.sender_name or ctx.theme.sender_name or ctx.theme.brand_name
    address = b.mailing_address or ctx.theme.mailing_address
    lines = [f'<p style="{small}">{rich(sender, ctx.merge)}</p>']
    if address:
        lines.append(f'<p style="{small}">{rich(address, ctx.merge)}</p>')
    if b.note:
        lines.append(f'<p style="{small}">{rich(b.note, ctx.merge)}</p>')
    unsub = f'<a href="{href("{{unsubscribe_url}}", ctx.merge)}" target="_blank" style="color:{ctx.theme.primary};text-decoration:underline;">{esc(b.unsubscribe_label)}</a>'
    lines.append(f'<p style="{small}">{unsub}</p>')
    return f'<div style="text-align:center;">{wordmark(c)}</div>{social}{"".join(lines)}'


def quote_block(b: s.QuoteBlock, ctx: Ctx) -> str:
    return quote(b, ctx)


TOP_LEVEL = {
    "header": header, "image": image_block, "split": split, "image_grid": image_grid,
    "footer": footer, "quote": quote_block, **STACK,
}

PADDING = {"header": "28px 40px", "footer": "40px 40px 32px", "spacer": "0 40px", "quote": "16px 40px"}
