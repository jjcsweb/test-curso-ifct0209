# Plan de Implementación REIMPLEMENTADO
## App de Tests - Curso de Operador de Sistemas Informáticos

## 📋 Resumen Ejecutivo

Desarrollo de una aplicación web interactiva en **Streamlit** para evaluar conocimientos del **Curso Oficial IFCT0209 - Operador de Sistemas Informáticos**. La aplicación procesará preguntas existentes de ejercicios del curso (preguntas_curso) y las enriquecerá con un 50% adicional de preguntas generadas por IA (preguntas_ia), totalizando una base de datos robusta de 150+ preguntas distribuidas en 4 módulos formativos.

**Stack Tecnológico:**
- **Frontend**: Streamlit (arquitectura multipágina)
- **Backend**: Python 3.x
- **Base de Datos**: JSON estático versionado en GitHub
- **Tracking**: Supabase (PostgreSQL gratuito)
- **Despliegue**: Streamlit Cloud + GitHub (auto-deploy)
- **Desarrollo Local**: Ubuntu 24, IDE Antigravity + Git

---

## 🎓 Estructura del Curso Analizada

### Módulos Formativos (4 MF)

| Código | Módulo | Unidades Formativas | Unidades Didácticas | Estado Actual |
|--------|--------|---------------------|---------------------|---------------|
| **MF0219_2** | Instalación y configuración de SO | 2 UF | 13 UD | ✅ 15 ejercicios disponibles (UD1-UD2) |
| **MF0220_2** | Implantación de redes locales | 2 UF | 9 UD | ⏳ Por desarrollar |
| **MF0221_2** | Instalación de aplicaciones | 1 UF | 6 UD | ⏳ Por desarrollar |
| **MF0222_2** | Aplicaciones microinformáticas | 5 UF | 18 UD | ⏳ Por desarrollar |

### Detalle MF0219_2 (Contenido Disponible)

**UF1: Instalación y Actualización de SO**
- UD1: Arquitecturas microinformáticas (12 ejercicios)
  - Hardware: CPU, RAM, ROM, Placa Base, Buses, Almacenamiento, Periféricos
  - Unidades de medida y conversiones
- UD2: Funciones y elementos del SO (3 ejercicios)
  - Sistemas operativos fundamentales
  - Sistemas de archivos
  - Versiones de Windows

**UF2: Explotación de funcionalidades** (6 UD adicionales sin ejercicios aún)

### Inventario de Contenido Existente

**Ejercicios (.docx):**
- 12 ejercicios UD1 (unidades medida, hardware, conceptos SO)
- 3 ejercicios UD2 (sistemas operativos, archivos, versiones)
- **Total: 15 archivos de actividades** (~100-150 preguntas estimadas)

**Material Didáctico (.pptx y .docx):**
- UD1: Hardware.pptx, Memorias y Almacenamiento.pptx, Placas Base.docx, Buses.docx
- UD2: Funciones SO.pptx, Máquinas Virtuales.pptx, Sistema de Archivos.pptx, Organización.pptx

---

## 🗄️ Estrategia de Contenido: Dual-Source

### Origen 1: preguntas_curso (Base Existente)

**Proceso:**
1. **Extracción**: Usar `extract_docx.py` para convertir .docx a texto plano
2. **Transformación**: Convertir ejercicios a formato JSON estructurado
3. **Enriquecimiento**: Añadir explicaciones didácticas y de errores

**Tipos de Preguntas Identificadas:**
- **Conversión/Cálculo** (Ej: "Convierte 2048 bytes a KB")
- **Conceptuales** (Ej: "Define qué es la CPU")
- **Emparejamiento** (Ej: "Relaciona tipo de bus con su función")
- **Investigación práctica** (Ej: "Busca dos modelos de placa base ATX")
- **Completar espacios** (Ej: "La ____ se encarga de iniciar el hardware")
- **Clasificación** (Ej: "Marca cuáles son periféricos de entrada")

**Estimación:**
- UD1: ~80-100 preguntas (12 ejercicios × 7-8 preguntas promedio)
- UD2: ~30-40 preguntas (3 ejercicios × 10-13 preguntas)
- **Total preguntas_curso: ~110-140 preguntas**

### Origen 2: preguntas_ia (Enriquecimiento +50%)

**Objetivos:**
1. Cubrir temas avanzados de los .pptx no representados en ejercicios
2. Añadir preguntas de nivel intermedio-alto
3. Incorporar conceptos modernos (ej: NVMe, DDR5, virtualización avanzada)
4. Crear preguntas de razonamiento crítico

**Generación por Módulo:**

#### MF0219_2 - Sistemas Operativos (+30 preguntas IA)
- **Temas avanzados:**
  - Diferencias arquitecturas x86 vs ARM
  - Gestión de memoria virtual y swap
  - Procesos zombie y estados de proceso
  - Sistemas de archivos: ext4, NTFS, FAT32, exFAT
  - UEFI vs BIOS Legacy
  - Virtualización con VirtualBox/VMware
  - Actualizaciones: Windows Update, apt, yum

#### MF0220_2 - Redes Locales (+15 preguntas IA)
- Modelo OSI: capas y funciones
- Protocolos: TCP/IP, UDP, ICMP
- Direccionamiento IP (IPv4/IPv6)
- Máscaras de subred y CIDR
- Cableado: categorías CAT5e, CAT6, fibra óptica
- Equipos: switches, routers, AP
- Troubleshooting con ping, ipconfig, tracert

#### MF0221_2 - Aplicaciones (+10 preguntas IA)
- Tipos de licencias: GPL, MIT, propietaria, freemium
- Requisitos de sistema y compatibilidad
- Instalación silenciosa y desatendida
- Antivirus: heurística, firmas, sandbox

#### MF0222_2 - Ofimática (+10 preguntas IA)
- Correo electrónico: POP3, IMAP, SMTP
- Firma digital y certificados X.509
- Estilos y plantillas en Word
- Fórmulas complejas en Excel
- Presentaciones efectivas
- Formatos de imagen: JPEG, PNG, GIF, SVG

**Total estimado: ~65 preguntas_ia**

---

## 📦 Esquema JSON Definitivo

### Estructura de Pregunta

```json
{
  "id_pregunta": "MF0219_UD1_001",
  "origen": "curso",
  "modulo": "MF0219_2",
  "modulo_nombre": "Instalación y configuración de SO",
  "unidad_didactica": "UD1",
  "unidad_nombre": "Arquitecturas microinformáticas",
  "tema": "CPU",
  "enunciado": "¿Qué componente de la CPU realiza operaciones aritméticas y lógicas?",
  "tipo_pregunta": "opcion_multiple",
  "opciones": [
    "Unidad de Control (UC)",
    "Unidad Aritmético-Lógica (ALU)",
    "Registros",
    "Caché L1"
  ],
  "respuesta_correcta": "Unidad Aritmético-Lógica (ALU)",
  "explicacion_valiosa": "La ALU (Arithmetic Logic Unit) es el componente de la CPU encargado de realizar todas las operaciones matemáticas (suma, resta, multiplicación) y lógicas (AND, OR, NOT). Trabaja en conjunto con la Unidad de Control que coordina las operaciones.",
  "explicacion_error_comun": "La Unidad de Control (UC) coordina y dirige las operaciones, pero no las ejecuta. Los registros solo almacenan datos temporalmente.",
  "dificultad": "Media",
  "tags": ["hardware", "cpu", "alu", "arquitectura"],
  "version": "1.0",
  "fecha_creacion": "2025-12-19"
}
```

### Campos del Esquema

| Campo | Tipo | Requerido | Descripción |
|-------|------|-----------|-------------|
| `id_pregunta` | string | ✅ | ID único: `{MODULO}_{UD}_{NUM}` |
| `origen` | enum | ✅ | `"curso"` o `"ia"` |
| `modulo` | string | ✅ | Código oficial (MF0219_2, etc.) |
| `modulo_nombre` | string | ✅ | Nombre descriptivo del módulo |
| `unidad_didactica` | string | ✅ | Código UD (UD1, UD2, etc.) |
| `unidad_nombre` | string | ✅ | Nombre de la unidad |
| `tema` | string | ✅ | Tema específico (CPU, RAM, Redes, etc.) |
| `enunciado` | string | ✅ | La pregunta |
| `tipo_pregunta` | enum | ✅ | `opcion_multiple`, `verdadero_falso`, `completar` |
| `opciones` | array | ✅ | 2-4 opciones (adaptable dinámicamente) |
| `respuesta_correcta` | string | ✅ | Texto exacto de la opción correcta |
| `explicacion_valiosa` | string | ✅ | 2-4 frases con contenido didáctico real |
| `explicacion_error_comun` | string | ✅ | Refuerzo para respuestas incorrectas |
| `dificultad` | enum | ✅ | `"Baja"`, `"Media"`, `"Alta"` |
| `tags` | array | ⚪ | Palabras clave para búsqueda |
| `version` | string | ⚪ | Versionado de la pregunta |
| `fecha_creacion` | date | ⚪ | Fecha de creación/modificación |

---

## 🏗️ Arquitectura de la Aplicación

### Estructura de Directorios

```
test_curso/
├── app.py                          # Punto de entrada principal
├── pages/
│   ├── 01_🏠_Inicio.py            # Bienvenida y acceso
│   ├── 02_📝_Realizar_Test.py     # Núcleo de la app
│   ├── 03_📊_Mi_Progreso.py       # Estadísticas personales
│   └── 04_⚙️_Admin.py            # Panel administración
├── utils/
│   ├── data_loader.py              # Carga y validación JSON
│   ├── question_selector.py        # Algoritmo de selección inteligente
│   ├── question_mixer.py           # Mezcla curso + IA
│   ├── auth.py                     # Autenticación
│   ├── session_manager.py          # Gestión st.session_state
│   └── validators.py               # Validadores de datos
├── data/
│   ├── preguntas.json              # BD principal (curso + IA)
│   ├── preguntas_schema.json       # Esquema de validación
│   └── metadata.json               # Info de versión y estadísticas
├── config/
│   ├── users.json                  # Lista blanca (si no usamos Supabase)
│   └── config.yaml                 # Configuraciones generales
├── scripts/
│   ├── extract_docx.py             # Extractor de .docx
│   ├── convert_to_json.py          # Convertidor ejercicios → JSON
│   ├── validate_questions.py       # Validador pre-commit
│   └── generate_ia_questions.py    # Generador asistido de preguntas_ia
├── assets/
│   └── logo_sidebar.png
├── requirements.txt
├── .streamlit/
│   └── config.toml                 # Tema y configuración Streamlit
├── README_ALUMNOS.md               # Guía para estudiantes
├── README_ADMIN.md                 # Guía para administradores
└── .gitignore
```

---

## 🧩 Componentes Críticos

### 1. Sistema de Selección de Preguntas

**Algoritmo Mejorado:**

```python
def seleccionar_preguntas(
    num_preguntas: int,
    dificultad: str,
    num_opciones: int,
    filtro_modulo: str = None,
    filtro_ud: str = None,
    mezclar_origenes: bool = True
) -> list:
    """
    Selección inteligente de preguntas con múltiples filtros
    """
    # 1. Cargar todas las preguntas
    preguntas = cargar_bd_preguntas()
    
    # 2. Aplicar filtros
    preguntas_filtradas = filtrar_preguntas(
        preguntas,
        dificultad=dificultad,
        modulo=filtro_modulo,
        ud=filtro_ud
    )
    
    # 3. Si mezcla está activada, equilibrar curso/IA
    if mezclar_origenes:
        curso = [p for p in preguntas_filtradas if p['origen'] == 'curso']
        ia = [p for p in preguntas_filtradas if p['origen'] == 'ia']
        
        # Intentar 50/50 si es posible
        n_curso = min(len(curso), num_preguntas // 2)
        n_ia = num_preguntas - n_curso
        
        seleccionadas = (
            random.sample(curso, n_curso) +
            random.sample(ia, min(len(ia), n_ia))
        )
    else:
        seleccionadas = random.sample(
            preguntas_filtradas,
            min(len(preguntas_filtradas), num_preguntas)
        )
    
    # 4. Relleno inteligente si faltan
    if len(seleccionadas) < num_preguntas:
        restantes = rellenar_con_otros_niveles(
            preguntas,
            dificultad,
            num_faltantes=num_preguntas - len(seleccionadas)
        )
        seleccionadas.extend(restantes)
        mostrar_notificacion_relleno(len(restantes))
    
    # 5. Ajustar número de opciones por pregunta
    for pregunta in seleccionadas:
        ajustar_opciones(pregunta, num_opciones)
    
    # 6. Barajar orden
    random.shuffle(seleccionadas)
    
    return seleccionadas
```

### 2. Motor de Feedback Didáctico

**Características:**
- Feedback diferenciado por tipo de error
- Mostrar siempre `explicacion_valiosa` (refuerzo positivo)
- En fallos, añadir `explicacion_error_comun`
- Indicar origen de la pregunta (para transparencia)

**Ejemplo de Output:**

```
❌ Respuesta incorrecta

Tu respuesta: "Unidad de Control (UC)"
Respuesta correcta: "Unidad Aritmético-Lógica (ALU)"

💡 Explicación:
La ALU (Arithmetic Logic Unit) es el componente de la CPU encargado de 
realizar todas las operaciones matemáticas y lógicas. Trabaja en conjunto 
con la Unidad de Control que coordina las operaciones.

⚠️ Error común:
La Unidad de Control (UC) coordina y dirige las operaciones, pero no las 
ejecuta. Los registros solo almacenan datos temporalmente.

📚 Origen: Pregunta del curso oficial - MF0219_2 - UD1
```

### 3. Sistema de Actualización de Contenido (Escalabilidad)

**Flujo para Administrador:**

```
┌─────────────────────┐
│ 1. Crear Pregunta   │  → Editor en línea (admin panel)
│    en formato JSON  │     o edición manual del JSON
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│ 2. Validar Pregunta │  → Script: validate_questions.py
│    (estructura y    │     Valida esquema, campos obligatorios,
│     contenido)      │     unicidad de IDs
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│ 3. Commit a GitHub  │  → git add data/preguntas.json
│                     │     git commit -m "Añadidas 5 preguntas UD3"
│                     │     git push origin main
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│ 4. Auto-Deploy      │  → Streamlit Cloud detecta cambio
│    Streamlit Cloud  │     Despliega nueva versión automáticamente
└─────────────────────┘
```

**Script de Validación (validate_questions.py):**

```python
import json
import jsonschema
from typing import Dict, List

def validar_bd_preguntas(json_path: str) -> Dict:
    """
    Valida la base de datos de preguntas
    Retorna: {
        'valido': bool,
        'errores': List[str],
        'advertencias': List[str],
        'estadisticas': Dict
    }
    """
    # Cargar esquema y datos
    schema = cargar_esquema()
    preguntas = cargar_json(json_path)
    
    errores = []
    advertencias = []
    
    # Validación 1: Esquema JSON
    try:
        jsonschema.validate(instance=preguntas, schema=schema)
    except jsonschema.exceptions.ValidationError as e:
        errores.append(f"Error de esquema: {e.message}")
    
    # Validación 2: IDs únicos
    ids = [p['id_pregunta'] for p in preguntas]
    if len(ids) != len(set(ids)):
        errores.append("IDs duplicados encontrados")
    
    # Validación 3: Explicaciones no vacías
    for p in preguntas:
        if len(p.get('explicacion_valiosa', '')) < 50:
            advertencias.append(
                f"{p['id_pregunta']}: Explicación muy corta"
            )
    
    # Validación 4: Distribución de dificultad
    stats = calcular_estadisticas(preguntas)
    if stats['por_dificultad']['Baja'] < 20:
        advertencias.append("Pocas preguntas de dificultad Baja")
    
    return {
        'valido': len(errores) == 0,
        'errores': errores,
        'advertencias': advertencias,
        'estadisticas': stats
    }
```

---

## 🎨 Diseño de Interfaz

### Página de Inicio

**Elementos:**

1. **Hero Section:**
   ```
   🎓 Curso de Operador de Sistemas Informáticos - IFCT0209
   
   Prepárate para el examen oficial con tests interactivos que cubren
   los 4 módulos formativos del curso.
   
   ✨ 150+ preguntas reales    🧠 Explicaciones detalladas
   📊 Seguimiento de progreso  🎯 Adaptado a tu nivel
   ```

2. **Modos de Acceso:**
   ```
   ┌──────────────────────┐  ┌──────────────────────┐
   │  🎮 Modo Invitado    │  │  🔐 Iniciar Sesión   │
   │                      │  │                      │
   │  Practica sin        │  │  Guarda tu progreso  │
   │  registrarte         │  │  y estadísticas      │
   │                      │  │                      │
   │  [Comenzar Test] →   │  │  [Acceder] →         │
   └──────────────────────┘  └──────────────────────┘
   ```

3. **Información de Módulos:**
   - Tarjetas expandibles con resumen de cada MF
   - Indicador de preguntas disponibles por módulo

### Sidebar de Configuración

```
⚙️ CONFIGURACIÓN DEL TEST
━━━━━━━━━━━━━━━━━━━━━━━

📊 Cantidad de Preguntas
[======○========] 25

🎯 Número de Opciones
  ⦿ 2    ○ 3    ○ 4

📈 Dificultad
  [▼ Media]

📚 Filtros Opcionales
  Módulo: [▼ Todos]
  Unidad: [▼ Todas]
  
🎮 Modo de Estudio
  ○ Test (Scroll)
  ⦿ Zen (Paso a paso)

🔄 Mezclar orígenes
  ☑ Curso + IA

━━━━━━━━━━━━━━━━━━━━━━━
👤 Usuario: invitado
⚠️ Sesión volátil
```

### Vista de Resultados

```
🎉 ¡Test Completado!

Resumen General
━━━━━━━━━━━━━━━━━━━━━━━━
✅ Aciertos:    18/25 (72%)
❌ Fallos:      7/25  (28%)
⏱️  Tiempo:      12m 34s

Por Módulo
━━━━━━━━━━━━━━━━━━━━━━━━
MF0219: SO       14/18 (78%) ⭐⭐⭐⭐
MF0220: Redes    4/7   (57%) ⭐⭐

Por Dificultad
━━━━━━━━━━━━━━━━━━━━━━━━
Baja:    7/8   (88%)
Media:   9/12  (75%)
Alta:    2/5   (40%)  ⚠️ Revisar conceptos avanzados

[Ver detalles pregunta por pregunta] →
[Generar nuevo test]
[Volver al inicio]
```

---

## 🔐 Sistema de Autenticación y Persistencia

### Opción A: Lista Blanca Simple (JSON)

**config/users.json:**
```json
{
  "usuarios_autorizados": [
    {
      "email": "alumno1@example.com",
      "password_hash": "bcrypt_hash_here",
      "nombre": "Juan Pérez",
      "fecha_registro": "2025-01-15"
    }
  ]
}
```

**Ventajas:** Simple, sin dependencias externas
**Desventajas:** No escala bien, sin tracking robusto

### Opción B: Supabase (PostgreSQL) - **RECOMENDADO**

**Tablas:**

```sql
-- Usuarios
CREATE TABLE usuarios (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  email VARCHAR(255) UNIQUE NOT NULL,
  nombre VARCHAR(255),
  password_hash TEXT,
  fecha_registro TIMESTAMP DEFAULT NOW()
);

-- Resultados de tests
CREATE TABLE resultados_tests (
  id SERIAL PRIMARY KEY,
  user_id UUID REFERENCES usuarios(id),
  fecha TIMESTAMP DEFAULT NOW(),
  num_preguntas INT,
  aciertos INT,
  fallos INT,
  tiempo_segundos INT,
  dificultad VARCHAR(20),
  modo VARCHAR(20),
  desglose_modulos JSONB
);

-- Progreso por unidad
CREATE TABLE progreso_unidades (
  id SERIAL PRIMARY KEY,
  user_id UUID REFERENCES usuarios(id),
  modulo VARCHAR(20),
  unidad VARCHAR(20),
  preguntas_respondidas INT,
  preguntas_correctas INT,
  porcentaje_exito FLOAT,
  ultima_actualizacion TIMESTAMP DEFAULT NOW()
);

-- Preguntas favoritas/marcadas
CREATE TABLE preguntas_marcadas (
  user_id UUID REFERENCES usuarios(id),
  pregunta_id VARCHAR(50),
  razon VARCHAR(20), -- 'dificil', 'revisar', 'favorita'
  PRIMARY KEY (user_id, pregunta_id)
);
```

**Configuración en Streamlit:**
```python
import os
from supabase import create_client

@st.cache_resource
def init_supabase():
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_KEY")
    return create_client(url, key)
```

---

## 🚀 Roadmap de Desarrollo (Sprints de 1 semana)

### Sprint 0: Preparación y Extracción (Semana 1)
**Objetivo:** Convertir todo el contenido existente a JSON

- [x] Crear `extract_docx.py` funcional
- [ ] Extraer contenido de 15 ejercicios
- [ ] Crear script `convert_to_json.py`
- [ ] Convertir UD1 completa (12 ejercicios) → ~90 preguntas JSON
- [ ] Convertir UD2 (3 ejercicios) → ~40 preguntas JSON
- [ ] Añadir explicaciones a todas las preguntas_curso
- [ ] Validar con `validate_questions.py`

**Entregable:** `data/preguntas_curso.json` con 130+ preguntas

### Sprint 1: Generación IA (Semana 2)
**Objetivo:** Enriquecer con 50% de preguntas_ia

- [ ] Analizar .pptx para identificar gaps de conocimiento
- [ ] Generar 30 preguntas para MF0219_2 (temas avanzados)
- [ ] Generar 15 preguntas para MF0220_2 (redes)
- [ ] Generar 10 preguntas para MF0221_2 (aplicaciones)
- [ ] Generar 10 preguntas para MF0222_2 (ofimática)
- [ ] Revisar calidad didáctica
- [ ] Fusionar en `data/preguntas.json` final

**Entregable:** BD completa con 190+ preguntas (curso + IA)

### Sprint 2: Arquitectura y UI Base (Semana 3)
**Objetivo:** Esqueleto funcional de la app

- [ ] Estructura de carpetas y módulos
- [ ] Implementar `data_loader.py` y `question_selector.py`
- [ ] Página de Inicio con modal de login
- [ ] Sidebar de configuración funcional
- [ ] Sistema de sesiones básico

**Entregable:** App navegable sin lógica de tests

### Sprint 3: Modo Test (Semana 4)
**Objetivo:** Implementar vista de scroll completa

- [ ] Layout de preguntas con `st.form`
- [ ] Motor de corrección
- [ ] Página de resultados con estadísticas
- [ ] Feedback didáctico personalizado

**Entregable:** Modo Test funcional end-to-end

### Sprint 4: Modo Zen (Semana 5)
**Objetivo:** Vista flashcard interactiva

- [ ] Vista de pregunta individual
- [ ] Navegación Anterior/Siguiente
- [ ] Feedback inmediato tras responder
- [ ] Indicador de progreso

**Entregable:** Ambos modos operativos

### Sprint 5: Tracking y Supabase (Semana 6)
**Objetivo:** Persistencia de datos

- [ ] Configurar proyecto Supabase
- [ ] Crear tablas y relaciones
- [ ] Integrar autenticación
- [ ] Implementar guardado de resultados
- [ ] Página "Mi Progreso" con gráficas

**Entregable:** Sistema de tracking completo

### Sprint 6: Admin Panel (Semana 7)
**Objetivo:** Herramientas de administración

- [ ] Gestión de usuarios
- [ ] Editor de preguntas en línea
- [ ] Estadísticas globales
- [ ] Script `validate_questions.py` integrado
- [ ] Documentación para admins

**Entregable:** Panel de administración funcional

### Sprint 7: Optimización y Deploy (Semana 8)
**Objetivo:** Lanzamiento a producción

- [ ] Optimizar rendimiento
- [ ] Testing exhaustivo
- [ ] Crear `README_ALUMNOS.md` y `README_ADMIN.md`
- [ ] Configurar GitHub + Streamlit Cloud
- [ ] Despliegue inicial
- [ ] Testing con usuarios reales

**Entregable:** App en producción

---

## 📝 Guías de Creación de Contenido

### Lineamientos para preguntas_ia

**Calidad Didáctica:**
1. **Explicaciones valiosas:**
   - Mínimo 2-3 frases
   - Contenido real, no genérico
   - Conexión con conceptos relacionados
   - Usar ejemplos concretos

2. **Explicaciones de error:**
   - Aclarar el malentendido específico
   - No solo decir "está mal"
   - Proporcionar el concepto correcto

**Distribución de Dificultad:**
- **Baja (30%)**: Definiciones básicas, reconocimiento
- **Media (50%)**: Aplicación, comparación, análisis
- **Alta (20%)**: Síntesis, evaluación, troubleshooting

**Tipos de Pregunta:**
- Evitar preguntas triviales o ambiguas
- Preferir escenarios realistas
- Incluir distractores plausibles (opciones incorrectas creíbles)

### Plantilla de Pregunta

```json
{
  "id_pregunta": "MF{código}_{UD}_{numero}",
  "origen": "ia",
  "modulo": "MF{código}_2",
  "modulo_nombre": "{Nombre del módulo}",
  "unidad_didactica": "UD{numero}",
  "unidad_nombre": "{Nombre unidad}",
  "tema": "{Tema específico}",
  "enunciado": "{Pregunta clara y concisa}",
  "tipo_pregunta": "opcion_multiple",
  "opciones": [
    "{Opción correcta}",
    "{Distractor plausible 1}",
    "{Distractor plausible 2}",
    "{Distractor plausible 3}"
  ],
  "respuesta_correcta": "{Opción correcta}",
  "explicacion_valiosa": "{2-4 frases con contenido real que expliquen el concepto}",
  "explicacion_error_comun": "{Aclaración de conceptos que suelen confundirse}",
  "dificultad": "{Baja|Media|Alta}",
  "tags": ["{tag1}", "{tag2}"],
  "version": "1.0",
  "fecha_creacion": "{YYYY-MM-DD}"
}
```

---

## 🔄 Workflow de Actualización Continua

### Para Añadir Nuevo Contenido (Futuras UDs)

1. **Preparación:**
   - Crear ejercicios .docx como los actuales
   - Añadir material didáctico .pptx si aplica

2. **Extracción:**
   ```bash
   python scripts/extract_docx.py "nueva_actividad.docx" > temp.txt
   ```

3. **Conversión:**
   ```bash
   python scripts/convert_to_json.py temp.txt --output preguntas_nuevas.json
   ```

4. **Enriquecimiento IA:**
   - Generar 50% adicional de preguntas
   - Usar `generate_ia_questions.py` como asistente

5. **Integración:**
   ```python
   # Fusionar con BD principal
   preguntas_main = cargar_json("data/preguntas.json")
   preguntas_nuevas = cargar_json("preguntas_nuevas.json")
   preguntas_main.extend(preguntas_nuevas)
   guardar_json("data/preguntas.json", preguntas_main)
   ```

6. **Validación y Deploy:**
   ```bash
   python scripts/validate_questions.py data/preguntas.json
   git add data/preguntas.json
   git commit -m "Añadida UD3: {tema}"
   git push origin main
   ```

### Mantenimiento de Preguntas Existentes

**Actualización de Pregunta:**
1. Editar directamente `data/preguntas.json`
2. Incrementar `version` (1.0 → 1.1)
3. Actualizar `fecha_creacion`
4. Validar y commit

**Deprecación de Pregunta:**
- No eliminar, añadir campo `"deprecated": true`
- El selector automáticamente las excluirá

---

## 📊 Métricas de Éxito del Proyecto

### Objetivos Cuantitativos
- ✅ **180+ preguntas** totales (130 curso + 50+ IA)
- ✅ **Distribución:** 30% Baja, 50% Media, 20% Alta
- ✅ **Cobertura:** Todos los temas de UD1-UD2 (MF0219_2)
- ✅ **Calidad:** 100% con explicaciones ≥ 50 caracteres
- ✅ **Rendimiento:** Carga < 3 segundos

### Objetivos Cualitativos
- ✅ Interfaz intuitiva para alumnos sin formación técnica
- ✅ Feedback didáctico que refuerce el aprendizaje
- ✅ Sistema de actualización documentado y accesible
- ✅ Tracking robusto para usuarios autenticados

---

## 🎯 Próximos Pasos Inmediatos

> [!IMPORTANT]
> **Para comenzar el desarrollo, necesito tu decisión:**

### Opción A: Conversión Masiva (Rápido)
Convertir los 15 ejercicios existentes a JSON de una vez. Te daré un batch completo de ~130 preguntas en formato JSON listas para usar.

**Tiempo estimado:** 2-3 horas
**Ventaja:** Base de datos rápida
**Desventaja:** Menos control granular

### Opción B: Conversión Iterativa (Controlado)
Convertir módulo por módulo, revisando juntos. Empezaríamos con UD1 (12 ejercicios) → validación → UD2 → etc.

**Tiempo estimado:** 1 semana
**Ventaja:** Control de calidad superior
**Desventaja:** Más lento

### Opción C: Prototipo + Generación IA (Híbrido)
Convertir solo 2-3 ejercicios piloto + generar 10-15 preguntas_ia para tener una BD funcional pequeña y arrancar el desarrollo de la app en paralelo.

**Tiempo estimado:** 1 día
**Ventaja:** Desarrollo paralelo
**Desventaja:** BD inicial limitada

---

## ❓ Preguntas para Ti

1. **¿Qué opción de conversión prefieres (A, B, o C)?**

2. **¿Quieres usar Supabase para tracking o prefieres empezar con algo más simple?**

3. **¿Hay algún módulo (MF0220, MF0221, MF0222) que quieras priorizar para generar preguntas_ia primero?**

4. **¿Prefieres que yo genere las preguntas_ia o quieres crearlas tú mismo con mis plantillas y guías?**

---

**¿Listo para empezar? Dime tu decisión y arrancamos con la conversión de contenido.** 🚀
