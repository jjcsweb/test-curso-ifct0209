import streamlit as st
import json
import os

# Configuración de la página (El config global lo lleva app.py)
st.title("🗂️ Flashcards de Estudio - IFCT0209")
st.markdown("Potencia tu memoria visual y técnica con tarjetas interactivas de alta calidad.")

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

def marcar_como_vista():
    st.session_state.vistas.add(st.session_state.indice_actual)
    siguiente_tarjeta()

# --- Interfaz ---
if st.session_state.flashcards:
    card = st.session_state.flashcards[st.session_state.indice_actual]
    
    # Barra de Progreso
    progreso = (len(st.session_state.vistas) / len(st.session_state.flashcards))
    st.progress(progreso, text=f"Progreso: {len(st.session_state.vistas)} de {len(st.session_state.flashcards)} tarjetas aprendidas")

    # Contenedor de la Tarjeta
    with st.container(border=True):
        col_img, col_txt = st.columns([1, 1.5])
        
        with col_img:
            if card.get("imagen_url"):
                st.image(card["imagen_url"], use_container_width=True)
            else:
                st.info("Sin imagen disponible")
        
        with col_txt:
            st.caption(f"Tema: {card['tema']}")
            st.subheader("Pregunta:")
            st.markdown(f"#### {card['pregunta']}")
            
            if st.button("🔍 Revelar Respuesta", use_container_width=True, type="primary") or st.session_state.revelado:
                st.session_state.revelado = True
                st.markdown("---")
                st.success(f"**Respuesta:** {card['respuesta']}")
                st.info(f"**Explicación:** {card['explicacion']}")

    # Controles de Navegación
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.button("⬅️ Anterior", on_click=anterior_tarjeta, use_container_width=True)
    
    with col2:
        st.button("🔄 Reiniciar", on_click=lambda: setattr(st.session_state, 'revelado', False), use_container_width=True)
    
    with col3:
        if st.button("✅ ¡Lo sé!", on_click=marcar_como_vista, use_container_width=True):
            st.toast("¡Genial! Tarjeta marcada como aprendida.")
            
    with col4:
        st.button("Siguiente ➡️", on_click=siguiente_tarjeta, use_container_width=True)

    # Info lateral/inferior
    st.markdown("---")
    st.markdown("### 💡 Instrucciones")
    st.write("1. Mira la imagen y lee la pregunta.\n2. Intenta responder mentalmente antes de pulsar **Revelar**.\n3. Si conoces la respuesta, pulsa **¡Lo sé!** para avanzar y marcar el progreso.")

else:
    st.warning("⚠️ No se encontraron flashcards cargadas. Asegúrate de que `data/flashcards.json` existe y tiene el formato correcto.")
    if st.button("Intentar recargar datos"):
        st.session_state.flashcards = cargar_flashcards()
        st.rerun()
