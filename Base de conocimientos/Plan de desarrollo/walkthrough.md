# Walkthrough: Fase 2 - Página de Ejercicios Interactivos

## 🎯 Hitos Alcanzados

Se ha implementado con éxito la nueva sección de **Ejercicios**, transformando el material teórico en recursos interactivos de aprendizaje.

### 📖 Nueva Página de Ejercicios
- **Ubicación**: `pages/02_📖_Ejercicios.py`.
- **Navegación**: Menú jerárquico que cubre los 4 módulos del curso.
- **Interactividad**: Uso de bloques `<details>` para ocultar las soluciones, permitiendo al alumno ponerse a prueba antes de ver la respuesta.

### 🏗️ Contenido Didáctico (15 Actividades)
Se han convertido íntegramente los 15 archivos `.docx` originales a Markdown enriquecido:
- **UD1 (12 Ejercicios)**: Unidades de Medida, Introducción a SO, Hardware General, Placa Base, CPU, RAM, ROM, Periféricos, Almacenamiento y Buses.
- **UD2 (3 Ejercicios)**: Conceptos de SO, Sistemas de Archivos y Evolución de Windows.

### 🖼️ Demostración Visual

````carousel
![Vista de un ejercicio (Hardware General) con la solución desplegada](/home/jjdegranada/.gemini/antigravity/brain/0d8278d2-39b7-4a03-ad9b-f22a48064445/expanded_solution_ex04_1766228898352.png)
<!-- slide -->
![Grabación del flujo de navegación y uso de desplegables](/home/jjdegranada/.gemini/antigravity/brain/0d8278d2-39b7-4a03-ad9b-f22a48064445/ejercicios_interactivos_demo_v2_1766228827340.webp)
````

## 🛠️ Mejoras Técnicas
- **Estructura Modular**: Los ejercicios residen en `data/ejercicios/` y se cargan dinámicamente.
- **Diseño Responsivo**: La navegación en el sidebar se adapta a la selección del módulo.

## 🚀 Próximamente
- Fase 3: Integración con Supabase para persistencia de resultados y perfiles de usuario.
