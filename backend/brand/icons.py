from io import BytesIO

from PIL import Image, ImageDraw, ImageFont

NETWORKS = ("instagram", "facebook", "tiktok", "youtube", "linkedin", "x", "pinterest", "website")
GLYPHS = {"instagram": "IG", "facebook": "f", "tiktok": "TT", "youtube": "YT", "linkedin": "in", "x": "X", "pinterest": "P", "website": "www"}
SIZE = 56  # 2x of the 28px display size


def render_social_icon(network: str, color: str) -> bytes:
    """Small transparent PNG: a ring in the brand colour with the network's short mark."""
    image = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.ellipse((2, 2, SIZE - 3, SIZE - 3), outline=color, width=3)
    glyph = GLYPHS[network]
    font = ImageFont.load_default(size=20 if len(glyph) < 3 else 15)
    draw.text((SIZE / 2, SIZE / 2), glyph, font=font, fill=color, anchor="mm")
    out = BytesIO()
    image.save(out, "PNG", optimize=True)
    return out.getvalue()
