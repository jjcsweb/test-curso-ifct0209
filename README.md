# App de Tests - IFCT0209 Operador de Sistemas Informáticos

## 📋 Descripción

Aplicación web interactiva para practicar tests del Curso de Operador de Sistemas Informáticos (IFCT0209).

**Estado Actual**: v0.2 con 150 preguntas validadas
- [x] Generación masiva de contenido para MF0219_2.
- [ ] Implementación de página de ejercicios interactivos (En desarrollo).

## 🚀 Características

- ✅ **150 Preguntas** (110 del curso oficial + 40 enriquecidas por IA)
- 📚 **Contenido Cubierto**:
  - MF0219_2 - UD1: Arquitecturas microinformáticas (Completo)
  - MF0219_2 - UD2: Funciones del SO / Windows (Completo)
- 🎯 **Configuración Personalizable**:
  - Número de preguntas: 5-50
  - Opciones por pregunta: 2, 3 o 4
  - Niveles de dificultad: Baja, Media, Alta
- 💡 **Feedback Didáctico**: Explicaciones detalladas con refuerzo positivo y análisis de errores comunes
- 📊 **Estadísticas**: Visualización de resultados y progreso por módulo y dificultad


## ⚙️ Instalación Local

### Requisitos Previos
- Python 3.8+
- pip

### Pasos de Instalación

```bash
# Clonar el repositorio (cuando esté en GitHub)
git clone <URL_DEL_REPO>
cd test_curso

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación
streamlit run app.py
```

## 📁 Estructura del Proyecto

```
test_curso/
├── app.py                      # Página principal
├── pages/
│   └── 01_📝_Realizar_Test.py # Página de tests
├── data/
│   ├── preguntas.json          # Base de datos de preguntas
│   └── preguntas_schema.json   # Esquema JSON de validación
├── utils/
│   ├── __init__.py
│   └── data_loader.py          # Utilidades de carga de datos
├── scripts/
│   ├── extract_docx.py         # Extractor de archivos .docx
│   └── validate_questions.py   # Validador de preguntas
├── requirements.txt
└── README.md
```

## 🎯 Uso

1. **Iniciar la aplicación**: `streamlit run app.py`
2. **Configurar el test**: Usa la barra lateral para ajustar:
   - Número de preguntas
   - Dificultad
   - Opciones por pregunta
3. **Generar test**: Haz clic en "Generar Nuevo Test"
4. **Responder**: Selecciona tus respuestas
5. **Enviar**: Revisa tus resultados y explicaciones

## 📊 Base de Datos

### Estadísticas Actuales
- **Total**: 150 preguntas
- **Por Origen**:
  - Curso Oficial: 110 preguntas (Integrados Lotes 1, 2 y 3)
  - IA (Enriquecidas): 40 preguntas (Lote 4)
- **Por Dificultad**:
  - Baja: 62 preguntas
  - Media: 60 preguntas
  - Alta: 28 preguntas

### Temas Cubiertos (MF0219_2)
- **UD1: Arquitecturas Microinformáticas**
  - Unidades de medida y conversiones complejas
  - CPU (ALU, UC, registros, caché, núcleos, threads, frecuencias)
  - Memorias (RAM, ROM, CMOS, volatilidades, Dual Channel)
  - Placa Base (chipsets, factores de forma, BIOS/UEFI, Secure Boot)
  - Buses y Puertos (datos, direcciones, PCIe, USB, HDMI, DP)
  - Almacenamiento (HDD, SSD, NVMe, RAID, Optane)
  - Periféricos y Ergonomía
- **UD2: Sistemas Operativos**
  - Conceptos de Kernel, Shell, Multitarea y Multisusuario
  - Gestión de Memoria (Paginación, Swapping, Memoria Virtual)
  - Sistemas de Archivos (NTFS, FAT32, ext4, Journaling)
  - Evolución de Windows (95, XP, NT, 10, 11)
  - Administración básica y seguridad (UAC, Permisos, Registro)

## 🛠️ Scripts Útiles
- `scripts/validate_questions.py`: Validador de integridad de la base de datos.
- `scripts/merge_lotes.py`: Utilidad para fusionar nuevos lotes de preguntas.
- `scripts/extract_docx.py`: Extractor de contenido de actividades .docx.

## 📝 Roadmap

### Versión 0.2 (Actual)
- [x] Generación de 150 preguntas para el Módulo 1.
- [ ] **Nueva Página de Ejercicios**: Conversión de 15 actividades .docx a Markdown interactivo.
- [ ] Navegación jerárquica por los 4 módulos formativos.

### Versión 1.0 (Futuro)
- [ ] Persistencia de datos con Supabase.
- [ ] Sistema de usuarios y seguimiento de progreso.
- [ ] Panel de administración para gestión de contenidos.


## 👥 Contribuir

Para añadir nuevas preguntas:

1. Editar `data/preguntas.json` siguiendo el esquema
2. Ejecutar `python3 scripts/validate_questions.py`
3. Commit y push

## 📄 Licencia

Uso educativo para el curso IFCT0209

## 🙏 Créditos

- **Contenido**: Ejercicios del curso oficial IFCT0209
- **Desarrollo**: Streamlit + Python
- **IA**: Preguntas enriquecidas generadas con Gemini
