import streamlit as st
import os

st.set_page_config(
    page_title="Ayuda - IFCT0209",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ Centro de Ayuda y Recursos")
st.markdown("---")

# Creación de pestañas
tab1, tab2, tab3, tab4 = st.tabs(["📋 Ficha del Curso", "📚 Módulos Formativos", "💾 Repositorio", "🎥 Multimedia"])

# --- TAB 1: FICHA DEL CURSO ---
with tab1:
    st.header("Ficha Técnica IFCT0209")
    st.markdown("""
    Aquí puedes consultar la ficha oficial del Certificado de Profesionalidad.
    Incluye información sobre las competencias generales, entorno profesional y duración.
    """)
    
    col_pdf, col_info = st.columns([1, 2])
    
    with col_pdf:
        pdf_path = "assets/docs/IFCT0209_ficha.pdf"
        if os.path.exists(pdf_path):
            with open(pdf_path, "rb") as f:
                pdf_bytes = f.read()
            st.download_button(
                label="📥 Descargar Ficha PDF",
                data=pdf_bytes,
                file_name="IFCT0209_ficha.pdf",
                mime="application/pdf",
                use_container_width=True
            )
            st.success("Archivo disponible para descarga.")
        else:
            st.error("⚠️ El archivo de la ficha no se encuentra en el servidor.")
    
    with col_info:
        st.info("""
        **Nivel**: 2  
        **Familia Profesional**: Informática y Comunicaciones  
        **Área Profesional**: Sistemas y telemática  
        **Duración Total**: 600 horas (520h formación + 80h prácticas)
        """)

# --- TAB 2: MÓDULOS FORMATIVOS ---
with tab2:
    st.header("Estructura Modular del Curso")
    st.markdown("A continuación se detallan los contenidos de los 4 módulos formativos que componen el certificado.")
    
    # Diccionario de archivos de temario
    modulos_files = {
        "MF0219_2": "MF0219_2: Instalación y configuración de sistemas operativos.md",
        "MF0220_2": "MF0220_2: Implantación de los elementos de la red local.md",
        "MF0221_2": "MF0221_2: Instalación y configuración de aplicaciones informáticas .md",
        "MF0222_2": "MF0222_2: Aplicaciones microinformáticas.md"
    }
    
    for cod_modulo, filename in modulos_files.items():
        base_path = "data/temario/"
        full_path = os.path.join(base_path, filename)
        
        # Leemos el título del markdown si es posible, o usamos el nombre del archivo limpio
        titulo_mostrar = filename.replace(".md", "")
        
        with st.expander(f"📘 {titulo_mostrar}", expanded=False):
            if os.path.exists(full_path):
                with open(full_path, "r", encoding="utf-8") as f:
                    content = f.read()
                st.markdown(content)
            else:
                st.warning(f"⚠️ No se encontró el archivo de contenido para {cod_modulo}")

# --- TAB 3: REPOSITORIO ---
with tab3:
    st.header("Repositorio de Material Didáctico")
    st.info("🚧 Sección en construcción. Próximamente encontrarás aquí las presentaciones PPTX y los documentos de apoyo.")
    
    st.markdown("### Estructura prevista:")
    st.code("""
    /Repositorio
      ├── /Presentaciones (PPTX)
      ├── /Manuales (PDF)
      └── /Ejercicios (DOCX)
    """)

# --- TAB 4: MULTIMEDIA ---
with tab4:
    st.header("Galería Multimedia")
    st.info("🚧 Aquí se subirán grabaciones y demostraciones del uso de la aplicación.")
    
    col_v1, col_v2 = st.columns(2)
    with col_v1:
        st.markdown("#### Demo de Uso de la App")
        st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ") # Placeholder
        st.caption("Ejemplo de integración de video")

