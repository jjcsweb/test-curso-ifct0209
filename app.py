import streamlit as st

# 1. Configuración Global de la Página (Router)
st.set_page_config(
    page_title="App IFCT0209 - Curso OSI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inyección de Estilos CSS (Basado en Playground/mis_funciones.py)
st.markdown("""
    <style>
        /* Eliminar espacio en blanco superior */
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 0.5rem;
        }
        /* Estilo para el logo en el sidebar (opcional si st.logo no basta) */
        [data-testid="stSidebarHeader"] {
            padding-top: 10px;
        }
    </style>
    """, unsafe_allow_html=True)

# 3. Título Estilizado 'Designed with Streamlit' (sidebar arriba)
with st.sidebar:
    st.markdown("""
        <div style="margin-top: -30px; margin-bottom: 20px;">
            <span style="color: rgb(61, 157, 243); font-family: 'Arial Black', sans-serif; font-size: 10px; font-style: italic;">
                Designed with Streamlit
            </span>
        </div>
        """, unsafe_allow_html=True)

# 4. Configuración del Logo
st.logo("assets/img/logo_sidebar.png", icon_image="assets/img/logo_sidebar.png")

# 5. Definición de la Estructura de Navegación
pages = {
    "Principal": [
        st.Page("pages/portada.py", title="Portada", icon="🏠"),
        st.Page("pages/ayuda.py", title="Ayuda y Recursos", icon="ℹ️"),
    ],
    "Actividades": [
        st.Page("pages/test.py", title="Realizar Test", icon="📝"),
        st.Page("pages/ejercicios.py", title="Ejercicios Interactivos", icon="📖"),
        st.Page("pages/flashcards.py", title="Flashcards Técnicas", icon="🗂️"),
    ],
    "Herramientas": [
        st.Page("pages/carrusel.py", title="Visor Carrusel", icon="🖼️"),
    ]
}



# 6. Inicializar Navegación
pg = st.navigation(pages)

# 7. Sección 'Acerca de' Didáctica y Extensa en el Sidebar
with st.sidebar:
    st.markdown("---")
    with st.expander("ℹ️ Objetivos y Arquitectura", expanded=False):
        st.markdown("""
        ### Prototipo v1.0 - Entorno de Aprendizaje
        
        Esta plataforma ha sido desarrollada como una herramienta integral para el alumno del curso **IFCT0209 (Operador de Sistemas Informáticos)**.
        
        #### 🎯 Objetivos Didácticos:
        - **Refuerzo de Conocimientos**: Mediante tests dinámicos que cubren todo el temario oficial.
        - **Resolución de Casos Reales**: Actividades prácticas con soluciones guiadas para aprender haciendo.
        - **Acceso Centralizado**: Toda tu documentación (Ficha, Unidades, PPTX) en un solo lugar.
        
        #### 🚀 Funcionalidades Clave:
        - **IA Enriquecida**: 40 preguntas generadas por modelos de IA para profundizar en temas críticos.
        - **Interactividad**: Soluciones mediante bloques colapsables.
        - **Flashcards Visuales**: Tarjetas técnicas interactivas para el refuerzo de hardware y arquitectura.
        - **Portabilidad**: Diseño responsive basado en *Streamlit*.

        
        **Desarrollado con**: Antigravity AI
        **Arquitecto**: Juan Cuevas
        *Diciembre 2025*
        """)

# 8. Ejecutar la página seleccionada
pg.run()

