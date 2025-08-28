# 🚀 Script de Instalación Automática - Llama4 Ortografía AI

"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            🔤 LLAMA4 ORTOGRAFÍA AI - INSTALADOR AUTOMÁTICO                  ║
║                                                                              ║
║  Este script automatiza la instalación completa de la aplicación            ║
║  incluyendo la verificación de dependencias y configuración inicial         ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import subprocess
import sys
import os
from pathlib import Path

def print_banner():
    """🎨 Muestra el banner de inicio de la instalación"""
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🔤 LLAMA4 ORTOGRAFÍA AI                                   ║
║                        INSTALADOR AUTOMÁTICO                                ║
║                                                                              ║
║  🚀 Configurando tu corrector inteligente...                                ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """)

def check_python_version():
    """🐍 Verifica que la versión de Python sea compatible"""
    print("🔍 Verificando versión de Python...")
    
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Incompatible")
        print("⚠️ Se requiere Python 3.8 o superior")
        return False

def install_requirements():
    """📦 Instala las dependencias del archivo requirements.txt"""
    print("📦 Instalando dependencias...")
    
    try:
        # Verificar si existe requirements.txt
        if not Path("requirements.txt").exists():
            print("❌ Archivo requirements.txt no encontrado")
            return False
        
        # Instalar dependencias
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependencias instaladas correctamente")
            return True
        else:
            print("❌ Error al instalar dependencias:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error durante la instalación: {e}")
        return False

def setup_environment():
    """⚙️ Configura el archivo de variables de entorno"""
    print("⚙️ Configurando variables de entorno...")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists() and env_example.exists():
        try:
            # Copiar archivo de ejemplo
            with open(env_example, 'r', encoding='utf-8') as source:
                content = source.read()
            
            with open(env_file, 'w', encoding='utf-8') as target:
                target.write(content)
            
            print("✅ Archivo .env creado desde plantilla")
            print("⚠️ IMPORTANTE: Configura tu CEREBRAS_API_KEY en el archivo .env")
            return True
            
        except Exception as e:
            print(f"❌ Error al crear .env: {e}")
            return False
    elif env_file.exists():
        print("✅ Archivo .env ya existe")
        return True
    else:
        print("⚠️ No se encontró plantilla .env.example")
        return True

def test_installation():
    """🧪 Prueba que la instalación funcione correctamente"""
    print("🧪 Probando instalación...")
    
    try:
        # Intentar importar las dependencias principales
        import customtkinter
        import pyperclip
        from dotenv import load_dotenv
        from cerebras.cloud.sdk import Cerebras
        
        print("✅ Todas las dependencias se importaron correctamente")
        return True
        
    except ImportError as e:
        print(f"❌ Error al importar dependencias: {e}")
        return False

def create_desktop_shortcut():
    """🖥️ Crea un acceso directo en el escritorio (Windows)"""
    print("🖥️ Creando acceso directo...")
    
    try:
        if sys.platform == "win32":
            import winshell
            from win32com.client import Dispatch
            
            desktop = winshell.desktop()
            path = os.path.join(desktop, "Llama4 Ortografía AI.lnk")
            target = os.path.join(os.getcwd(), "AppLlama4Ortografia.py")
            
            shell = Dispatch('WScript.Shell')
            shortcut = shell.CreateShortCut(path)
            shortcut.Targetpath = sys.executable
            shortcut.Arguments = f'"{target}"'
            shortcut.WorkingDirectory = os.getcwd()
            shortcut.IconLocation = target
            shortcut.save()
            
            print("✅ Acceso directo creado en el escritorio")
            return True
        else:
            print("ℹ️ Acceso directo solo disponible en Windows")
            return True
            
    except Exception as e:
        print(f"⚠️ No se pudo crear el acceso directo: {e}")
        return True  # No es crítico

def main():
    """🎯 Función principal del instalador"""
    print_banner()
    
    # Lista de pasos de instalación
    steps = [
        ("🐍 Verificar Python", check_python_version),
        ("📦 Instalar dependencias", install_requirements),
        ("⚙️ Configurar entorno", setup_environment),
        ("🧪 Probar instalación", test_installation),
        ("🖥️ Crear acceso directo", create_desktop_shortcut)
    ]
    
    success_count = 0
    
    for step_name, step_function in steps:
        print(f"\n{step_name}...")
        if step_function():
            success_count += 1
        else:
            print(f"❌ Falló: {step_name}")
    
    # Resumen final
    print("\n" + "="*70)
    print(f"📊 RESUMEN: {success_count}/{len(steps)} pasos completados")
    
    if success_count >= len(steps) - 1:  # -1 porque acceso directo es opcional
        print("""
✅ ¡INSTALACIÓN COMPLETADA EXITOSAMENTE!

🎯 PRÓXIMOS PASOS:
1. 🔑 Configura tu CEREBRAS_API_KEY en el archivo .env
2. 🚀 Ejecuta: python AppLlama4Ortografia.py
3. 🎉 ¡Disfruta corrigiendo textos con IA!

🔗 ENLACES ÚTILES:
   • Obtener API Key: https://cerebras.ai/
   • Documentación: Ver README.md
   • Soporte: Crear issue en GitHub

        """)
    else:
        print("""
❌ INSTALACIÓN INCOMPLETA

🔧 SOLUCIONES:
• Verifica tu conexión a internet
• Ejecuta como administrador si es necesario
• Revisa los mensajes de error anteriores
• Instala manualmente: pip install -r requirements.txt

        """)

if __name__ == "__main__":
    main()
