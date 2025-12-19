# App de Tests - IFCT0209 Operador de Sistemas Informáticos

## 📋 Descripción

Aplicación web interactiva para practicar tests del Curso de Operador de Sistemas Informáticos (IFCT0209).

**Estado Actual**: Prototipo v0.1 con 30 preguntas de demostración

## 🚀 Características

- ✅ **30 Preguntas** (20 del curso oficial + 10 generadas por IA)
- 📚 **Contenido Cubierto**:
  - MF0219_2 - UD1: Arquitecturas microinformáticas
  - MF0219_2 - UD2: Funciones del SO
- 🎯 **Configuración Personalizable**:
  - Número de preguntas: 5-30
  - Opciones por pregunta: 2, 3 o 4
  - Niveles de dificultad: Baja, Media, Alta
- 💡 **Feedback Didáctico**: Explicaciones detalladas para cada respuesta
- 📊 **Estadísticas**: Visualización de resultados y progreso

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
- **Total**: 30 preguntas
- **Por Origen**:
  - Curso Oficial: 20 preguntas
  - IA (Enriquecidas): 10 preguntas
- **Por Dificultad**:
  - Baja: 11 preguntas
  - Media: 14 preguntas
  - Alta: 5 preguntas

### Temas Cubiertos
- Unidades de medida (bytes, KB, MB, GB, TB)
- CPU (arquitectura, ALU, núcleos, threads, frecuencia, caché)
- RAM (DDR3/DDR4/DDR5, volatilidad)
- Placa Base (componentes, chipset, BIOS/UEFI, factores de forma)
- Buses (datos, direcciones, PCIe)
- Arquitectura Von Neumann
- Sistemas Operativos (multitarea, propietario vs libre)
- Sistemas de Archivos (NTFS, FAT32)
- Almacenamiento (HDD vs SSD, SATA vs NVMe)
- Virtualización
- Gestión de memoria (Swap)
- Estados de procesos

## 🛠️ Scripts Útiles

### Validar Base de Datos
```bash
python3 scripts/validate_questions.py
```

### Extraer Contenido de DOCX
```bash
python3 scripts/extract_docx.py "ruta/al/archivo.docx"
```

## 📝 Roadmap

### Versión 0.2 (Próximamente)
- [ ] Convertir los 15 ejercicios completos (~130 preguntas)
- [ ] Generar 65+ preguntas IA adicionales
- [ ] Modo Zen (flashcards paso a paso)
- [ ] Filtros por módulo/unidad

### Versión 1.0 (Futuro)
- [ ] Sistema de autenticación
- [ ] Tracking de progreso con Supabase
- [ ] Panel de administración
- [ ] Estadísticas avanzadas
- [ ] Exportación de resultados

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
