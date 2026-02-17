from io import BytesIO
from PIL import Image


def image_to_bytes(
    image: Image.Image,
    format: str = "PNG"
) -> BytesIO:
    

    if not isinstance(image, Image.Image):
        raise TypeError("El objeto proporcionado no es una imagen válida de PIL.")

    buffer = BytesIO()
    image.save(buffer, format=format)
    buffer.seek(0)

    return buffer
