import streamlit as st
import sys
from pathlib import Path

# Añadir el directorio raíz al path
sys.path.append(str(Path(__file__).parent))

from utils.data_loader import (
    cargar_bd_preguntas,
    seleccionar_preguntas,
    obtener_estadisticas
)

# Configuración de la página
st.set_page_config(
    page_title="Portada - IFCT0209",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS para el logo en el sidebar
st.markdown(
    """
    <style>
        [data-testid="stSidebarNav"] {
            background-image: url(app/assets/img/logo_sidebar.png); /* Fallback si path relativo falla */
            background-repeat: no-repeat;
            padding-top: 20px;
            background-position: 20px 20px;
        }
        /* Ajuste para intentar posicionar el logo en top del sidebar */
        section[data-testid="stSidebar"] > div > div:nth-child(1) {
            
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar Logo (Streamlit native method if available or custom img)
# st.logo("assets/img/logo_sidebar.png") # Streamlit 1.35+ feature, safer to use st.image in sidebar for compatibility

with st.sidebar:
    st.image("assets/img/logo_sidebar.png", use_container_width=True)

# Título principal
st.title("🎓 Portada - Curso de Operador de Sistemas Informáticos")
st.markdown("### IFCT0209 - Certificado de Profesionalidad")


st.markdown("---")

# Cargar base de datos
@st.cache_data
def cargar_datos():
    return cargar_bd_preguntas()

try:
    bd = cargar_datos()
    preguntas_todas = bd['preguntas']
    stats = obtener_estadisticas(preguntas_todas)
    
    # Mostrar información general
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total de Preguntas", stats['total'])
    
    with col2:
        st.metric("Preguntas del Curso", stats['por_origen'].get('curso', 0))
    
    with col3:
        st.metric("Preguntas IA (Enriquecidas)", stats['por_origen'].get('ia', 0))
    
    st.markdown("---")
    
    # Información sobre el curso
    with st.expander("ℹ️ Acerca de esta aplicación", expanded=False):
        st.markdown("""
        Esta aplicación te permite practicar para el examen del **Curso de Operador de Sistemas Informáticos (IFCT0209)**.
        
        **Características:**
        - ✅ Preguntas reales del curso oficial
        - 🤖 Preguntas adicionales generadas por IA para reforzar conceptos
        - 📚 Explicaciones didácticas detalladas
        - 🎯 Múltiples niveles de dificultad
        - 🔄 Configuración personalizable
        
        **Contenido actual:**
        - **Módulo MF0219_2**: Instalación y configuración de SO
          - UD1: Arquitecturas microinformáticas (Hardware, CPU, RAM, Almacenamiento)
          - UD2: Funciones del SO (Sistemas de archivos, Multitarea, Virtualización)
        
        **Estado**: Prototipo v0.1 con 30 preguntas para demostración
        """)
    
    # Sección de inicio
    st.header("🚀 Empezar a Practicar")
    
    st.info("""
    **👤 Modo Invitado**: Puedes realizar tests inmediatamente sin registro. 
    
    ⚠️ **Nota**: Tus resultados no se guardarán. Para tracking de progreso, contacta al administrador del curso.
    """)
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        if st.button("📝 Ir a Realizar Test", type="primary", use_container_width=True):
            st.switch_page("pages/01_📝_Realizar_Test.py")
    
    with col_b:
        if st.button("📊 Ver Estadísticas", use_container_width=True):
            st.info("Próximamente: Panel de estadísticas y progreso personal")
    
    st.markdown("---")
    
    # Estadísticas de la base de datos
    st.header("📊 Distribución de Preguntas")
    
    col_stats1, col_stats2 = st.columns(2)
    
    with col_stats1:
        st.subheader("Por Dificultad")
        for dif, count in sorted(stats['por_dificultad'].items()):
            porcentaje = (count / stats['total']) * 100
            st.progress(porcentaje / 100, text=f"{dif}: {count} ({porcentaje:.1f}%)")
    
    with col_stats2:
        st.subheader("Por Origen")
        for orig, count in sorted(stats['por_origen'].items()):
            porcentaje = (count / stats['total']) * 100
            emoji = "📚" if orig == "curso" else "🤖"
            st.progress(porcentaje / 100, text=f"{emoji} {orig.title()}: {count} ({porcentaje:.1f}%)")
    
    # Footer
    st.markdown("---")
    st.caption("💡 Desarrollado con Streamlit | Versión Prototipo 0.1.0")

except FileNotFoundError:
    st.error("""
    ❌ **Error**: No se encontró la base de datos de preguntas.
    
    Asegúrate de que existe el archivo `data/preguntas.json` en el directorio del proyecto.
    """)
except Exception as e:
    st.error(f"❌ **Error inesperado**: {str(e)}")
    st.exception(e)
