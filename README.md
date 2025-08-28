# 🔤 Llama4 Ortografía AI - Corrector Inteligente
![Banner](Banner.png)

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Cerebras](https://img.shields.io/badge/Cerebras-AI-orange?style=for-the-badge)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-GUI-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</div>

## 📋 Descripción

**Llama4 Ortografía AI** es una aplicación de escritorio que utiliza la potencia de **Cerebras AI** con el modelo **Llama 4** para corregir automáticamente errores ortográficos y mejorar la redacción de textos de manera profesional.

### ✨ Características Principales

- 🔍 **Corrección Ortográfica Inteligente**: Corrige errores de ortografía, acentos y puntuación
- 🚀 **Mejora Profesional**: Transforma mensajes casuales en comunicación corporativa
- 📱 **Interfaz Moderna**: Diseño intuitivo con tema oscuro y elementos visuales atractivos
- 🔄 **Múltiples Opciones**: Genera 2 variantes diferentes para cada procesamiento
- 📋 **Copia Rápida**: Un clic para copiar resultados al portapapeles
- ⚡ **Procesamiento Asíncrono**: No bloquea la interfaz durante el procesamiento
- 🔒 **Configuración SSL**: Compatible con certificados corporativos

## 🎯 ¿Para quién es esta aplicación?

- 📝 **Escritores y redactores** que necesitan corrección rápida
- 💼 **Profesionales corporativos** que quieren mejorar su comunicación
- 🏢 **Equipos de trabajo** que buscan estandarizar su redacción
- 🎓 **Estudiantes** que necesitan pulir sus textos académicos
- 👨‍💻 **Desarrolladores** que documenten en español

## 🛠️ Tecnologías Utilizadas

| Tecnología | Propósito | Versión |
|------------|-----------|---------|
| **Python** | Lenguaje principal | 3.8+ |
| **CustomTkinter** | Interfaz gráfica moderna | Latest |
| **Cerebras AI SDK** | Motor de inteligencia artificial | Latest |
| **Pyperclip** | Gestión de portapapeles | Latest |
| **Python-dotenv** | Variables de entorno | Latest |

## 📦 Instalación

### 1️⃣ Requisitos Previos

```bash
# Verificar versión de Python
python --version  # Debe ser 3.8 o superior
```

### 2️⃣ Clonar el Repositorio

```bash
git clone https://github.com/tuusuario/LlamaOrtografiaAI.git
cd LlamaOrtografiaAI
```

### 3️⃣ Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4️⃣ Configurar API Key

1. Crea un archivo `.env` en la raíz del proyecto:

```bash
# .env
CEREBRAS_API_KEY=tu_api_key_aqui
```

2. Obtén tu API key gratuita en [Cerebras AI](https://cerebras.ai/)

### 5️⃣ Ejecutar la Aplicación

```bash
python AppLlama4Ortografia.py
```

## 🚀 Guía de Uso

### Paso 1: Ingresar Texto
- 📝 Escribe directamente en el área de texto
- 📋 O usa el botón "Pegar" para traer texto del portapapeles

### Paso 2: Elegir Acción
- ✨ **Corregir**: Solo corrige ortografía y acentos
- 🚀 **Mejorar**: Profesionaliza el mensaje completo

### Paso 3: Revisar Resultados
- 👀 Revisa las 2 opciones generadas
- 📋 Copia la que más te guste con un clic

### Ejemplo de Uso

**Texto Original:**
```
hola, nesesito que me ayudes con el reporte de ventas porke no entiendo los datos
```

**Opción Corregida:**
```
Hola, necesito que me ayudes con el reporte de ventas porque no entiendo los datos
```

**Opción Mejorada:**
```
Buenos días, requiero asistencia para interpretar los datos del reporte de ventas.
```

## 🎨 Capturas de Pantalla

![1756395190024](image/README/1756395190024.png)

## ⚙️ Configuración Avanzada

### Certificados SSL Corporativos

Si trabajas en un entorno corporativo con certificados personalizados:

```python
# La aplicación busca automáticamente en:
cert_path = r"C:\temp\Certificados\cacert.pem"
```

### Personalización de Modelos

Puedes cambiar el modelo de IA editando la variable en el código:

```python
self.model = "llama-4-scout-17b-16e-instruct"  # Modelo actual
```

## 🔧 Solución de Problemas

### ❌ Error de API Key
```
❌ Error de API Key
```
**Solución**: Verifica que tu API key esté correctamente configurada en el archivo `.env`

### ❌ Sin conexión
```
❌ Sin conexión
```
**Solución**: 
1. Verifica tu conexión a internet
2. Revisa configuración de firewall/proxy
3. Confirma que la API de Cerebras esté disponible

### ❌ Error al pegar
```
Error al pegar: [error message]
```
**Solución**: Verifica que tengas contenido de texto en el portapapeles

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Por favor:

1. 🍴 Fork el proyecto
2. 🌟 Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. 📝 Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push a la rama (`git push origin feature/AmazingFeature`)
5. 🔄 Abre un Pull Request

### 💡 Ideas para Contribuir

- 🌍 Soporte para más idiomas
- 🎨 Temas de colores personalizables
- 📊 Estadísticas de uso
- 🔄 Historial de correcciones
- 📱 Versión web/móvil

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para detalles.

## 👨‍💻 Autor

**Tu Nombre**
- 🐙 GitHub: [@junortiz](https://github.com/junortiz)
- 💼 LinkedIn: [Tu Perfil](https://www.linkedin.com/in/junioraoa/)

## 🙏 Agradecimientos

- 🤖 **Cerebras AI** por proporcionar acceso a modelos Llama 4
- 🎨 **CustomTkinter** por la biblioteca de interfaz moderna
- 🐍 **Python Community** por las excelentes bibliotecas

## ⭐ ¿Te gusta el proyecto?

¡Dale una estrella ⭐ en GitHub y compártelo con tus colegas!

---

<div align="center">

**Hecho con ❤️ y mucho ☕ en Colombia 🇨🇴**


</div>
