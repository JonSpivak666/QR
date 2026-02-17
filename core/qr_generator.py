import qrcode
from qrcode.constants import ERROR_CORRECT_Q
from PIL import Image


def generate_qr(
    data: str,
    box_size: int = 10,
    border: int = 4
) -> Image.Image:
    """
    Genera un código QR a partir de una cadena de texto.
    """

    if not isinstance(data, str) or data.strip() == "":
        raise ValueError("El contenido para el código QR no puede estar vacío.")

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_Q,
        box_size=box_size,
        border=border,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGB")

    return img
