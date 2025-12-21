import streamlit as st
import os
from utils.img_utils import fetch_image, display_optimized_image

st.set_page_config(page_title="Herramientas - Visor Carrusel", page_icon="🖼️", layout="wide")

st.title("🖼️ Visor de Imágenes Técnicas (Carrusel)")
st.caption("Herramienta didáctica para previsualizar esquemas y componentes mediante URLs externas.")

# --- 1. Inicialización de Estado ---
DEFAULT_FILE = "data/galerias/hardware.txt"

if 'carrusel_urls' not in st.session_state:
    if os.path.exists(DEFAULT_FILE):
        with open(DEFAULT_FILE, "r") as f:
            st.session_state.carrusel_urls = [line.strip() for line in f.read().split('\n') if line.strip()]
    else:
        st.session_state.carrusel_urls = [
            "https://softwareg.com.au/cdn/shop/articles/124484854.jpg?v=1707724051",
            "https://i.pinimg.com/736x/3b/b0/40/3bb04046f8f105a419b49e92912b88c4.jpg"
        ]

if 'carrusel_index' not in st.session_state:
    st.session_state.carrusel_index = 0

# --- 2. Sidebar: Gestión de Archivos ---
with st.sidebar:
    st.markdown("### ⚙️ Configuración")
    uploaded_file = st.file_uploader(
        "📁 Cargar archivo de URLs (.txt)",
        type=['txt'],
        help="Sustituye la lista actual por el contenido del archivo."
    )
    
    if uploaded_file:
        content = uploaded_file.getvalue().decode("utf-8")
        new_urls = [line.strip() for line in content.split('\n') if line.strip()]
        if new_urls != st.session_state.carrusel_urls:
            st.session_state.carrusel_urls = new_urls
            st.session_state.carrusel_index = 0
            st.success(f"Cargadas {len(new_urls)} URLs.")

# --- 3. Cuerpo Principal: Entrada de Texto (Editor) ---
st.subheader("🔗 Editor de Lista de URLs")
current_text = "\n".join(st.session_state.carrusel_urls)
urls_input = st.text_area(
    "Edita, borra o pega nuevas URLs (una por línea):",
    value=current_text,
    height=150,
    help="Al pulsar 'Actualizar Visor', se cargarán estas direcciones."
)

col_ed1, col_ed2 = st.columns(2)
with col_ed1:
    if st.button("🚀 Actualizar Visor", use_container_width=True, type="primary"):
        st.session_state.carrusel_urls = [line.strip() for line in urls_input.split('\n') if line.strip()]
        st.session_state.carrusel_index = 0
        st.rerun()

with col_ed2:
    if st.button("🔄 Restaurar Hardware.txt", use_container_width=True):
        if os.path.exists(DEFAULT_FILE):
            with open(DEFAULT_FILE, "r") as f:
                st.session_state.carrusel_urls = [line.strip() for line in f.read().split('\n') if line.strip()]
            st.session_state.carrusel_index = 0
            st.rerun()

# --- 4. Visor Carrusel ---
st.markdown("---")
if st.session_state.carrusel_urls:
    idx = st.session_state.carrusel_index
    total = len(st.session_state.carrusel_urls)
    url = st.session_state.carrusel_urls[idx]
    
    st.markdown(f"#### Visualizando: {idx + 1} de {total}")
    
    c_prev, c_main, c_next = st.columns([1, 4, 1])
    
    with c_prev:
        st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)
        if st.button("❮ Anterior", disabled=(idx == 0), key="btn_p", use_container_width=True):
            st.session_state.carrusel_index -= 1
            st.rerun()
            
    with c_main:
        with st.spinner("Cargando imagen técnica..."):
            img, metadata = fetch_image(url)
            if img:
                display_optimized_image(img, caption=f"Origen: {url}")
                with st.expander("📊 Detalles Técnicos de la Imagen"):
                    m_cols = st.columns(4)
                    m_cols[0].metric("Formato", str(metadata.get('format')))
                    m_cols[1].metric("Ancho", f"{metadata.get('width')} px")
                    m_cols[2].metric("Alto", f"{metadata.get('height')} px")
                    m_cols[3].metric("Peso Est.", str(metadata.get('size')))
            else:
                st.error(f"Fallo en la descarga: {metadata}")
                st.info("💡 Asegúrate de que la URL sea directa a una imagen (jpg, png, webp).")
                
    with c_next:
        st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)
        if st.button("Siguiente ❯", disabled=(idx == total - 1), key="btn_n", use_container_width=True):
            st.session_state.carrusel_index += 1
            st.rerun()

else:
    st.warning("⚠️ La lista de URLs está vacía. Pega algunas direcciones arriba para empezar.")

st.markdown("---")
st.caption("🛠️ **Tip didáctico**: Esta herramienta permite al tutor validar rápidamente los recursos visuales antes de incluirlos en el temario.")
