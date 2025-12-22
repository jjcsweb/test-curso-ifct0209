import streamlit as st
import json
import os
from utils.img_utils import fetch_image, display_optimized_image

# Configuración de la página
st.title("🗂️ Flashcards de Estudio - IFCT0209")
st.markdown("Potencia tu memoria técnica con tarjetas interactivas de **doble cara (Anverso/Reverso)**.")

# --- Funciones de Carga ---
def cargar_flashcards():
    path = "data/flashcards.json"
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# --- Inicialización de Session State ---
if 'flashcards' not in st.session_state:
    st.session_state.flashcards = cargar_flashcards()

if 'indice_actual' not in st.session_state:
    st.session_state.indice_actual = 0

if 'revelado' not in st.session_state:
    st.session_state.revelado = False

if 'vistas' not in st.session_state:
    st.session_state.vistas = set()

# --- Lógica de Navegación ---
def siguiente_tarjeta():
    st.session_state.indice_actual = (st.session_state.indice_actual + 1) % len(st.session_state.flashcards)
    st.session_state.revelado = False

def anterior_tarjeta():
    st.session_state.indice_actual = (st.session_state.indice_actual - 1) % len(st.session_state.flashcards)
    st.session_state.revelado = False

def voltear_tarjeta():
    st.session_state.revelado = not st.session_state.revelado

def marcar_como_vista():
    st.session_state.vistas.add(st.session_state.indice_actual)
    siguiente_tarjeta()

# --- Interfaz ---
if st.session_state.flashcards:
    card = st.session_state.flashcards[st.session_state.indice_actual]
    
    # Barra de Progreso
    progreso = (len(st.session_state.vistas) / len(st.session_state.flashcards))
    st.progress(progreso, text=f"Aprendizaje: {len(st.session_state.vistas)} de {len(st.session_state.flashcards)} conceptos dominados")

    # Contenedor de la Tarjeta (Anverso/Reverso)
    with st.container(border=True):
        col_img, col_txt = st.columns([1.3, 1.5])
        
        # Determinar qué imagen mostrar según el estado de "revelado"
        img_url = card.get("imagen_respuesta") if st.session_state.revelado else card.get("imagen_pregunta")
        # Fallback si no hay imagen de respuesta específica
        if not img_url and st.session_state.revelado:
            img_url = card.get("imagen_pregunta")

        with col_img:
            if img_url:
                with st.spinner("Descargando media..."):
                    img, error = fetch_image(img_url)
                    if img:
                        label = "🔍 REVERSO (Respuesta)" if st.session_state.revelado else "❔ ANVERSO (Pregunta)"
                        st.caption(label)
                        display_optimized_image(img, metadata=error if isinstance(error, dict) else None)

                    else:
                        st.warning(f"Error de carga: {error}")
            else:
                st.info("Sin soporte visual para esta cara.")
        
        with col_txt:
            st.caption(f"Categoría: {card['tema']}")
            if not st.session_state.revelado:
                st.subheader("Pregunta:")
                st.markdown(f"#### {card['pregunta']}")
                if st.button("🔄 Voltear Tarjeta", use_container_width=True, type="primary"):
                    voltear_tarjeta()
                    st.rerun()
            else:
                st.subheader("¡Respuesta!")
                st.success(f"**{card['respuesta']}**")
                st.info(f"**Explicación:** {card['explicacion']}")
                if st.button("🔄 Volver al Frente", use_container_width=True):
                    voltear_tarjeta()
                    st.rerun()

    # Controles de Navegación
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.button("⬅️ Anterior", on_click=anterior_tarjeta, use_container_width=True)
    
    with col2:
        st.button("🔄 Reiniciar Vista", on_click=lambda: setattr(st.session_state, 'revelado', False), use_container_width=True)
    
    with col3:
        if st.button("✅ ¡Lo sé!", on_click=marcar_como_vista, use_container_width=True):
            st.toast("¡Concepto guardado en memoria!")
            
    with col4:
        st.button("Siguiente ➡️", on_click=siguiente_tarjeta, use_container_width=True)

    # Info footer
    st.markdown("---")
    st.caption("🚀 **Tecnología Flashcards v1.1.2**: Doble imagen dinámica con cabeceras anti-bloqueo y gestión de estado avanzada.")

else:
    st.warning("⚠️ No se encontraron flashcards cargadas.")
