from email_engine.escaping import esc, href, rich
from email_engine.dates import format_date_range
from email_engine.html_parts import BODY_PX, LABEL_PX, SECTION_PX, TITLE_PX, Ctx, button, table
from email_engine import schema as s


def eyebrow(b: s.EyebrowBlock, ctx: Ctx) -> str:
    return (
        f'<p style="margin:0 0 12px;font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX}px;font-weight:600;letter-spacing:3px;'
        f'text-transform:uppercase;color:{ctx.theme.primary};text-align:{ctx.align};">{rich(b.text, ctx.merge)}</p>'
    )


def heading(b: s.HeadingBlock, ctx: Ctx) -> str:
    size = TITLE_PX if b.level == 1 else SECTION_PX
    extra = ("font-style:italic;" if b.italic else "") + ("text-transform:uppercase;letter-spacing:3px;" if b.uppercase else "")
    return (
        f'<h{b.level} style="margin:0 0 16px;font-family:{ctx.theme.stack("heading")};font-size:{size}px;line-height:{round(size * 1.25)}px;'
        f'font-weight:{700 if b.level == 1 else 400};color:{ctx.heading_ink};text-align:{ctx.align};{extra}">{rich(b.text, ctx.merge)}</h{b.level}>'
    )


def text(b: s.TextBlock, ctx: Ctx) -> str:
    return (
        f'<p style="margin:0 0 16px;font-family:{ctx.theme.stack("body")};font-size:{BODY_PX}px;line-height:26px;'
        f'color:{ctx.body_ink};text-align:{ctx.align};">{rich(b.text, ctx.merge)}</p>'
    )


def bullet_list(b: s.BulletListBlock, ctx: Ctx) -> str:
    if not b.items:
        return ""
    mark = "&#10003;" if b.marker == "check" else "&#8226;"
    rows = "".join(
        f'<tr><td width="24" valign="top" style="width:24px;padding:0 0 10px;font-family:{ctx.theme.stack("body")};'
        f'font-size:{BODY_PX}px;line-height:24px;color:{ctx.theme.primary};">{mark}</td>'
        f'<td valign="top" style="padding:0 0 10px;font-family:{ctx.theme.stack("body")};font-size:{BODY_PX}px;line-height:24px;'
        f'color:{ctx.body_ink};">{rich(item, ctx.merge)}</td></tr>'
        for item in b.items
    )
    return table(rows) + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>'


def divider(b: s.DividerBlock, ctx: Ctx) -> str:
    border = f"2px dotted {ctx.theme.primary}" if b.style == "dotted" else f"1px solid {ctx.theme.primary}"
    width = "60" if b.short else "100%"
    cell = f'<td style="border-top:{border};font-size:0;line-height:0;height:1px;">&nbsp;</td>'
    return f'<div style="padding:8px 0 20px;">{table(f"<tr>{cell}</tr>", ctx.align, width)}</div>'


def spacer(b: s.SpacerBlock, _ctx: Ctx) -> str:
    return f'<div style="height:{b.height}px;line-height:{b.height}px;font-size:0;">&nbsp;</div>'


def button_block(b: s.ButtonBlock, ctx: Ctx) -> str:
    return button(b, ctx)


def event_details(b: s.EventDetailsBlock, ctx: Ctx) -> str:
    label = f'font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX}px;letter-spacing:2px;text-transform:uppercase;color:{ctx.theme.primary};padding:12px 0 2px;'
    value = f'font-family:{ctx.theme.stack("body")};font-size:{BODY_PX}px;line-height:24px;color:{ctx.heading_ink};padding:0 0 2px;'
    # Date and time always sit on separate lines.
    when = f'<tr><td style="{value}">{esc(format_date_range(b.date_start, b.date_end))}</td></tr><tr><td style="{value}">{rich(b.time, ctx.merge)}</td></tr>'
    rows = (
        f'<tr><td style="{label}">When</td></tr>{when}'
        f'<tr><td style="{label}">Where</td></tr><tr><td style="{value}">{rich(b.venue, ctx.merge)}</td></tr>'
        f'<tr><td style="{label}">Access</td></tr><tr><td style="{value}">{rich(b.access, ctx.merge)}</td></tr>'
    )
    return table(rows) + '<div style="height:16px;font-size:0;">&nbsp;</div>' + button(b.button, ctx)


def quote(b: s.QuoteBlock, ctx: Ctx) -> str:
    who = (
        f'<p style="margin:0;font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX}px;letter-spacing:2px;text-transform:uppercase;'
        f'color:{ctx.theme.primary};text-align:{ctx.align};">{rich(b.attribution, ctx.merge)}</p>'
        if b.attribution else ""
    )
    return (
        f'<p style="margin:0 0 20px;font-family:{ctx.theme.stack("display")};font-size:{SECTION_PX}px;line-height:34px;'
        f'color:{ctx.heading_ink};text-align:{ctx.align};">&ldquo;{rich(b.text, ctx.merge)}&rdquo;</p>{who}'
    )


def link_list(links: list[s.Link], ctx: Ctx) -> str:
    return "&nbsp;&nbsp;&nbsp;".join(
        f'<a href="{href(l.url, ctx.merge)}" target="_blank" style="font-family:{ctx.theme.stack("body")};font-size:{LABEL_PX}px;'
        f'font-weight:600;letter-spacing:2px;text-transform:uppercase;color:{ctx.heading_ink};text-decoration:none;">{esc(l.label)}</a>'
        for l in links
    )


STACK = {
    "eyebrow": eyebrow, "heading": heading, "text": text, "bullet_list": bullet_list, "button": button_block,
    "divider": divider, "spacer": spacer, "event_details": event_details,
}
