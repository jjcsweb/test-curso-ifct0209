# Guía: Primer Push a GitHub

## ✅ Estado Actual del Proyecto

**Configuración Git:**
- Usuario: jjcsweb
- Email: jjcsweb@gmail.com
- Rama: `main`
- Commit inicial: `966e5a5` - Prototipo v0.1 completo

---

## 📋 Pasos para Subir a GitHub

### **Paso 1: Crear el Repositorio en GitHub**

1. **Abre tu navegador** y ve a: https://github.com/new

2. **Configura el repositorio:**
   - **Repository name:** `test-curso-ifct0209`
   - **Description:** `Aplicación de tests para Curso de Operador de Sistemas Informáticos (IFCT0209)`
   - **Visibilidad:** Public ✅ (o Private si prefieres)

3. **⚠️ IMPORTANTE - Deja todo vacío:**
   - ❌ **NO** marques "Add a README file" (ya lo tenemos)
   - ❌ **NO** marques "Add .gitignore" (ya lo tenemos)
   - ❌ **NO** selecciones ninguna licencia

4. Click **"Create repository"**

---

### **Paso 2: Conectar y Subir el Código**

Una vez creado el repositorio, ejecuta estos comandos:

```bash
cd /home/jjdegranada/Escritorio/IA/test_curso

# Añadir el remote de GitHub
git remote add origin https://github.com/jjcsweb/test-curso-ifct0209.git

# Subir el código
git push -u origin main
```

**Nota:** Si GitHub pide autenticación:
- Usa tu usuario: `jjcsweb`
- Necesitarás un **Personal Access Token** (no tu contraseña)
- Créalo en: https://github.com/settings/tokens

---

### **Paso 3: Verificar en GitHub**

Una vez subido, ve a: `https://github.com/jjcsweb/test-curso-ifct0209`

Deberías ver:
- ✅ 30 preguntas en `data/preguntas.json`
- ✅ `README.md` con documentación
- ✅ `app.py` y carpetas `pages/`, `utils/`, `scripts/`
- ✅ Tu commit inicial con mensaje descriptivo

---

## 🔑 Crear Personal Access Token (si es necesario)

Si al hacer `git push` pide autenticación:

1. Ve a: https://github.com/settings/tokens
2. Click **"Generate new token (classic)"**
3. **Nombre:** `test-curso-local-dev`
4. **Scopes:** Marca solo `repo` (acceso completo a repositorios)
5. Click **"Generate token"**
6. **⚠️ COPIA EL TOKEN** (no podrás volver a verlo)
7. Úsalo como contraseña cuando Git la pida

---

## ✅ Comandos Listos para Copiar

```bash
# 1. Añadir remote
git remote add origin https://github.com/jjcsweb/test-curso-ifct0209.git

# 2. Verificar remote
git remote -v

# 3. Push inicial
git push -u origin main

# 4. Ver estado
git status
```

---

**¿Listo? Crea el repo en GitHub y avísame cuando esté listo para que ejecutemos los comandos.**
