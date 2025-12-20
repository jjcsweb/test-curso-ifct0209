import streamlit as st
import os

# Configuración de la página
st.set_page_config(
    page_title="Ejercicios IFCT0209",
    page_icon="📖",
    layout="wide"
)

# Diccionario de estructura de ejercicios
MODULOS = {
    "MF0219_2: Instalación y configuración de SO": [
        {"title": "01: Unidades de Medida", "file": "modulo_1/MF0219_2_UD1_EX01.md"},
        {"title": "02: Unidades de Medida (Cálculos)", "file": "modulo_1/MF0219_2_UD1_EX02.md"},
        {"title": "03: Introducción a los SO", "file": "modulo_1/MF0219_2_UD1_EX03.md"},
        {"title": "04: Hardware General", "file": "modulo_1/MF0219_2_UD1_EX04.md"},
        {"title": "05: Hardware Placa Base", "file": "modulo_1/MF0219_2_UD1_EX05.md"},
        {"title": "06: Hardware CPU", "file": "modulo_1/MF0219_2_UD1_EX06.md"},
        {"title": "07: Hardware RAM (Parte 1)", "file": "modulo_1/MF0219_2_UD1_EX07.md"},
        {"title": "08: Hardware RAM (Parte 2)", "file": "modulo_1/MF0219_2_UD1_EX08.md"},
        {"title": "09: Hardware ROM", "file": "modulo_1/MF0219_2_UD1_EX09.md"},
        {"title": "10: Hardware Periféricos", "file": "modulo_1/MF0219_2_UD1_EX10.md"},
        {"title": "11: Almacenamiento", "file": "modulo_1/MF0219_2_UD1_EX11.md"},
        {"title": "12: Buses", "file": "modulo_1/MF0219_2_UD1_EX12.md"},
        {"title": "13: Sistemas Operativos", "file": "modulo_1/MF0219_2_UD2_EX13.md"},
        {"title": "14: Sistemas de Archivos", "file": "modulo_1/MF0219_2_UD2_EX14.md"},
        {"title": "15: Versiones de Windows", "file": "modulo_1/MF0219_2_UD2_EX15.md"},
    ],

    "MF0220_2: Implantación de redes locales": [],
    "MF0221_2: Instalación de aplicaciones": [],
    "MF0222_2: Aplicaciones microinformáticas": [],
}

# Sidebar: Selección de Módulo
st.sidebar.title("📚 Navegación")
modulo_seleccionado = st.sidebar.selectbox(
    "Selecciona el Módulo Informativo",
    list(MODULOS.keys())
)

st.sidebar.markdown("---")

# Sidebar: Selección de Ejercicio
ejercicios_disponibles = MODULOS[modulo_seleccionado]

if ejercicios_disponibles:
    ejercicio_nombres = [e["title"] for e in ejercicios_disponibles]
    ejercicio_seleccionado_nombre = st.sidebar.radio(
        "Ejercicios disponibles:",
        ejercicio_nombres
    )
    
    # Obtener el archivo correspondiente
    ejercicio_data = next(e for e in ejercicios_disponibles if e["title"] == ejercicio_seleccionado_nombre)
    file_path = f"data/ejercicios/{ejercicio_data['file']}"
    
    # Contenido principal
    st.title(f"📖 {ejercicio_seleccionado_nombre}")
    
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            st.markdown(content, unsafe_allow_html=True)
    else:
        st.warning(f"⚠️ El archivo `{ejercicio_data['file']}` está en proceso de conversión.")
        st.info("Estamos traduciendo los contenidos de los ejercicios `.docx` originales a Markdown interactivo.")
else:
    st.title(f"📖 {modulo_seleccionado}")
    st.info("Este módulo aún no tiene ejercicios disponibles.")
    st.markdown("""
    Esta sección se irá completando a medida que avancemos en el plan de desarrollo.
    
    El **Módulo 1 (MF0219_2)** es el que contiene actualmente los 15 ejercicios del curso.
    """)

# Footer del Sidebar
st.sidebar.markdown("---")
st.sidebar.caption("💡 IFCT0209 - Operador de Sistemas")
