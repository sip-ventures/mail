from dataclasses import replace

from email_engine.escaping import esc, href, rich
from email_engine.html_parts import LABEL_PX, SECTION_PX, Ctx, image, table
from email_engine.html_stack import STACK, link_list, quote
from email_engine import schema as s

IMG_COL = 234  # 45% of the 520px content width
TXT_COL = 266  # 55%
GRID_COL = 250
GAP = 20
STAGGER = 40
ICON_PX = 28


def wordmark(ctx: Ctx) -> str:
    logo = ctx.theme.logo_on_dark if ctx.surface == "dark" else ctx.theme.logo_on_light
    if logo is None:
        color = ctx.theme.primary if ctx.surface == "dark" else ctx.theme.dark
        return (
            f'<p style="margin:0;font-family:{ctx.theme.stack("display")};font-size:{SECTION_PX}px;color:{color};text-align:{ctx.align};">'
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
    pic = image(b.image, replace(ctx, width=IMG_COL))
    img_td = f'<td class="sm-stack" dir="ltr" width="{IMG_COL}" valign="top" style="width:{IMG_COL}px;">{pic}</td>'
    gap = f'<td class="sm-gap" width="{GAP}" style="width:{GAP}px;font-size:0;line-height:0;">&nbsp;</td>'
    txt_td = f'<td class="sm-stack" dir="ltr" width="{TXT_COL}" valign="top" style="width:{TXT_COL}px;">{stack(b.children, replace(ctx, width=TXT_COL))}</td>'
    # Image comes first in source so it stacks on top on phones; dir="rtl" moves it right on desktop.
    direction = "rtl" if b.image_position == "right" else "ltr"
    return (
        f'<table role="presentation" width="100%" dir="{direction}" cellpadding="0" cellspacing="0" border="0" '
        f'style="border-collapse:collapse;"><tr>{img_td}{gap}{txt_td}</tr></table>'
    )


def image_grid(b: s.ImageGridBlock, ctx: Ctx) -> str:
    col = replace(ctx, width=GRID_COL)
    columns = (b.images[0::2], b.images[1::2])

    def cell(images: list, offset: int) -> str:
        pics = "".join(f'<div style="padding:0 0 {GAP}px;">{image(img.model_copy(update={"shape": "work", "width": GRID_COL}), col)}</div>' for img in images)
        return f'<td class="sm-stack" width="{GRID_COL}" valign="top" style="width:{GRID_COL}px;padding-top:{offset}px;">{pics}</td>'

    gap = f'<td class="sm-gap" width="{GAP}" style="width:{GAP}px;font-size:0;">&nbsp;</td>'
    return table(f"<tr>{cell(columns[0], 0)}{gap}{cell(columns[1], STAGGER if b.staggered else 0)}</tr>")


def footer(b: s.FooterBlock, ctx: Ctx) -> str:
    c = replace(ctx, align="center")
    small = f'font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX}px;line-height:20px;color:{ctx.body_ink};margin:0 0 6px;text-align:center;'
    icons = "".join(
        f'<td style="padding:0 6px;"><a href="{href(x.url, ctx.merge)}" target="_blank" style="text-decoration:none;">'
        f'<img src="{esc(x.icon_url)}" alt="{esc(x.network.capitalize())}" width="{ICON_PX}" height="{ICON_PX}" style="display:block;width:{ICON_PX}px;height:{ICON_PX}px;border:0;"></a></td>'
        for x in ctx.theme.social
    )
    social = f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:20px auto;"><tr>{icons}</tr></table>' if icons else '<div style="height:20px;"></div>'
    sender = ctx.theme.sender_name or ctx.theme.brand_name
    address = ctx.theme.mailing_address
    lines = [f'<p style="{small}">{rich(sender, ctx.merge)}</p>']
    if address:
        lines.append(f'<p style="{small}">{rich(address, ctx.merge)}</p>')
    if b.note:
        lines.append(f'<p style="{small}">{rich(b.note, ctx.merge)}</p>')
    unsub = f'<a href="{href("{{unsubscribe_url}}", ctx.merge)}" data-unsubscribe="1" target="_blank" style="color:{ctx.theme.primary};text-decoration:underline;">{esc(b.unsubscribe_label)}</a>'
    lines.append(f'<p style="{small}">{unsub}</p>')
    return f'<div style="text-align:center;">{wordmark(c)}</div>{social}{"".join(lines)}'


def quote_block(b: s.QuoteBlock, ctx: Ctx) -> str:
    return quote(b, ctx)


TOP_LEVEL = {
    "header": header, "image": image_block, "split": split, "image_grid": image_grid,
    "footer": footer, "quote": quote_block, **STACK,
}

PADDING = {"header": "28px 40px", "footer": "40px 40px 32px", "spacer": "0 40px", "quote": "16px 40px"}
