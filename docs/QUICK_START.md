# 🚀 Guía de Inicio Rápido - Llama4 Ortografía AI

<div align="center">

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🔤 LLAMA4 ORTOGRAFÍA AI                                   ║
║                      ¡Listo en 5 minutos! ⏱️                               ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

![Quick Start](https://img.shields.io/badge/Quick_Start-5_minutos-brightgreen?style=for-the-badge)
![Principiante](https://img.shields.io/badge/Nivel-Principiante-blue?style=for-the-badge)

</div>

¿Quieres empezar a usar **Llama4 Ortografía AI** ahora mismo? Esta guía te llevará desde cero hasta tener la aplicación funcionando en menos de 5 minutos. 🚀

---

## ⚡ Instalación Express

### 🎯 Opción 1: Instalación Automática (Recomendada)

```bash
# 1️⃣ Clona el repositorio
git clone https://github.com/tuusuario/LlamaOrtografiaAI.git
cd LlamaOrtografiaAI

# 2️⃣ Ejecuta el instalador automático
python install.py

# 3️⃣ ¡Listo! Sigue las instrucciones en pantalla
```

### 🛠️ Opción 2: Instalación Manual

```bash
# 1️⃣ Clona el repositorio
git clone https://github.com/tuusuario/LlamaOrtografiaAI.git
cd LlamaOrtografiaAI

# 2️⃣ Instala dependencias
pip install -r requirements.txt

# 3️⃣ Configura tu API key
cp .env.example .env
# Edita .env y añade tu API key de Cerebras

# 4️⃣ Ejecuta la aplicación
python AppLlama4Ortografia.py
```

---

## 🔑 Configuración de API Key

### 1️⃣ Obtener API Key Gratuita

1. 🌐 Ve a [Cerebras AI](https://cerebras.ai/)
2. 📝 Regístrate con tu email
3. 🔑 Genera tu API key gratuita
4. 📋 Copia la API key

### 2️⃣ Configurar en la Aplicación

```bash
# Editar archivo .env
CEREBRAS_API_KEY=tu_api_key_aqui
```

---

## 🎯 Primera Corrección

### ✨ Ejemplo Práctico

1. **📝 Texto de Prueba**: Pega este texto con errores:
   ```
   hola, nesesito que me ayudes con el reporte de ventas porke no entiendo los datos del mes pasado
   ```

2. **🔄 Proceso**:
   - 📋 Haz clic en "Pegar" o escribe el texto directamente
   - ✨ Haz clic en "Corregir" para corrección ortográfica
   - 🚀 O haz clic en "Mejorar" para profesionalizar el mensaje

3. **📊 Resultados Esperados**:
   
   **Opción Corregida:**
   ```
   Hola, necesito que me ayudes con el reporte de ventas porque no entiendo los datos del mes pasado
   ```
   
   **Opción Mejorada:**
   ```
   Buenos días, requiero asistencia para interpretar los datos del reporte de ventas del mes anterior.
   ```

4. **📋 Copiar Resultado**:
   - Haz clic en "📋 Copiar" en la opción que prefieras
   - ¡Listo para usar!

---

## 🎮 Controles de la Aplicación

### 🔘 Botones Principales

| Botón | Función | Atajo |
|-------|---------|-------|
| **📋 Pegar** | Pega texto del portapapeles | - |
| **✨ Corregir** | Solo corrige ortografía | - |
| **🚀 Mejorar** | Profesionaliza el mensaje | - |
| **🗑️ Limpiar** | Limpia todo el contenido | - |

### 📊 Indicadores de Estado

- **✅ Conectado a Cerebras AI**: API funcionando correctamente
- **❌ Sin conexión**: Verificar internet y API key
- **⏳ Procesando**: La IA está trabajando en tu texto
- **✅ Completado**: Resultados listos para usar

---

## 🚨 Solución Rápida de Problemas

### ❌ "Error de API Key"

**Causa**: API key no configurada o incorrecta

**Solución**:
```bash
# 1. Verifica tu archivo .env
cat .env

# 2. Asegúrate de que contenga:
CEREBRAS_API_KEY=tu_api_key_real_aqui

# 3. Reinicia la aplicación
```

### ❌ "Sin conexión"

**Causa**: Problemas de red o firewall

**Solución**:
- ✅ Verifica tu conexión a internet
- 🔥 Revisa configuración de firewall
- 🌐 Si estás en red corporativa, contacta IT

### ❌ "Error al instalar dependencias"

**Causa**: Problema con pip o Python

**Solución**:
```bash
# Actualizar pip
python -m pip install --upgrade pip

# Instalar una por una
pip install customtkinter
pip install cerebras-cloud-sdk
pip install pyperclip
pip install python-dotenv
```

### ❌ La aplicación se cierra inmediatamente

**Causa**: Error en el código o dependencias

**Solución**:
```bash
# Ejecutar con debug para ver el error
python -u AppLlama4Ortografia.py
```

---

## 💡 Tips para Mejores Resultados

### ✨ Para Corrección Ortográfica

- ✅ **Perfecto para**: Emails, documentos, mensajes de chat
- 📝 **Conserva**: El estilo y tono original del texto
- 🎯 **Corrige**: Solo errores de ortografía, acentos y puntuación

### 🚀 Para Mejora Profesional

- ✅ **Perfecto para**: Comunicación corporativa, presentaciones
- 📈 **Mejora**: Tono, formalidad y claridad
- 🎯 **Transforma**: Mensajes casuales en comunicación profesional

### 📋 Casos de Uso Recomendados

1. **📧 Emails Corporativos**: Mejora antes de enviar
2. **💬 Chat de Trabajo**: Profesionaliza mensajes rápidos
3. **📄 Documentos**: Corrige antes de compartir
4. **📱 Redes Sociales**: Pulir publicaciones importantes
5. **📝 Reportes**: Mejorar claridad y profesionalismo

---

## 🎉 ¡Listo para Usar!

Ahora tienes todo lo necesario para usar **Llama4 Ortografía AI**. La aplicación es intuitiva, pero si necesitas más ayuda:

### 📚 Recursos Adicionales

- 📖 [README Completo](../README.md) - Documentación detallada
- 🔧 [Guía Técnica](TECHNICAL.md) - Para desarrolladores
- 🤝 [Cómo Contribuir](../CONTRIBUTING.md) - Únete al proyecto
- 🐛 [Reportar Problemas](https://github.com/junortiz/LlamaOrtografiaAI/issues) - Ayúdanos a mejorar

### 💬 Soporte y Comunidad

- 🐙 **GitHub**: [Issues y Discusiones](https://github.com/junortiz/LlamaOrtografiaAI)
- 💼 **LinkedIn**: [junortiz](https://www.linkedin.com/in/junioraoa/)

---

<div align="center">

```
╔═══════════════════════════════════════════════════════════════╗
║  🎉 ¡Felicidades! Ya tienes tu corrector IA funcionando      ║
║      Empieza a transformar tus textos ahora mismo 🚀         ║
╚═══════════════════════════════════════════════════════════════╝
```

**⭐ Si te gusta el proyecto, no olvides darle una estrella en GitHub**

</div>
