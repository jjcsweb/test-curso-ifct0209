import streamlit as st
import sys
from pathlib import Path
import random

# Añadir el directorio raíz al path
sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import (
    cargar_bd_preguntas,
    seleccionar_preguntas,
    obtener_estadisticas
)

# Configuración de la página
st.set_page_config(
    page_title="Realizar Test",
    page_icon="📝",
    layout="wide"
)

# Título
st.title("📝 Realizar Test")

# Sidebar con configuración
st.sidebar.header("⚙️ Configuración del Test")

# Cargar datos
@st.cache_data
def cargar_datos():
    return cargar_bd_preguntas()

bd = cargar_datos()
preguntas_todas = bd['preguntas']

# Configuración
num_preguntas = st.sidebar.slider(
    "Número de preguntas",
    min_value=5,
    max_value=min(30, len(preguntas_todas)),
    value=10,
    help="Selecciona cuántas preguntas quieres en tu test"
)

dificultad = st.sidebar.selectbox(
    "Nivel de dificultad",
    options=["Todas", "Baja", "Media", "Alta"],
    index=0,
    help="Filtra preguntas por nivel de dificultad"
)

num_opciones = st.sidebar.radio(
    "Opciones por pregunta",
    options=[2, 3, 4],
    index=2,
    horizontal=True,
    help="Cuántas opciones de respuesta mostrar"
)

# Inicializar session_state
if 'test_iniciado' not in st.session_state:
    st.session_state.test_iniciado = False
if 'preguntas_test' not in st.session_state:
    st.session_state.preguntas_test = []
if 'respuestas_usuario' not in st.session_state:
    st.session_state.respuestas_usuario = {}
if 'test_completado' not in st.session_state:
    st.session_state.test_completado = False

# Botón para generar test
if not st.session_state.test_iniciado:
    st.info("👋 Configura tu test en la barra lateral y haz clic en 'Generar Test' para empezar")
    
    if st.button("🎲 Generar Nuevo Test", type="primary"):
        # Seleccionar preguntas
        preguntas_seleccionadas = seleccionar_preguntas(
            preguntas_todas,
            num_preguntas=num_preguntas,
            dificultad=dificultad if dificultad != "Todas" else None,
            num_opciones=num_opciones
        )
        
        st.session_state.preguntas_test = preguntas_seleccionadas
        st.session_state.test_iniciado = True
        st.session_state.respuestas_usuario = {}
        st.session_state.test_completado = False
        st.rerun()

else:
    # Mostrar test
    if not st.session_state.test_completado:
        st.success(f"✅ Test generado: {len(st.session_state.preguntas_test)} preguntas")
        
        # Formulario del test
        with st.form("test_form"):
            st.markdown("### Responde todas las preguntas:")
            
            for i, pregunta in enumerate(st.session_state.preguntas_test, 1):
                st.markdown(f"**{i}. {pregunta['enunciado']}**")
                
                # Badges de información
                col_info1, col_info2, col_info3 = st.columns([1, 1, 2])
                with col_info1:
                    st.caption(f"🏷️ {pregunta['dificultad']}")
                with col_info2:
                    emoji_origen = "📚" if pregunta['origen'] == 'curso' else "🤖"
                    st.caption(f"{emoji_origen} {pregunta['origen'].title()}")
                with col_info3:
                    st.caption(f"📖 {pregunta['tema']}")
                
                # Opciones de respuesta
                respuesta = st.radio(
                    f"Opciones pregunta {i}",
                    options=pregunta['opciones'],
                    key=f"pregunta_{i}",
                    label_visibility="collapsed"
                )
                
                # Guardar respuesta
                st.session_state.respuestas_usuario[pregunta['id_pregunta']] = respuesta
                
                st.markdown("---")
            
            # Botón de enviar
            submitted = st.form_submit_button("📤 Enviar Test", type="primary", use_container_width=True)
            
            if submitted:
                st.session_state.test_completado = True
                st.rerun()
    
    else:
        # Mostrar resultados
        st.balloons()
        st.success("🎉 ¡Test completado!")
        
        # Calcular resultados
        aciertos = 0
        fallos = 0
        
        for pregunta in st.session_state.preguntas_test:
            respuesta_usuario = st.session_state.respuestas_usuario.get(pregunta['id_pregunta'])
            if respuesta_usuario == pregunta['respuesta_correcta']:
                aciertos += 1
            else:
                fallos += 1
        
        total = len(st.session_state.preguntas_test)
        porcentaje = (aciertos / total) * 100 if total > 0 else 0
        
        # Resumen
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("✅ Aciertos", f"{aciertos}/{total}")
        with col2:
            st.metric("❌ Fallos", f"{fallos}/{total}")
        with col3:
            st.metric("📊 Porcentaje", f"{porcentaje:.1f}%")
        
        # Mensaje de motivación
        if porcentaje >= 90:
            st.success("🌟 ¡Excelente! Dominas muy bien el material")
        elif porcentaje >= 70:
            st.info("👍 ¡Buen trabajo! Vas por buen camino")
        elif porcentaje >= 50:
            st.warning("📖 Sigue practicando. Repasa los conceptos fallados")
        else:
            st.error("💪 No te desanimes. Revisa el material y vuelve a intentarlo")
        
        st.markdown("---")
        
        # Detalle pregunta por pregunta
        st.header("📋 Revisión Detallada")
        
        for i, pregunta in enumerate(st.session_state.preguntas_test, 1):
            respuesta_usuario = st.session_state.respuestas_usuario.get(pregunta['id_pregunta'])
            es_correcta = respuesta_usuario == pregunta['respuesta_correcta']
            
            with st.expander(f"{'✅' if es_correcta else '❌'} Pregunta {i}: {pregunta['enunciado'][:60]}..."):
                st.markdown(f"**{pregunta['enunciado']}**")
                st.caption(f"🏷️ {pregunta['dificultad']} | 📖 {pregunta['tema']} | {('📚 Curso' if pregunta['origen']=='curso' else '🤖 IA')}")
                
                st.markdown(f"**Tu respuesta:** {respuesta_usuario}")
                st.markdown(f"**Respuesta correcta:** {pregunta['respuesta_correcta']}")
                
                if es_correcta:
                    st.success("✅ ¡Correcto!")
                else:
                    st.error("❌ Incorrecto")
                
                # Explicación
                st.info(f"**💡 Explicación:**\n\n{pregunta['explicacion_valiosa']}")
                
                if not es_correcta:
                    st.warning(f"**⚠️ Error común:**\n\n{pregunta['explicacion_error_comun']}")
        
        # Botones de acción
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("🔄 Nuevo Test", type="primary", use_container_width=True):
                st.session_state.test_iniciado = False
                st.session_state.preguntas_test = []
                st.session_state.respuestas_usuario = {}
                st.session_state.test_completado = False
                st.rerun()
        
        with col_b:
            if st.button("🏠 Volver al Inicio", use_container_width=True):
                st.switch_page("app.py")
