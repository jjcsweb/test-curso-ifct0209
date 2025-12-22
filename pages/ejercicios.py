import streamlit as st
import os
import re

# Configuración de la página
st.set_page_config(page_title="Actividades - Ejercicios Interactivos", page_icon="📖", layout="wide")

# Diccionario de estructura de ejercicios (ID y ruta)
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

# --- 1. Sidebar: Navegación ---
st.sidebar.title("📚 Ejercicios IFCT0209")
modulo_seleccionado = st.sidebar.selectbox("Selecciona el Módulo", list(MODULOS.keys()))
st.sidebar.divider()

ejercicios_disponibles = MODULOS[modulo_seleccionado]

if ejercicios_disponibles:
    ejercicio_nombres = [e["title"] for e in ejercicios_disponibles]
    ejercicio_nombre = st.sidebar.radio("Actividades:", ejercicio_nombres)
    
    ejercicio_data = next(e for e in ejercicios_disponibles if e["title"] == ejercicio_nombre)
    file_path = f"data/ejercicios/{ejercicio_data['file']}"
    
    st.title(f"📖 {ejercicio_nombre}")
    
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            full_content = f.read()
            
        # --- 2. Lógica de Segmentación Robusta ---
        
        # A. Eliminar el título duplicado (primera línea si es # )
        lines = full_content.split('\n')
        if lines and lines[0].startswith('# '):
            full_content = '\n'.join(lines[1:]).strip()

        # B. Extraer bloque de soluciones
        # Buscamos desde el cabecero de soluciones hasta el final
        sol_match = re.search(r"(##.*Soluciones Sugeridas.*)", full_content, flags=re.DOTALL | re.IGNORECASE)
        soluciones_block = sol_match.group(1) if sol_match else ""
        
        # Contenido sin soluciones para separar Descripción de Enunciados
        content_no_sol = full_content.replace(soluciones_block, "").strip()
        
        # C. Separar Descripción de Enunciados (primer cabecero ##)
        split_match = re.search(r"(^##\s+.*)", content_no_sol, flags=re.MULTILINE)
        
        if split_match:
            description = content_no_sol[:split_match.start()].strip()
            enunciados = content_no_sol[split_match.start():].strip()
        else:
            description = content_no_sol
            enunciados = ""

        # --- 3. Renderizado Ordenado ---
        
        # 1. Descripción
        if description:
            st.markdown(description, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
        
        # 2. Soluciones (Expander)
        if soluciones_block:
            # Limpieza de etiquetas HTML para el expander
            clean_sol = soluciones_block
            clean_sol = re.sub(r"<details>.*</summary>", "", clean_sol, flags=re.DOTALL | re.IGNORECASE)
            clean_sol = clean_sol.replace("</details>", "").replace("## 💡 Soluciones Sugeridas", "").strip()
            
            with st.expander("✅ Ver Soluciones Sugeridas (Tablas Numeradas)", expanded=False):
                st.markdown(clean_sol, unsafe_allow_html=True)
        
        st.divider()

        # 3. Enunciados (Preguntas)
        if enunciados:
            st.markdown(enunciados, unsafe_allow_html=True)
            
    else:
        st.warning(f"⚠️ El archivo `{ejercicio_data['file']}` no está disponible.")
else:
    st.title(f"📖 {modulo_seleccionado}")
    st.info("Este módulo aún no tiene ejercicios disponibles.")

st.sidebar.divider()
st.sidebar.caption("🚀 v2.3.2 - UX Solutions Flow Fix")
