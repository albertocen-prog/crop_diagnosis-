from io import BytesIO

from PIL import Image, ImageOps

MAX_IMAGE_BYTES = 10 * 1024 * 1024
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}

async def validate_crop_image(file) -> dict:
    if file.content_type not in ALLOWED_TYPES:
        raise ValueError("Only JPEG, PNG, and WebP images are accepted")

    data = await file.read()
    if not data:
        raise ValueError("Image is empty")
    if len(data) > MAX_IMAGE_BYTES:
        raise ValueError("Image exceeds the 10 MB limit")

    try:
        with Image.open(BytesIO(data)) as image:
            image.verify()
        with Image.open(BytesIO(data)) as image:
            image = ImageOps.exif_transpose(image)
            width, height = image.size
    except Exception as exc:
        raise ValueError("The uploaded file is not a valid image") from exc

    if width < 128 or height < 128:
        raise ValueError("Image is too small; a minimum of 128 x 128 pixels is required")

    return {"valid": True, "content_type": file.content_type, "width": width, "height": height}
