import streamlit as st
import os
from utils.img_utils import fetch_image, display_optimized_image

# --- Configuración de la Página ---
st.set_page_config(page_title="Herramientas - Visor Carrusel v2.1", page_icon="🖼️", layout="wide")

st.title("🖼️ Visor de Imágenes Técnicas (Carrusel v2.1)")
st.caption("Visualización optimizada mediante URLs RAW de GitHub y organización por categorías.")

# --- Configuración de Rutas y GitHub ---
BASE_DIR = "data/galerias/visor_carrusel"
GITHUB_RAW_URL = "https://raw.githubusercontent.com/jjcsweb/test-curso-ifct0209/main"

# --- 1. Funciones Auxiliares ---
def get_subdirectories(parent_dir):
    """Obtiene subdirectorios de forma recursiva."""
    subdirs = []
    if not os.path.exists(parent_dir):
        os.makedirs(parent_dir, exist_ok=True)
    for root, dirs, files in os.walk(parent_dir):
        if root != parent_dir:
            rel_path = os.path.relpath(root, parent_dir)
            subdirs.append(rel_path)
    return sorted(subdirs)

def convert_to_github_raw(local_path):
    """Convierte una ruta local a una URL RAW de GitHub."""
    # Asumimos que la raíz del repo es donde se ejecuta el script
    try:
        rel_path = os.path.relpath(local_path, start=os.getcwd())
        # En entornos Linux/Unix, rel_path usa /, lo cual es correcto para URLs
        return f"{GITHUB_RAW_URL}/{rel_path.replace(os.sep, '/')}"
    except ValueError:
        return local_path

# --- 2. Inicialización de Estado de Sesión ---
if 'carrusel_urls' not in st.session_state:
    st.session_state.carrusel_urls = []
if 'carrusel_index' not in st.session_state:
    st.session_state.carrusel_index = 0

# --- 3. Sidebar: Gestión Avanzada y Carga de Archivos ---
with st.sidebar:
    st.markdown("### ⚙️ Configuración")
    
    # Selector de Categorías Locales
    st.markdown("#### 📁 Categorías Locales")
    all_subdirs = get_subdirectories(BASE_DIR)
    selected_subdir = st.selectbox(
        "Explorar servidor:",
        ["(Seleccionar carpeta)"] + all_subdirs,
        help="Carga imágenes clasificadas localmente y las convierte a RAW GitHub."
    )

    if selected_subdir != "(Seleccionar carpeta)":
        target_path = os.path.join(BASE_DIR, selected_subdir)
        files = [f for f in os.listdir(target_path) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
        if st.button(f"📥 Cargar {len(files)} imágenes", use_container_width=True):
            new_urls = [convert_to_github_raw(os.path.join(target_path, f)) for f in sorted(files)]
            st.session_state.carrusel_urls = new_urls
            st.session_state.carrusel_index = 0
            st.success("URLs cargadas y convertidas.")
            st.rerun()

    st.markdown("---")
    
    # Cargador de Archivos .txt (Histórico)
    st.markdown("#### ⬆️ Cargar TXT Externo")
    uploaded_file = st.file_uploader(
        "Sube un archivo de URLs",
        type=['txt'],
        help="Sustituye la lista actual por el contenido del archivo."
    )
    
    if uploaded_file:
        content = uploaded_file.getvalue().decode("utf-8")
        st.session_state.carrusel_urls = [line.strip() for line in content.split('\n') if line.strip()]
        st.session_state.carrusel_index = 0
        st.success("Lista cargada desde archivo.")

# --- 4. Cuerpo Principal: Editor de Lista de URLs ---
st.subheader("🔗 Editor de Lista de URLs (Optimizado)")

# Sincronizar texto del área con el estado
current_text = "\n".join(st.session_state.carrusel_urls)
urls_input = st.text_area(
    "Listado de URLs a visualizar (Raw GitHub recomendado para RAM de 1GB):",
    value=current_text,
    height=150
)

col_ed1, col_ed2, col_ed3 = st.columns([1, 1, 1])
with col_ed1:
    if st.button("🚀 Actualizar Visor", use_container_width=True, type="primary"):
        st.session_state.carrusel_urls = [line.strip() for line in urls_input.split('\n') if line.strip()]
        st.session_state.carrusel_index = 0
        st.rerun()
with col_ed2:
    if st.button("🔄 Limpiar Todo", use_container_width=True):
        st.session_state.carrusel_urls = []
        st.session_state.carrusel_index = 0
        st.rerun()
with col_ed3:
    # Opción para restaurar el ejemplo base (hardware.txt)
    if st.button("🔌 Ejemplo Base", use_container_width=True):
        if os.path.exists("data/galerias/hardware.txt"):
            with open("data/galerias/hardware.txt", "r") as f:
                st.session_state.carrusel_urls = [line.strip() for line in f.read().split('\n') if line.strip()]
            st.session_state.carrusel_index = 0
            st.rerun()

# --- 5. Visor Carrusel (Implementación Robusta) ---
st.markdown("---")
if st.session_state.carrusel_urls:
    idx = st.session_state.carrusel_index
    total = len(st.session_state.carrusel_urls)
    url = st.session_state.carrusel_urls[idx]
    
    st.markdown(f"<h4 style='text-align: center;'>{idx + 1} / {total}</h4>", unsafe_allow_html=True)
    
    col_prev, col_main, col_next = st.columns([1, 4, 1])
    
    with col_prev:
        st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)
        if st.button("❮ Anterior", disabled=(idx == 0), key="nav_prev", use_container_width=True):
            st.session_state.carrusel_index -= 1
            st.rerun()
            
    with col_main:
        with st.spinner("Descargando desde servidor remoto..."):
            img, metadata = fetch_image(url)
            if img:
                display_optimized_image(img, metadata=metadata, caption=f"Visualizando: {url}")
                with st.expander("📊 Metadatos Técnicos (Modo RAW)"):
                    m_cols = st.columns(4)
                    m_cols[0].metric("Formato", str(metadata.get('format')))
                    m_cols[1].metric("Ancho", f"{metadata.get('width')} px")
                    m_cols[2].metric("Alto", f"{metadata.get('height')} px")
                    m_cols[3].metric("RAM Est.", str(metadata.get('size')))
            else:
                st.error(f"Fallo de conexión: {metadata}")
                st.info("💡 Consejo: Asegúrate de que los archivos locales estén en el repositorio GitHub oficial.")
                
    with col_next:
        st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)
        if st.button("Siguiente ❯", disabled=(idx == total - 1), key="nav_next", use_container_width=True):
            st.session_state.carrusel_index += 1
            st.rerun()

else:
    st.info("💡 Selecciona una categoría en la barra lateral o pega URLs para comenzar.")

st.markdown("---")
st.caption("🚀 **Versión 2.1.1**: Integración completa de filtrado por directorios y servicio RAW de GitHub para optimización de RAM.")
