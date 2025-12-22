import requests
from PIL import Image
import io
import streamlit as st

# Cabeceras anti-bloqueo para simular un navegador real
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Referer": "https://www.google.com/",
}

import base64

def fetch_image(url, timeout=10):
    """
    Descarga una imagen usando cabeceras anti-bloqueo.
    Retorna objeto PIL.Image, metadatos y bytes originales.
    """
    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout)
        response.raise_for_status()
        
        content_type = response.headers.get('Content-Type', 'image/jpeg')
        if 'image' not in content_type:
            return None, "El contenido no es una imagen válida."
            
        img_data = io.BytesIO(response.content)
        img = Image.open(img_data)
        
        # Extraer metadatos
        size_bytes = len(response.content)
        size_str = f"{size_bytes / 1024:.2f} KB" if size_bytes > 1024 else f"{size_bytes} B"
        metadata = {
            "format": img.format,
            "width": img.width,
            "height": img.height,
            "size": size_str,
            "content_type": content_type,
            "raw_bytes": response.content
        }
        
        return img, metadata
    except Exception as e:
        return None, str(e)

def display_optimized_image(img, metadata=None, caption=None):
    """
    Muestra la imagen en Streamlit evitando la recompresión del servidor.
    Usa el método Base64 para bypasser el procesado de Streamlit Cloud.
    """
    if img and metadata and "raw_bytes" in metadata:
        # Codificar a Base64 para renderizado directo en el navegador
        b64 = base64.b64encode(metadata["raw_bytes"]).decode()
        mime = metadata.get("content_type", "image/png")
        
        # Inyectar HTML para mantener fidelidad de píxeles al 100%
        html = f"""
            <div style="text-align: center;">
                <img src="data:{mime};base64,{b64}" style="max-width: 100%; height: auto; border-radius: 5px;">
                {f'<p style="color: grey; font-size: 0.8em;">{caption}</p>' if caption else ''}
            </div>
        """
        st.markdown(html, unsafe_allow_html=True)
    elif img:
        # Fallback si no tenemos los bytes (imágenes locales cargadas directamente)
        st.image(img, caption=caption, use_container_width=True)


