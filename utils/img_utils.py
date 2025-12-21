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

def fetch_image(url, timeout=10):
    """
    Descarga una imagen usando cabeceras anti-bloqueo.
    Retorna objeto PIL.Image y metadatos.
    """
    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout)
        response.raise_for_status()
        
        # Verificar que es una imagen
        content_type = response.headers.get('Content-Type', '')
        if 'image' not in content_type:
            return None, "El contenido no es una imagen válida."
            
        img_data = io.BytesIO(response.content)
        img = Image.open(img_data)
        
        # Extraer metadatos básicos
        size_bytes = len(response.content)
        size_str = f"{size_bytes / 1024:.2f} KB" if size_bytes > 1024 else f"{size_bytes} B"
        metadata = {
            "format": img.format,
            "width": img.width,
            "height": img.height,
            "mode": img.mode,
            "size": size_str
        }
        
        return img, metadata
    except Exception as e:
        return None, str(e)

def display_optimized_image(img, caption=None, max_height=400):
    """
    Muestra la imagen en Streamlit optimizando su tamaño visual.
    """
    if img:
        # Redimensionar para el visor si excede el alto máximo
        if img.height > max_height:
            img.thumbnail((9999, max_height))
            
        st.image(img, caption=caption, use_container_width=True)
