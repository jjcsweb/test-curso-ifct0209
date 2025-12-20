# Plan de Implementación: App de Tests IFCT0209 (RECONSTRUCCIÓN COMPLETA)

## 📋 Resumen Ejecutivo
Desarrollo de una aplicación web interactiva en **Streamlit** para evaluar conocimientos del **Curso Oficial IFCT0209 - Operador de Sistemas Informáticos**.

**Estado Actual**: v0.2 con 150 preguntas validadas (110 curso, 40 IA).

---

## 🎓 Estructura del Curso
| Código | Módulo | Estado Actual |
|--------|--------|---------------|
| **MF0219_2** | Instalación y configuración de SO | ✅ 150 preguntas / 15 ejercicios |
| **MF0220_2** | Implantación de redes locales | ⏳ Por desarrollar |
| **MF0221_2** | Instalación de aplicaciones | ⏳ Por desarrollar |
| **MF0222_2** | Aplicaciones microinformáticas | ⏳ Por desarrollar |

---

## 🏗️ Hoja de Ruta Detallada

### Fase 1: Sincronización y Content Generation (COMPLETADO)
- [x] Generación masiva de 150 preguntas para MF0219_2.
- [x] Validación de integridad con scripts automáticos.
- [x] Sincronización con repositorio central en GitHub.

### Fase 2: Página de Ejercicios Interactivos (ACTUAL)

> [!NOTE]
> Basado en el nuevo prompt `Proyecto_ejercicios.md`.

Transformación de las 15 actividades prácticas de la UD1 y UD2 en una sección dedicada dentro de la app.

**Propuesta Técnica:**
1.  **Conversión**: Pasar los 15 archivos `.docx` a Markdown enriquecido.
2.  **Interfaz multipágina**: Nueva entrada en `pages/02_📖_Ejercicios.py`.
3.  **Navegación**: Menú en sidebar con estructura de árbol (4 Módulos -> Temas -> Ejercicios).
4.  **Interactividad**: Uso de `st.expander` para ocultar las soluciones didácticas.

**Módulos a Estructurar:**
1.  **MF0219_2**: Instalación y configuración de SO.
2.  **MF0220_2**: Implantación de redes locales.
3.  **MF0221_2**: Instalación de aplicaciones.
4.  **MF0222_2**: Aplicaciones microinformáticas.

### Fase 3: Persistencia y Usuarios (PRÓXIMAMENTE)
- **Tecnología**: Supabase (PostgreSQL).
- **Funcionalidades**:
  - Registro e inicio de sesión de alumnos.
  - Tracking de progreso individual.
  - Almacenamiento de resultados históricos de tests.

### Fase 4: Panel de Administración
- **Editor de contenidos**: Interfaz web para subir preguntas y ejercicios sin tocar el código.
- **Estadísticas globales**: Visualización del rendimiento de todos los alumnos.

---

## 🗄️ Estrategia de Contenido: Dual-Source
- **Origen Curso**: Extracción fiel de los ejercicios oficiales.
- **Origen IA**: Casos prácticos, troubleshooting y enriquecimiento didáctico.

## 📦 Esquema de Datos
- **Preguntas**: `data/preguntas.json` (Validado contra `preguntas_schema.json`).
- **Ejercicios**: `data/ejercicios/` (Directorio de archivos `.md`).

---

## 🎨 Diseño de Interfaz
- **Clean & Modern**: Uso de componentes nativos de Streamlit con un diseño limpio.
- **Feedback inmediato**: Explicaciones detalladas en tests y soluciones claras en ejercicios.
- **Navegación Intuitiva**: Sidebar organizado por jerarquía del curso.
