from uuid import uuid4

from fastapi import HTTPException
from PIL import Image, ImageOps

from .config import BASE

FOLDER = BASE / "static" / "uploads"


def save_image(file):
    """Resize a picture, save it as WebP and return its path under /static."""
    try:
        image = ImageOps.exif_transpose(Image.open(file.file))
    except OSError:
        raise HTTPException(400, "This file is not a picture. Please go back and choose a JPG, PNG or WebP file.")
    image = image.convert("RGBA" if "A" in image.getbands() else "RGB")
    image.thumbnail((1800, 1800))
    name = f"{uuid4().hex}.webp"
    image.save(FOLDER / name, "WEBP", quality=84)
    return f"uploads/{name}"
