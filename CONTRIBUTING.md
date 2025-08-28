# 🤝 Guía de Contribución - Llama4 Ortografía AI
![Banner](Colabora.png)
¡Gracias por tu interés en contribuir a **Llama4 Ortografía AI**! 🎉

Esta guía te ayudará a entender cómo puedes participar en el desarrollo de este proyecto y hacer que sea aún mejor para toda la comunidad.

---

## 📋 Tabla de Contenidos

- [🎯 Formas de Contribuir](#-formas-de-contribuir)
- [🛠️ Configuración del Entorno](#️-configuración-del-entorno)
- [📝 Proceso de Contribución](#-proceso-de-contribución)
- [🎨 Estándares de Código](#-estándares-de-código)
- [🐛 Reportar Errores](#-reportar-errores)
- [💡 Sugerir Mejoras](#-sugerir-mejoras)
- [📚 Mejorar Documentación](#-mejorar-documentación)
- [🏷️ Convenciones de Commits](#️-convenciones-de-commits)
- [✅ Lista de Verificación](#-lista-de-verificación)

---

## 🎯 Formas de Contribuir

### 🐛 Reportar Errores
- Encuentra y reporta bugs
- Proporciona información detallada para reproducir el problema
- Incluye capturas de pantalla si es relevante

### 💡 Sugerir Características
- Propón nuevas funcionalidades
- Mejoras en la interfaz de usuario
- Optimizaciones de rendimiento

### 📝 Mejorar Documentación
- Corregir errores en el README
- Añadir ejemplos de uso
- Traducir documentación a otros idiomas

### 🔧 Contribuir Código
- Arreglar bugs reportados
- Implementar nuevas características
- Refactorizar código existente
- Mejorar pruebas unitarias

### 🎨 Diseño y UX
- Mejorar la interfaz de usuario
- Proponer nuevos temas visuales
- Optimizar la experiencia del usuario

---

## 🛠️ Configuración del Entorno

### 1️⃣ Fork y Clone

```bash
# Fork el repositorio en GitHub y luego:
git clone https://github.com/junortiz/LlamaOrtografiaAI.git
cd LlamaOrtografiaAI
```

### 2️⃣ Crear Entorno Virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3️⃣ Instalar Dependencias

```bash
# Instalar dependencias del proyecto
pip install -r requirements.txt

# Instalar dependencias de desarrollo (opcional)
pip install -r requirements-dev.txt  # Si existe
```

### 4️⃣ Configurar Variables de Entorno

```bash
# Copiar archivo de configuración
cp .env.example .env

# Editar .env con tu API key de Cerebras
# CEREBRAS_API_KEY=tu_api_key_aqui
```

### 5️⃣ Verificar Instalación

```bash
# Ejecutar la aplicación para verificar que funciona
python AppLlama4Ortografia.py
```

---

## 📝 Proceso de Contribución

### 1️⃣ Crear una Rama

```bash
# Crear rama para tu contribución
git checkout -b feature/nombre-de-tu-feature
# o
git checkout -b bugfix/descripcion-del-bug
# o
git checkout -b docs/mejora-documentacion
```

### 2️⃣ Realizar Cambios

- ✏️ Realiza tus cambios siguiendo los estándares de código
- 🧪 Prueba tus cambios localmente
- 📝 Actualiza la documentación si es necesario
- ✅ Asegúrate de que no rompes funcionalidad existente

### 3️⃣ Commit de Cambios

```bash
# Añadir archivos modificados
git add .

# Hacer commit con mensaje descriptivo
git commit -m "✨ Agregar función de exportar historial (fixes #123)"
```

### 4️⃣ Push y Pull Request

```bash
# Enviar cambios a tu fork
git push origin feature/nombre-de-tu-feature
```

Luego ve a GitHub y crea un **Pull Request** con:
- 📋 Descripción clara de los cambios
- 🎯 Referencia a issues relacionados
- 📸 Capturas de pantalla si aplica
- ✅ Lista de verificación completada

---

## 🎨 Estándares de Código

### 🐍 Python

```python
# ✅ Usar docstrings descriptivos
def procesar_texto(self, texto, tipo):
    """
    🤖 Procesa el texto con IA generando múltiples opciones
    
    Parámetros:
    - texto (str): Texto a procesar
    - tipo (str): Tipo de procesamiento ("corregir" o "mejorar")
    
    Retorna:
    - str: Texto procesado por la IA
    """
    pass

# ✅ Usar emojis en comentarios para mayor claridad
# 🔄 Procesar en bucle hasta completar
# ⚠️ Validación importante
# 🚨 Código crítico

# ✅ Nombres descriptivos en español
def pegar_texto(self):
    """📋 Pega texto del portapapeles al área de texto"""
    pass

# ✅ Constantes en mayúsculas
MODELO_IA = "llama-4-scout-17b-16e-instruct"
COLOR_EXITO = "#4CAF50"
```

### 🎨 Interfaz de Usuario

```python
# ✅ Usar emojis en texto de la interfaz
btn_corregir = ctk.CTkButton(
    text="✨ Corregir",
    fg_color="#2B9348"  # Verde para acciones positivas
)

# ✅ Colores consistentes
COLORES = {
    "exito": "#4CAF50",      # Verde
    "advertencia": "#FF9800", # Naranja  
    "error": "#F44336",       # Rojo
    "info": "#2196F3"         # Azul
}
```

### 📁 Estructura de Archivos

```
LlamaOrtografiaAI/
├── 📄 AppLlama4Ortografia.py    # Aplicación principal
├── 📋 README.md                 # Documentación principal  
├── 📦 requirements.txt          # Dependencias
├── ⚙️ .env.example             # Plantilla de configuración
├── 🚀 ejecutar.bat             # Script de ejecución Windows
├── 📝 CHANGELOG.md             # Historial de cambios
├── 🤝 CONTRIBUTING.md          # Esta guía
├── 📄 LICENSE                  # Licencia MIT
└── 🔒 .gitignore              # Archivos a ignorar
```

---

## 🐛 Reportar Errores

### 📋 Plantilla de Reporte de Bug

```markdown
## 🐛 Descripción del Error

Descripción clara y concisa del error.

## 🔄 Pasos para Reproducir

1. Ve a '...'
2. Haz clic en '....'
3. Desplázate hacia abajo hasta '....'
4. Ve el error

## ✅ Comportamiento Esperado

Descripción clara de lo que esperabas que pasara.

## ❌ Comportamiento Actual

Descripción de lo que realmente está pasando.

## 📸 Capturas de Pantalla

Si aplica, añade capturas para explicar el problema.

## 🖥️ Entorno

- SO: [ej. Windows 11]
- Python: [ej. 3.11.5]
- Versión de la app: [ej. 1.0.0]

## 📝 Información Adicional

Cualquier otro contexto sobre el problema.
```

---

## 💡 Sugerir Mejoras

### 📋 Plantilla de Sugerencia

```markdown
## 🚀 Resumen de la Característica

Descripción breve de la mejora propuesta.

## 🎯 Problema que Resuelve

¿Qué problema actual resuelve esta característica?

## 💡 Solución Propuesta

Descripción clara de cómo implementarías la solución.

## 🎨 Alternativas Consideradas

¿Qué otras soluciones consideraste?

## 📊 Impacto Esperado

¿Cómo mejoraría la experiencia del usuario?

## 🔧 Complejidad de Implementación

- [ ] Fácil (< 1 día)
- [ ] Medio (1-3 días)  
- [ ] Difícil (> 3 días)
```

---

## 📚 Mejorar Documentación

### 🎯 Tipos de Mejoras

- **📝 Correcciones**: Errores de ortografía, gramática o formato
- **🔗 Enlaces**: Actualizar enlaces rotos o añadir referencias útiles
- **📸 Ejemplos**: Agregar capturas de pantalla o ejemplos de código
- **🌐 Traducciones**: Traducir documentación a otros idiomas
- **📋 Guías**: Crear tutoriales paso a paso

### ✅ Verificación de Documentación

- [ ] La información es precisa y actualizada
- [ ] Los enlaces funcionan correctamente
- [ ] El formato Markdown es correcto
- [ ] Las imágenes se muestran correctamente
- [ ] El tono es consistente con el resto del proyecto

---

## 🏷️ Convenciones de Commits

### 📝 Formato

```
<emoji> <tipo>(alcance): <descripción>

[cuerpo opcional]

[pie opcional]
```

### 🎨 Tipos de Commit

- ✨ `feat`: Nueva característica
- 🐛 `fix`: Corrección de error
- 📝 `docs`: Cambios en documentación
- 🎨 `style`: Cambios de formato (espacios, comas, etc.)
- ♻️ `refactor`: Refactorización de código
- ⚡ `perf`: Mejora de rendimiento
- ✅ `test`: Añadir o corregir pruebas
- 🔧 `chore`: Cambios en herramientas o configuración

### 📋 Ejemplos

```bash
# ✅ Buenos ejemplos
git commit -m "✨ feat(ui): agregar botón de exportar historial"
git commit -m "🐛 fix(api): corregir timeout en conexión Cerebras"
git commit -m "📝 docs(readme): actualizar instrucciones de instalación"
git commit -m "🎨 style(ui): mejorar espaciado en botones principales"

# ❌ Evitar
git commit -m "fix stuff"
git commit -m "changes"
git commit -m "update"
```

---

## ✅ Lista de Verificación

### 📋 Antes de Enviar Pull Request

- [ ] 🧪 He probado mi código localmente
- [ ] 📝 He actualizado la documentación relevante
- [ ] 🎨 Mi código sigue los estándares del proyecto
- [ ] 💬 Los commits siguen las convenciones establecidas
- [ ] 🔍 He revisado mi código para errores obvios
- [ ] 📱 He probado en diferentes resoluciones (si aplica)
- [ ] 🔗 Las URLs y enlaces funcionan correctamente
- [ ] 🚨 No he incluido información sensible (API keys, contraseñas)

### 📋 Para Nuevas Características

- [ ] 📋 He actualizado el README si es necesario
- [ ] 📝 He añadido docstrings a las funciones nuevas
- [ ] 🎯 La característica resuelve un problema real
- [ ] 🔄 Es compatible con versiones existentes
- [ ] 📊 He considerado el impacto en rendimiento

### 📋 Para Corrección de Errores

- [ ] 🎯 He identificado la causa raíz del problema
- [ ] 🧪 He probado que la corrección funciona
- [ ] 🔄 He verificado que no rompe otras funciones
- [ ] 📝 He documentado el cambio en CHANGELOG.md

---

## 🎉 ¡Gracias por Contribuir!

Tu contribución hace que **Llama4 Ortografía AI** sea mejor para todos. Cada mejora, por pequeña que sea, es valiosa para la comunidad.

### 🌟 Reconocimientos

Todos los contribuidores serán reconocidos en:
- 📋 README.md
- 📝 CHANGELOG.md  
- 🎉 Releases de GitHub

### 💬 ¿Necesitas Ayuda?

- 💬 **Discusiones**: Usa GitHub Discussions para preguntas generales
- 🐛 **Issues**: Reporta bugs o sugiere características
- 📧 **Email**: Contacta directamente para temas sensibles

---

<div align="center">

```
╔═══════════════════════════════════════════════════════════════╗
║  🤝 ¡Juntos hacemos mejor software!                          ║
║     Gracias por ser parte de la comunidad 🔤                ║
╚═══════════════════════════════════════════════════════════════╝
```

**Hecho con ❤️ por la comunidad**

</div>
