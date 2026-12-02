import math
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT_PATH = Path(__file__).parent / "fonts" / "GreatVibes-Regular.ttf"
SCALE = 2
FONT_PX = 36
PAD_PX = 6


def render_wordmark(name: str, color: str) -> tuple[bytes, int, int]:
    """Transparent PNG at 2x of the brand name in Great Vibes; returns (png, css width, css height)."""
    font = ImageFont.truetype(str(FONT_PATH), FONT_PX * SCALE)
    left, top, right, bottom = font.getbbox(name)
    pad = PAD_PX * SCALE
    width, height = right - left + pad * 2, bottom - top + pad * 2
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(image).text((pad - left, pad - top), name, font=font, fill=color)
    buffer = BytesIO()
    image.save(buffer, "PNG", optimize=True)
    return buffer.getvalue(), math.ceil(width / SCALE), math.ceil(height / SCALE)
