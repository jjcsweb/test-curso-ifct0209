# Plan de Implementación: App de Tests IFCT0209 (ACTUALIZADO)

## 🏗️ Hoja de Ruta Detallada

### Fase 1: Sincronización y Content Generation (COMPLETADO)
- [x] Generación masiva de 150 preguntas para MF0219_2.
- [x] Validación de integridad con scripts automáticos.
- [x] Sincronización con repositorio central en GitHub.

### Fase 2: Página de Ejercicios Interactivos (COMPLETADO)
- [x] Transformación de 15 actividades a Markdown.
- [x] Implementación de página con soluciones desplegables.

### Fase 3: Rediseño, Organización y Ayuda (ACTUAL)

> [!NOTE]
> Basado en el prompt `Proyecto_flashcard.md`.

**1. Identidad Visual y Navegación:**
- **Renombrado**: Cambiar la página principal de `Inicio` a `Portada`.
- **Branding**: Insertar logo (`logo_sidebar.png`) en la cabecera del sidebar mediante inyección CSS.
- **Refactorización**: Organizar `data/ejercicios` en subcarpetas por módulo (`/modulo_1`).

**2. Página de Ayuda (`03_ℹ️_Ayuda.py`):**
Implementación de una interfaz con pestañas (Tabs):
- **Tab 1: Ficha**: Visualización/descarga de `IFCT0209_ficha.pdf`.
- **Tab 2: Módulos**:
    - Breve explicación introductoria.
    - 4 Desplegables (`st.expander`) cargando dinámicamente el contenido de:
        - `MF0219_2: Instalación y configuración de sistemas operativos.md`
        - `MF0220_2: Implantación de los elementos de la red local.md`
        - `MF0221_2: Instalación y configuración de aplicaciones informáticas .md`
        - `MF0222_2: Aplicaciones microinformáticas.md`
- **Tab 3: Repositorio**: Área de descargas para material didáctico (`.pptx`, `.docx`).
- **Tab 4: Multimedia**: Galería de grabaciones de uso de la app.


### Fase 4: Proyecto Flashcards (Próximamente)
Sistema de estudio visual basado en "Tarjetas de Memoria".
- **Concepto**: Prioridad calidad vs cantidad.
- **Formato**: Imagen + Pregunta Interactiva.
- **Fuente**: Basado en documentos del curso y ejercicios clave.

### Fase 5: Persistencia y Administración (Futuro)
- Supabase (Usuarios/Tracking) y Panel Admin.

## 📦 Cambios en Estructura de Archivos
```
test_curso/
├── app.py                      # Renombrar en UI a "Portada"
├── pages/
│   ├── 01_📝_Realizar_Test.py
│   ├── 02_📖_Ejercicios.py     # Actualizar rutas a modulo_1
│   └── 03_ℹ️_Ayuda.py          # [NUEVO]
├── data/
│   └── ejercicios/
│       └── modulo_1/           # [MOVER] Archivos .md aquí
└── assets/
    ├── logo_sidebar.png        # [NUEVO] Copiar desde Base de conocimientos
    └── docs/                   # [NUEVO] Para descargas PDF/PPTX
```
