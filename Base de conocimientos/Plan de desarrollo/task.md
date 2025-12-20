# Proyecto: App de Tests - Curso de Operador de Sistemas Informáticos

## Fase 0: Análisis y Extracción de Contenido Existente
- [x] Analizar estructura del curso (4 módulos, múltiples UDs)
- [x] Crear utilidad de extracción de DOCX
- [x] Revisar ejercicios existentes (UD1: 12 ejercicios, UD2: 3 ejercicios)
- [x] Inventariar todos los archivos .docx y .pptx disponibles
- [/] Extraer contenido de ejercicios (prototipo: 2-3 ejercicios)
- [x] Documentar estructura y patrones de preguntas actuales

## Fase 1: Diseño de Estructura de Datos y Conversión
### 1.1 Esquema JSON Definitivo
- [x] Definir campos del JSON (incluir campo `origen: curso|ia`)
- [x] Diseñar sistema de categorización por módulo/UD/tema
- [x] Establecer niveles de dificultad coherentes
- [x] Crear validador de esquema JSON

### 1.2 Conversión de Preguntas Existentes (Prototipo)
- [x] Convertir 20 preguntas de ejercicios a JSON
- [x] Transformar preguntas de tipo:
  - [x] Preguntas de conversión/cálculo (ej: unidades de medida)
  - [x] Preguntas conceptuales (ej: definiciones de SO, CPU, RAM)
  - [x] Preguntas sobre hardware (placas base, BIOS/UEFI)
- [x] Añadir explicaciones valiosas a cada pregunta
- [x] Añadir explicaciones de errores comunes

## Fase 2: Generación de Contenido IA (Enriquecimiento 50%) - PROTOTIPO
### 2.1 Análisis de Contenido Base
- [x] Identificar gaps de conocimiento en ejercicios base

### 2.2 Generación de preguntas_ia
- [x] **Módulo MF0219 (10 preguntas IA generadas):**
  - [x] Almacenamiento moderno (SSD vs HDD, NVMe)
  - [x] RAM avanzada (DDR4 vs DDR5)
  - [x] Sistemas de archivos (NTFS, FAT32)
  - [x] Virtualización y máquinas virtuales
  - [x] Gestión de memoria (Swap/Paginación)
  - [x] UEFI vs BIOS Legacy
  - [x] CPU Caché (L1, L2, L3)
  - [x] Estados de procesos
  - [x] Buses de expansión (PCIe)
### 2.1 Análisis de Contenido Base
- [ ] Revisar todos los .docx y .pptx del temario
- [ ] Identificar conceptos clave por cada UD
- [ ] Detectar gaps de conocimiento no cubiertos en ejercicios

### 2.2 Generación de preguntas_ia
- [ ] **Módulo MF0219 (Sistemas Operativos):**
  - [ ] UD1: Arquitecturas microinformáticas (+ conceptos CPU, buses, subsistemas)
  - [ ] UD2: Funciones del SO
  - [ ] UD3: Elementos del SO (gestión procesos, memoria, E/S, archivos)
  - [ ] UD4: SO actuales (clasificación, software libre, versiones)
  - [ ] UD5-7: Instalación, replicación, actualización
  - [ ] UF2: Utilidades, organización disco, accesibilidad, herramientas

- [ ] **Módulo MF0220 (Redes Locales):**
  - [ ] Arquitectura de redes LAN
  - [ ] Elementos de red (hardware, cableado)
  - [ ] Protocolos (OSI, Ethernet, TCP/IP)
  - [ ] Configuración de nodos
  - [ ] Verificación y resolución de incidencias

- [ ] **Módulo MF0221 (Aplicaciones Informáticas):**
  - [ ] Recursos y componentes del sistema
  - [ ] Requisitos de aplicaciones
  - [ ] Licencias de software
  - [ ] Instalación y configuración
  - [ ] Diagnóstico y resolución de averías
  - [ ] Software antivirus

- [ ] **Módulo MF0222 (Aplicaciones Microinformáticas):**
  - [ ] Correo electrónico y agenda
  - [ ] Cifrado y certificados digitales
  - [ ] Procesador de textos
  - [ ] Hojas de cálculo
  - [ ] Presentaciones
  - [ ] Edición de imágenes

### 2.3 Validación de Contenido IA
- [ ] Revisar calidad didáctica de explicaciones
- [ ] Verificar objetividad y exactitud técnica
- [ ] Asegurar distribución equilibrada de dificultades
- [ ] Evitar duplicidades con preguntas_curso

## Fase 3: Arquitectura de la Aplicación - PROTOTIPO
### 3.1 Estructura del Proyecto
- [x] Definir organización de carpetas
- [x] Crear esqueleto multipágina de Streamlit
- [x] Configurar gestión de sesiones (st.session_state)

### 3.2 Módulos Utilitarios
- [x] `data_loader.py`: Cargar y validar JSON
- [x] `question_selector.py`: Algoritmo de selección inteligente (integrado en data_loader)
- [x] `scripts/validate_questions.py`: Validación de esquema
- [x] `scripts/extract_docx.py`: Extracción de contenido

### 3.3 Documentación
- [x] README.md con instrucciones completas
- [x] requirements.txt

## Fase 4: Interfaz de Usuario - PROTOTIPO
### 4.1 Página de Inicio
- [x] Diseño de bienvenida con descripción del curso
- [x] Estadísticas de la base de datos
- [x] Navegación a página de tests
- [ ] Modal de login con st.dialog (pendiente para v0.2)

### 4.2 Sidebar de Configuración
- [x] Slider: Cantidad de preguntas (5-30)
- [x] Radio: Número de opciones (2, 3, 4)
- [x] Dropdown: Dificultad (Todas, Baja, Media, Alta)
- [ ] Toggle: Modo Test vs. Zen (solo Test implementado)

### 4.3 Página de Tests
- [x] Vista Modo Test (scroll con st.form)
- [x] Sistema de respuestas con radio buttons
- [x] Visualización de progreso en resultados
- [ ] Vista Modo Zen (pendiente para v0.2)

## Fase 5: Motor de Corrección y Feedback - PROTOTIPO
- [x] Lógica de validación de respuestas
- [x] Generación de feedback personalizado
- [x] Página de resultados con:
  - [x] Resumen de aciertos/fallos con métricas
  - [x] Explicaciones detalladas en expandibles
  - [x] Identificación de preguntas por origen (curso/IA)
  - [x] Badges de dificultad y tema

## PROTOTIPO v0.1 - COMPLETADO ✅
**Estado**: Funcional y listo para uso
**Preguntas**: 150 (110 curso + 40 IA)
**Módulos**: MF0219_2 (UD1-UD2 completas, UD3-UD4 iniciadas)
**Funcionalidades**:
- ✅ Selección configurable de tests
- ✅ Corrección automática
- ✅ Feedback didáctico detallado
- ✅ Validación de datos
- ✅ Documentación completa

> [!IMPORTANT]
> **Generación en Pausa**: Se detiene la generación de nuevos lotes de IA a petición del usuario hasta disponer de los archivos `.docx` originales del curso.

## Fase 6: Sistema de Persistencia
### 6.1 Autenticación
- [ ] Lista blanca de usuarios (JSON o Supabase)
- [ ] Validación de credenciales
- [ ] Gestión de sesiones persistentes

### 6.2 Almacenamiento de Progreso (Supabase)
- [ ] Configurar proyecto Supabase
- [ ] Crear tablas: usuarios, resultados_tests, progreso_unidades
- [ ] API de consulta y escritura de estadísticas
- [ ] Página "Mi Progreso" con visualizaciones

## Fase 7: Panel de Administración
### 7.1 Gestión de Usuarios
- [ ] Interfaz para añadir/remover usuarios autorizados
- [ ] Visualización de estadísticas globales
- [ ] Exportación de datos

### 7.2 Gestión de Base de Datos de Preguntas
- [ ] **Editor de preguntas en línea:**
  - [ ] Formulario para añadir nueva pregunta
  - [ ] Editor de preguntas existentes
  - [ ] Validador de campos obligatorios
  
- [ ] **Sistema de actualización vía GitHub:**
  - [ ] Documentar flujo de trabajo para admin
  - [ ] Script para validar JSON antes de commit
  - [ ] Instrucciones de actualización manual
  
- [ ] **Herramientas de análisis:**
  - [ ] Estadísticas por módulo/dificultad
  - [ ] Identificar preguntas más falladas
  - [ ] Detección de preguntas sin usar

## Fase 8: Escalabilidad y Mantenimiento
### 8.1 Sistema de Versionado de Contenido
- [ ] Versionado de base de datos de preguntas
- [ ] Changelog de actualizaciones de contenido
- [ ] Migración automática de esquemas JSON

### 8.2 Documentación para Admin
- [ ] Guía de actualización de preguntas
- [ ] Tutorial de GitHub para añadir contenido
- [ ] Mejores prácticas para crear preguntas didácticas
- [ ] Plantilla de pregunta con ejemplos

### 8.3 Workflow de Actualización Futura
```
1. Admin crea nuevas preguntas en formato JSON (local)
2. Valida con script validate_questions.py
3. Hace commit y push a GitHub
4. Streamlit Cloud despliega automáticamente
```

## Fase 9: Optimización y Testing
- [ ] Optimizar carga de JSON (lazy loading si crece mucho)
- [ ] Implementar cache para preguntas frecuentes
- [ ] Testing de todos los modos y configuraciones
- [ ] Testing de algoritmo de relleno inteligente
- [ ] Verificar funcionamiento con diferentes tamaños de BD
- [ ] Testing de UX en diferentes dispositivos

## Fase 10: Despliegue
- [ ] Configurar repositorio GitHub
- [ ] Crear requirements.txt
- [ ] Configurar secrets de Streamlit Cloud (Supabase)
- [ ] Despliegue a Streamlit Cloud
- [ ] Pruebas en producción
- [ ] Crear README para alumnos
- [ ] Crear README para administradores
- [ ] Documentar proceso de actualización de contenido

## Métricas de Éxito
- [ ] Base de datos con 150+ preguntas (100 curso + 50+ IA)
- [ ] Distribución equilibrada por módulos
- [ ] Explicaciones didácticas en todas las preguntas
- [ ] Sistema de actualización documentado y funcional
- [ ] Tracking funcional para usuarios autenticados
- [ ] Tiempo de carga < 3 segundos
