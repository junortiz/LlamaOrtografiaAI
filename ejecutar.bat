@echo off
REM ╔══════════════════════════════════════════════════════════════════════════════╗
REM ║               🔤 LLAMA4 ORTOGRAFÍA AI - EJECUTAR APLICACIÓN                  ║
REM ║                                                                              ║
REM ║  Script batch para ejecutar la aplicación en Windows de forma sencilla      ║
REM ╚══════════════════════════════════════════════════════════════════════════════╝

title 🔤 Llama4 Ortografía AI - Corrector Inteligente

echo.
echo ╔══════════════════════════════════════════════════════════════════════════════╗
echo ║                    🔤 LLAMA4 ORTOGRAFÍA AI                                   ║
echo ║                      INICIANDO APLICACIÓN...                                ║
echo ╚══════════════════════════════════════════════════════════════════════════════╝
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python no está instalado o no está en el PATH
    echo 📥 Descarga Python desde: https://python.org
    echo.
    pause
    exit /b 1
)

REM Verificar si existe el archivo principal
if not exist "AppLlama4Ortografia.py" (
    echo ❌ No se encontró AppLlama4Ortografia.py
    echo 📁 Asegúrate de ejecutar este archivo desde la carpeta correcta
    echo.
    pause
    exit /b 1
)

REM Verificar si existe el archivo .env
if not exist ".env" (
    echo ⚠️ Archivo .env no encontrado
    echo 🔑 Necesitas configurar tu API key de Cerebras
    echo.
    if exist ".env.example" (
        echo 📋 Copiando archivo de ejemplo...
        copy ".env.example" ".env" >nul
        echo ✅ Archivo .env creado desde plantilla
        echo.
        echo 🚨 IMPORTANTE: Edita el archivo .env y configura tu CEREBRAS_API_KEY
        echo 🌐 Obtén tu API key en: https://cerebras.ai/
        echo.
        echo 📝 Presiona cualquier tecla cuando hayas configurado tu API key...
        pause >nul
    ) else (
        echo ❌ Tampoco se encontró .env.example
        echo 📝 Crea manualmente un archivo .env con: CEREBRAS_API_KEY=tu_api_key
        echo.
        pause
        exit /b 1
    )
)

echo 🚀 Iniciando Llama4 Ortografía AI...
echo.

REM Ejecutar la aplicación
python AppLlama4Ortografia.py

REM Verificar si hubo error al ejecutar
if errorlevel 1 (
    echo.
    echo ❌ Error al ejecutar la aplicación
    echo.
    echo 🔧 POSIBLES SOLUCIONES:
    echo    • Verifica que todas las dependencias estén instaladas
    echo    • Ejecuta: pip install -r requirements.txt
    echo    • Verifica tu API key en el archivo .env
    echo    • Revisa tu conexión a internet
    echo.
    pause
) else (
    echo.
    echo ✅ Aplicación cerrada correctamente
)

echo.
echo 👋 ¡Gracias por usar Llama4 Ortografía AI!
timeout /t 3 >nul
