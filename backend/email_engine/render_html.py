from email_engine.escaping import esc
from email_engine.html_blocks import PADDING, TOP_LEVEL
from email_engine.html_parts import Ctx, Merge
from email_engine.schema import Design
from email_engine.theme import Theme

WIDTH = 600
INNER = 520

_FONTS = "https://fonts.googleapis.com/css2?family=Cinzel&family=Playfair+Display&family=Cormorant+Garamond&family=EB+Garamond:ital,wght@0,400;0,700;1,400&family=Open+Sans:wght@300;400;600&display=swap"

_STYLE = """
body{margin:0;padding:0;-webkit-text-size-adjust:100%;}
table{border-collapse:collapse;}
img{-ms-interpolation-mode:bicubic;}
@media only screen and (max-width:620px){
  .sm-container{width:100%!important;}
  .sm-pad{padding-left:20px!important;padding-right:20px!important;}
  .sm-stack{display:block!important;width:100%!important;max-width:100%!important;}
  .sm-gap{display:block!important;width:100%!important;height:20px!important;}
  img.sm-fluid{width:100%!important;max-width:100%!important;height:auto!important;}
}
"""


def _row(block, theme: Theme, merge: Merge) -> str:
    color = theme.surface_color(block.surface)
    ctx = Ctx(theme=theme, merge=merge, surface=block.surface, align=block.align, width=INNER)
    body = TOP_LEVEL[block.type](block, ctx)
    return (
        f'<tr><td class="sm-pad" bgcolor="{color}" align="{block.align}" '
        f'style="background-color:{color};padding:{PADDING.get(block.type, "0 40px")};">{body}</td></tr>'
    )


def render_html(design: Design, theme: Theme, merge: Merge = None) -> str:
    rows = "".join(_row(b, theme, merge) for b in design.blocks)
    preheader = (
        f'<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{theme.background};">'
        f'{esc(design.preview_text)}{"&#847;&zwnj;&nbsp;" * 30}</div>'
    )
    return (
        '<!DOCTYPE html><html lang="en" xmlns="http://www.w3.org/1999/xhtml"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="x-apple-disable-message-reformatting">'
        f'<title>{esc(theme.brand_name)}</title><link href="{_FONTS}" rel="stylesheet"><style>{_STYLE}</style></head>'
        f'<body style="margin:0;padding:0;background-color:{theme.soft};">{preheader}'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{theme.soft}" style="background-color:{theme.soft};">'
        '<tr><td align="center" style="padding:0;">'
        f'<table role="presentation" class="sm-container" width="{WIDTH}" cellpadding="0" cellspacing="0" border="0" '
        f'style="width:{WIDTH}px;max-width:{WIDTH}px;border-collapse:collapse;">{rows}</table>'
        "</td></tr></table></body></html>"
    )
