import streamlit as st

from core.qr_generator import generate_qr
from utils.image_utils import image_to_bytes


# --------------------------------------------------
# Configuración general de la aplicación
# --------------------------------------------------
st.set_page_config(
    page_title="Generador Universal de Códigos QR",
    page_icon="🔳",
    layout="centered"
)

st.title("🔳 Generador Universal de Códigos QR")
st.write(
    "Aplicación para generar códigos QR a partir de cualquier contenido: "
    "texto libre, enlaces web, cadenas alfanuméricas o información personalizada."
)

st.divider()

# --------------------------------------------------
# Entrada de datos
# --------------------------------------------------
data = st.text_area(
    label="Contenido para el código QR",
    placeholder="Ejemplo:\nhttps://www.ejemplo.com\nTexto libre\nCualquier cadena",
    height=150
)

# --------------------------------------------------
# Opciones del código QR
# --------------------------------------------------
st.subheader("Opciones del código QR")

box_size = st.slider(
    label="Tamaño del QR",
    min_value=5,
    max_value=20,
    value=10
)

border = st.slider(
    label="Margen del QR",
    min_value=1,
    max_value=10,
    value=4
)

st.divider()

# --------------------------------------------------
# Generación del QR
# --------------------------------------------------
if st.button("Generar código QR"):
    try:
        qr_image = generate_qr(
            data=data,
            box_size=box_size,
            border=border
        )

        st.subheader("Código QR generado")
        st.image(qr_image)

        buffer = image_to_bytes(qr_image)

        st.download_button(
            label="📥 Descargar código QR (PNG)",
            data=buffer,
            file_name="codigo_qr.png",
            mime="image/png"
        )

    except Exception as e:
        st.error(f"Ocurrió un error: {e}")
