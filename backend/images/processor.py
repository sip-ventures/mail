from io import BytesIO

from PIL import Image, ImageChops, ImageOps

from email_engine.schema import SHAPE_RATIO

OUTPUT_WIDTH = {"hero": 1040, "work": 800, "banner": 1040}
WHITE_THRESHOLD = 24  # pixels within this distance of pure white count as border


def trim_white_border(image: Image.Image) -> Image.Image:
    rgb = image.convert("RGB")
    diff = ImageChops.difference(rgb, Image.new("RGB", rgb.size, (255, 255, 255))).convert("L")
    box = diff.point(lambda v: 255 if v > WHITE_THRESHOLD else 0).getbbox()
    return rgb.crop(box) if box else rgb


def crop_to_shape(image: Image.Image, shape: str) -> Image.Image:
    """Centre-crop to the slot's aspect ratio and resize; never stretches."""
    width = OUTPUT_WIDTH[shape]
    return ImageOps.fit(image, (width, round(width / SHAPE_RATIO[shape])), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))


def prepare_image(data: bytes, shape: str) -> bytes:
    with Image.open(BytesIO(data)) as source:
        prepared = crop_to_shape(trim_white_border(ImageOps.exif_transpose(source)), shape)
    out = BytesIO()
    prepared.save(out, "JPEG", quality=85, optimize=True)
    return out.getvalue()
