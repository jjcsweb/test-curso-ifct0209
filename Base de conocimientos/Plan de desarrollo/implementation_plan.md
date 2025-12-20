# Plan de Implementación: App de Tests IFCT0209 (ACTUALIZADO)

## 🏗️ Hoja de Ruta Detallada

### Fase 1: Sincronización y Content Generation (COMPLETADO)
- [x] Generación masiva de 150 preguntas para MF0219_2.
- [x] Validación de integridad con scripts automáticos.
- [x] Sincronización con repositorio central en GitHub.

### Fase 2: Página de Ejercicios Interactivos (COMPLETADO)
- [x] Transformación de 15 actividades a Markdown.
- [x] Implementación de página con soluciones desplegables.

### Fase 3: Rediseño, Organización y Ayuda (EN PROCESO)
- [x] Identidad Visual y Navegación (Logo, CSS).
- [x] Página de Ayuda (`03_ℹ️_Ayuda.py`).
- [x] Refactorización de directorios de ejercicios.
- [ ] **Migración a `st.navigation` (v1.0)**:
    - Implementar Router en `app.py`.
    - Renombrar "app" a "Portada" en menú.
    - Actualizar logo usando `st.logo`.
    - Expandir sección "Acerca de".

### Fase 4: Proyecto Flashcards (Calidad Visual)
Sistema de estudio basado en tarjetas de memoria interactivas para reforzar conceptos visuales.

**1. Filosofía de Diseño:**
- **Prioridad**: Calidad sobre cantidad. Centrado en identificar componentes físicos y esquemas lógicos.
- **Interactividad**: Efecto "Flip" (Giro) para ver la respuesta.
- **Gamificación**: Botones de "Lo sé" / "Repasar" para autogestión del estudio.

**2. Componentes de una Flashcard:**
- **Anverso (Front)**: Imagen de alta calidad + Pregunta corta.
- **Reverso (Back)**: Término técnico + Explicación "Flash" (máximo 2 párrafos) + Tag de tema.

**3. Categorías Iniciales (MF0219_2):**
- **Hardware**: Identificación de conectores (SATA, ATX, PCIe), sockets de CPU y tipos de RAM.
- **Software**: Iconos de sistemas de archivos, esquemas de particionado (MBR vs GPT) y modos de CPU.
- **Mantenimiento**: Herramientas físicas y capturas de herramientas de diagnóstico.

**4. Arquitectura Técnica:**
- **Almacenamiento**: `data/flashcards.json`.
- **Media**: Carpeta `assets/flashcards/` para imágenes optimizadas.
- **UI**: Uso de `st.components.v1.html` para un efecto de giro fluido o botones de alternancia en Streamlit.


### Fase 5: Persistencia y Administración (Futuro)
- Supabase (Usuarios/Tracking) y Panel Admin.

## 📦 Cambios en Estructura de Archivos
```
test_curso/
├── app.py                      # Router principal (st.navigation)
├── pages/
│   ├── 01_📝_Realizar_Test.py  # Página mapeada
│   ├── 02_📖_Ejercicios.py     # Página mapeada
│   └── 03_ℹ️_Ayuda.py          # Página mapeada
├── data/
│   └── ejercicios/modulo_1/    # Ejercicios UD1/UD2
└── assets/
    ├── img/logo_sidebar.png    # Logo
    └── docs/                   # PDFs
```
