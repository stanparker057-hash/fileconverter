import streamlit as st
from pdf2image import convert_from_path
from PIL import Image
from pathlib import Path
import tempfile

# Chemin exact vers Poppler
POPPLER_PATH = r"C:\Users\zbabt\Desktop\poppler\poppler-25.07.0\Library\bin"

SUPPORTED_OUTPUTS = ["PDF", "JPEG", "PNG", "BMP", "TIFF", "WEBP"]

st.title("Convertisseur PDF / Image")
st.markdown("**Convertissez vos PDF et images directement depuis votre navigateur**")

# Upload de fichier
uploaded_file = st.file_uploader("Choisir un fichier", type=["pdf","jpg","jpeg","png","bmp","tiff","webp","heic"])
fmt = st.selectbox("Format de sortie", SUPPORTED_OUTPUTS)

if uploaded_file and st.button("Convertir"):
    # Crée un fichier temporaire pour travailler dessus
    with tempfile.NamedTemporaryFile(delete=False, suffix=uploaded_file.name) as tmp:
        tmp.write(uploaded_file.getbuffer())
        tmp_path = Path(tmp.name)

    out_path = tmp_path.with_suffix(f".{fmt.lower()}")

    try:
        if fmt == "PDF":
            img = Image.open(tmp_path).convert("RGB")
            img.save(out_path)
        elif tmp_path.suffix.lower() == ".pdf":
            pages = convert_from_path(tmp_path, poppler_path=POPPLER_PATH)
            pages[0].save(out_path, fmt.upper())
        else:
            img = Image.open(tmp_path).convert("RGB")
            img.save(out_path, fmt.upper())

        # Bouton pour télécharger le fichier converti
        with open(out_path, "rb") as f:
            st.download_button("Télécharger le fichier converti", f.read(), file_name=out_path.name)
    except Exception as e:
        st.error(f"Erreur lors de la conversion : {e}")
