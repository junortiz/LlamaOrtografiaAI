"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🔤 LLAMA4 ORTOGRAFÍA - CORRECTOR IA                      ║
║                                                                              ║
║  📝 Descripción: Aplicación de escritorio para corrección ortográfica       ║
║      y mejora de textos usando la API de Cerebras AI (Llama 4)              ║
║                                                                              ║
║  🛠️  Tecnologías:                                                            ║
║      • CustomTkinter - Interfaz gráfica moderna                             ║
║      • Cerebras AI - Motor de inteligencia artificial                       ║
║      • Python 3.8+ - Lenguaje de programación                              ║
║                                                                              ║
║  ✨ Características:                                                         ║
║      • Corrección automática de ortografía                                  ║
║      • Mejora profesional de mensajes                                       ║
║      • Interfaz intuitiva y moderna                                         ║
║      • Múltiples opciones de resultado                                      ║
║      • Copia rápida al portapapeles                                         ║
║                                                                              ║
║  👨‍💻 Autor: junior.aoa                                                       ║
║  📅 Fecha: Agosto 2025                                                      ║
║  🔗 GitHub: https://github.com/junortiz/LlamaOrtografiaAI                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import threading
import pyperclip
import os
import ssl
import certifi
import urllib3
from cerebras.cloud.sdk import Cerebras
from dotenv import load_dotenv

# ═══════════════════════════════════════════════════════════════════════════════
# 🎨 CONFIGURACIÓN DE TEMA Y APARIENCIA
# ═══════════════════════════════════════════════════════════════════════════════
ctk.set_appearance_mode("dark")  # Tema oscuro por defecto
ctk.set_default_color_theme("blue")  # Esquema de colores azul


class AppLlama4Ortografia:
    """
    🔤 Clase principal de la aplicación Llama4 Ortografía
    
    Esta clase maneja toda la lógica de la aplicación, incluyendo:
    - Interfaz gráfica de usuario
    - Conexión con la API de Cerebras AI
    - Procesamiento de texto para corrección y mejora
    - Gestión de resultados múltiples
    
    Variables principales:
    - client: Cliente de la API de Cerebras
    - model: Modelo de IA utilizado ("llama-4-scout-17b-16e-instruct")
    - ventana: Ventana principal de la aplicación
    - texto_original: Almacena el texto ingresado por el usuario
    - opciones_corregidas: Lista de opciones generadas por la IA
    """
    
    def __init__(self):
        """
        🚀 Constructor de la aplicación
        
        Inicializa todos los componentes necesarios:
        1. Configuración SSL para conexiones seguras
        2. Inicialización de la API de Cerebras
        3. Creación de la interfaz gráfica
        4. Configuración de variables de estado
        """
        # Configurar SSL y API
        self._configurar_ssl()
        self._inicializar_api()
        
        # Crear ventana principal
        self.ventana = ctk.CTk()
        self.ventana.title("🔤 Llama4 - Corrector & Mejorador")
        self.ventana.geometry("500x800")
        self.ventana.resizable(True, True)
        
        # Mantener siempre en primer plano (deshabilitado por defecto)
        self.ventana.attributes("-topmost", False)
        
        # Configurar el grid para responsive design
        self.ventana.grid_columnconfigure(0, weight=1)
        
        # Variables de estado de la aplicación
        self.texto_original = ""  # Texto ingresado por el usuario
        self.opciones_corregidas = []  # Lista de correcciones generadas
        
        # Crear interfaz y centrar ventana
        self._crear_interfaz()
        self._centrar_ventana()
        
    def _configurar_ssl(self):
        """
        🔒 Configura SSL con certificado corporativo de Bancolombia
        
        Esta función busca el certificado corporativo y lo configura
        como el certificado por defecto para conexiones HTTPS.
        Si no encuentra el certificado, usa la configuración por defecto.
        
        Variables de entorno configuradas:
        - REQUESTS_CA_BUNDLE: Ruta del certificado para requests
        - SSL_CERT_FILE: Ruta del certificado para SSL
        """
        load_dotenv()  # Cargar variables de entorno desde .env
        
        # Ruta del certificado corporativo
        cert_path = r"C:\temp\Certificados_Bancolombia\cacert.pem"
        
        if os.path.exists(cert_path):
            # Configurar certificado personalizado
            os.environ['REQUESTS_CA_BUNDLE'] = cert_path
            os.environ['SSL_CERT_FILE'] = cert_path
            print(f"✅ SSL configurado con certificado: {cert_path}")
        else:
            # Usar certificado por defecto
            print("⚠️ Certificado no encontrado, usando por defecto")
    
    def _inicializar_api(self):
        """
        🤖 Inicializa la conexión con la API de Cerebras AI
        
        Configura el cliente de Cerebras usando la API key del entorno.
        El modelo utilizado es "llama-4-scout-17b-16e-instruct" que es
        especialmente bueno para tareas de procesamiento de lenguaje natural.
        
        Variables configuradas:
        - client: Instancia del cliente Cerebras
        - model: Nombre del modelo de IA a utilizar
        """
        try:
            # Inicializar cliente con API key desde variable de entorno
            self.client = Cerebras(api_key=os.environ.get("CEREBRAS_API_KEY"))
            
            # Modelo específico optimizado para corrección de texto
            self.model = "llama-4-scout-17b-16e-instruct"
            
            print("✅ API de Cerebras inicializada")
        except Exception as e:
            print(f"❌ Error al inicializar API: {e}")
            self.client = None  # Marcar cliente como no disponible
    
    def _crear_interfaz(self):
        """
        🎨 Crea la interfaz gráfica de usuario completa
        
        Construye todos los elementos visuales de la aplicación:
        1. Header con título y estado de conexión
        2. Botones principales (Pegar, Corregir, Mejorar, Limpiar)
        3. Área de texto original
        4. Frame para mostrar correcciones
        5. Barra de progreso y estado del proceso
        
        La interfaz usa un diseño responsive con grid system.
        """
        
        # ═══════════════════════════════════════════════════════════════════
        # 📋 HEADER - Título y estado de conexión
        # ═══════════════════════════════════════════════════════════════════
        header_frame = ctk.CTkFrame(self.ventana)
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10,5))
        header_frame.grid_columnconfigure(1, weight=1)
        
        # Título principal con emoji y estilo
        titulo = ctk.CTkLabel(
            header_frame, 
            text="🔤 Corrector & Mejorador",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        titulo.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Indicador de estado de conexión con la API
        self.estado_label = ctk.CTkLabel(
            header_frame,
            text="🔄 Verificando conexión...",
            font=ctk.CTkFont(size=11)
        )
        self.estado_label.grid(row=1, column=0, columnspan=2, pady=(0,10))
        
        # ═══════════════════════════════════════════════════════════════════
        # 🔘 BOTONES PRINCIPALES - Acciones de la aplicación
        # ═══════════════════════════════════════════════════════════════════
        botones_frame = ctk.CTkFrame(self.ventana)
        botones_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=5)
        botones_frame.grid_columnconfigure((0,1,2,3), weight=1)
        
        # Botón para pegar texto del portapapeles
        self.btn_pegar = ctk.CTkButton(
            botones_frame,
            text="📋 Pegar",
            command=self.pegar_texto,
            height=35,
            font=ctk.CTkFont(size=11, weight="bold")
        )
        self.btn_pegar.grid(row=0, column=0, padx=3, pady=10, sticky="ew")
        
        # Botón para corregir ortografía (color verde)
        self.btn_corregir = ctk.CTkButton(
            botones_frame,
            text="✨ Corregir",
            command=lambda: self.iniciar_procesamiento("corregir"),
            height=35,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#2B9348",  # Verde
            hover_color="#1E6B35"
        )
        self.btn_corregir.grid(row=0, column=1, padx=3, pady=10, sticky="ew")
        
        # Botón para mejorar mensaje (color naranja)
        self.btn_mejorar = ctk.CTkButton(
            botones_frame,
            text="🚀 Mejorar",
            command=lambda: self.iniciar_procesamiento("mejorar"),
            height=35,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#FF9800",  # Naranja
            hover_color="#F57C00"
        )
        self.btn_mejorar.grid(row=0, column=2, padx=3, pady=10, sticky="ew")
        
        # Botón para limpiar todo (color rojo)
        self.btn_limpiar = ctk.CTkButton(
            botones_frame,
            text="🗑️ Limpiar",
            command=self.limpiar_todo,
            height=35,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color="#D32F2F",  # Rojo
            hover_color="#B71C1C"
        )
        self.btn_limpiar.grid(row=0, column=3, padx=3, pady=10, sticky="ew")
        
        # ═══════════════════════════════════════════════════════════════════
        # 📝 ÁREA DE TEXTO ORIGINAL - Input del usuario
        # ═══════════════════════════════════════════════════════════════════
        texto_frame = ctk.CTkFrame(self.ventana)
        texto_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=5)
        texto_frame.grid_columnconfigure(0, weight=1)
        
        # Etiqueta del área de texto
        ctk.CTkLabel(
            texto_frame,
            text="📝 Texto Original:",
            font=ctk.CTkFont(size=13, weight="bold")
        ).grid(row=0, column=0, sticky="w", padx=10, pady=(10,5))
        
        # Caja de texto para el input del usuario
        self.texto_input = ctk.CTkTextbox(
            texto_frame,
            height=120,
            font=ctk.CTkFont(size=12),
            wrap="word"  # Ajuste de línea automático
        )
        self.texto_input.grid(row=1, column=0, sticky="ew", padx=10, pady=(0,10))
        
        # ═══════════════════════════════════════════════════════════════════
        # 📋 FRAME PARA CORRECCIONES - Resultados de la IA
        # ═══════════════════════════════════════════════════════════════════
        self.correcciones_frame = ctk.CTkFrame(self.ventana)
        self.correcciones_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=5)
        self.correcciones_frame.grid_columnconfigure(0, weight=1)
        
        # ═══════════════════════════════════════════════════════════════════
        # ⏳ ÁREA DE PROGRESO - Estado del procesamiento
        # ═══════════════════════════════════════════════════════════════════
        self.progress_frame = ctk.CTkFrame(self.ventana)
        self.progress_frame.grid(row=4, column=0, sticky="ew", padx=10, pady=(5,10))
        
        # Barra de progreso visual
        self.progress_bar = ctk.CTkProgressBar(self.progress_frame)
        self.progress_bar.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        self.progress_bar.set(0)  # Inicializar en 0%
        
        # Etiqueta de estado del proceso
        self.estado_proceso = ctk.CTkLabel(
            self.progress_frame,
            text="Listo para corregir texto",
            font=ctk.CTkFont(size=11)
        )
        self.estado_proceso.grid(row=1, column=0, pady=(0,10))
        
        # Verificar conexión al inicio en hilo separado
        threading.Thread(target=self._verificar_conexion_inicial, daemon=True).start()
    
    def _centrar_ventana(self):
        """
        🎯 Centra la ventana en la pantalla
        
        Calcula las coordenadas para centrar la ventana en el monitor principal
        basándose en las dimensiones de la pantalla y el tamaño de la ventana.
        """
        self.ventana.update_idletasks()  # Actualizar geometría
        
        # Obtener dimensiones de la ventana
        width = self.ventana.winfo_width()
        height = self.ventana.winfo_height()
        
        # Calcular posición central
        x = (self.ventana.winfo_screenwidth() // 2) - (width // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (height // 2)
        
        # Aplicar posición
        self.ventana.geometry(f"{width}x{height}+{x}+{y}")
    
    def _verificar_conexion_inicial(self):
        """
        🔍 Verifica la conexión con la API al iniciar la aplicación
        
        Hace una prueba simple con la API para verificar que la conexión
        y la API key funcionan correctamente. Actualiza el indicador visual
        según el resultado de la prueba.
        """
        try:
            if self.client:
                # Hacer prueba con mensaje mínimo
                response = self.client.chat.completions.create(
                    messages=[{"role": "user", "content": "test"}],
                    model=self.model,
                    max_completion_tokens=5
                )
                # Conexión exitosa
                self.estado_label.configure(
                    text="✅ Conectado a Cerebras AI", 
                    text_color="#4CAF50"
                )
            else:
                # No hay cliente inicializado
                self.estado_label.configure(
                    text="❌ Error de API Key", 
                    text_color="#F44336"
                )
        except Exception as e:
            # Error en la conexión
            self.estado_label.configure(
                text="❌ Sin conexión", 
                text_color="#F44336"
            )
    
    def pegar_texto(self):
        """
        📋 Pega texto del portapapeles al área de texto
        
        Lee el contenido del portapapeles del sistema y lo inserta
        en el área de texto principal. Muestra información sobre
        la cantidad de caracteres pegados.
        """
        try:
            texto = pyperclip.paste()  # Obtener texto del portapapeles
            
            if texto:
                # Limpiar área de texto y pegar contenido
                self.texto_input.delete("1.0", "end")
                self.texto_input.insert("1.0", texto)
                
                # Actualizar estado con información del texto
                self.estado_proceso.configure(
                    text=f"Texto pegado: {len(texto)} caracteres"
                )
            else:
                # Portapapeles vacío
                self.estado_proceso.configure(text="Portapapeles vacío")
                
        except Exception as e:
            # Error al acceder al portapapeles
            messagebox.showerror("Error", f"Error al pegar: {e}")
    
    def limpiar_todo(self):
        """
        🗑️ Limpia todas las áreas de texto y reinicia la interfaz
        
        Borra el contenido del área de texto principal, elimina todas las
        correcciones mostradas, reinicia la barra de progreso y actualiza
        el estado a limpio.
        """
        self.texto_input.delete("1.0", "end")  # Limpiar texto original
        self._limpiar_correcciones()  # Limpiar área de resultados
        self.progress_bar.set(0)  # Reiniciar progreso
        self.estado_proceso.configure(text="Todo limpiado")
    
    def _limpiar_correcciones(self):
        """
        🧹 Elimina todos los widgets del área de correcciones
        
        Itera sobre todos los widgets hijos del frame de correcciones
        y los destruye para limpiar el área de resultados.
        """
        for widget in self.correcciones_frame.winfo_children():
            widget.destroy()
    
    def iniciar_procesamiento(self, tipo):
        """
        🚀 Inicia el procesamiento de texto en un hilo separado
        
        Parámetros:
        - tipo (str): "corregir" para corrección ortográfica o 
                     "mejorar" para mejora profesional del mensaje
        
        Validaciones:
        - Verifica que hay texto para procesar
        - Confirma que la API está disponible
        - Previene múltiples procesamientos simultáneos
        """
        # Obtener texto del área de input
        texto = self.texto_input.get("1.0", "end-1c").strip()
        
        # Validaciones previas
        if not texto:
            messagebox.showwarning("Advertencia", "Ingresa texto para procesar")
            return
        
        if not self.client:
            messagebox.showerror("Error", "No hay conexión con la API")
            return
        
        # Deshabilitar botones durante el procesamiento
        self.btn_corregir.configure(state="disabled")
        self.btn_mejorar.configure(state="disabled")
        
        # Actualizar interfaz según el tipo de procesamiento
        if tipo == "corregir":
            self.btn_corregir.configure(text="⏳ Corrigiendo...")
            self.estado_proceso.configure(text="Corrigiendo ortografía...")
        else:
            self.btn_mejorar.configure(text="⏳ Mejorando...")
            self.estado_proceso.configure(text="Mejorando mensaje...")
        
        # Mostrar progreso inicial
        self.progress_bar.set(0.3)
        
        # Ejecutar procesamiento en hilo separado para no bloquear UI
        threading.Thread(
            target=self._procesar_texto,
            args=(texto, tipo),
            daemon=True
        ).start()
    
    def _procesar_texto(self, texto, tipo):
        """
        🤖 Procesa el texto con IA generando múltiples opciones
        
        Parámetros:
        - texto (str): Texto a procesar
        - tipo (str): Tipo de procesamiento ("corregir" o "mejorar")
        
        Genera dos opciones diferentes usando variantes del prompt
        para dar al usuario múltiples alternativas.
        """
        try:
            # Generar primera opción con variante 1
            self.estado_proceso.configure(text=f"Generando opción 1/2...")
            opcion1 = self._procesar_con_ia(texto, tipo, variante=1)
            self.progress_bar.set(0.6)
            
            # Generar segunda opción con variante 2
            self.estado_proceso.configure(text=f"Generando opción 2/2...")
            opcion2 = self._procesar_con_ia(texto, tipo, variante=2)
            self.progress_bar.set(0.9)
            
            # Determinar título según el tipo
            titulo = "✨ Opciones Corregidas:" if tipo == "corregir" else "🚀 Opciones Mejoradas:"
            
            # Mostrar resultados en el hilo principal de la UI
            self.ventana.after(0, self._mostrar_resultados, [opcion1, opcion2], titulo)
            
        except Exception as e:
            # Manejar errores en el hilo principal
            self.ventana.after(0, self._error_procesamiento, str(e))
    
    def _procesar_con_ia(self, texto, tipo, variante=1):
        """
        🧠 Envía texto a Cerebras AI para procesamiento
        
        Parámetros:
        - texto (str): Texto a procesar
        - tipo (str): "corregir" para ortografía, "mejorar" para profesionalizar
        - variante (int): Variante del prompt (1 o 2) para generar opciones diferentes
        
        Retorna:
        - str: Texto procesado por la IA
        
        Utiliza diferentes prompts optimizados según el tipo y variante
        para obtener los mejores resultados de corrección o mejora.
        """
        
        # ═══════════════════════════════════════════════════════════════════
        # 📝 PROMPTS PARA CORRECCIÓN ORTOGRÁFICA
        # ═══════════════════════════════════════════════════════════════════
        if tipo == "corregir":
            if variante == 1:
                # Prompt conservador - solo ortografía
                prompt = f"""Corrige únicamente los errores de ortografía del siguiente texto en español.
                
                REGLAS ESTRICTAS:
                - Solo corrige ortografía, acentos y puntuación básica
                - NO expliques nada
                - NO agregues comentarios
                - NO cambies palabras o estructura
                - Responde ÚNICAMENTE con el texto corregido
                
                Texto: {texto}"""
            else:
                # Prompt alternativo - corrección RAE
                prompt = f"""Actúa como corrector ortográfico automático. Corrige solo errores de ortografía según la RAE.
                
                IMPORTANTE:
                - Responde SOLO con el texto corregido
                - Sin explicaciones ni comentarios
                - Sin agregar "Versión corregida:" o similares
                - Solo el texto limpio y corregido
                
                {texto}"""
                
        # ═══════════════════════════════════════════════════════════════════
        # 🚀 PROMPTS PARA MEJORA PROFESIONAL
        # ═══════════════════════════════════════════════════════════════════
        else:  # mejorar
            if variante == 1:
                # Prompt para chat profesional
                prompt = f"""Mejora este mensaje para que suene más profesional y claro, manteniendo un tono natural de chat de trabajo.
                
                REGLAS:
                - Habla en tercera persona cuando sea apropiado
                - Sin tutear (no uses "tú", usa "usted" si es necesario)
                - Tono profesional pero natural para chat de trabajo
                - No seas muy extenso, mantén la esencia del mensaje
                - Corrige ortografía si hay errores
                - Responde SOLO con el mensaje mejorado
                
                Mensaje original: {texto}"""
            else:
                # Prompt corporativo más formal
                prompt = f"""Reescribe este mensaje de forma más profesional y clara para un chat de trabajo corporativo.
                
                INSTRUCCIONES:
                - Usa un tono respetuoso sin tutear
                - Mantén la información importante
                - Hazlo conciso y directo
                - Elimina redundancias
                - Responde únicamente con el mensaje mejorado
                
                {texto}"""
        
        # ═══════════════════════════════════════════════════════════════════
        # 🔄 LLAMADA A LA API DE CEREBRAS
        # ═══════════════════════════════════════════════════════════════════
        response = self.client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=self.model,
            temperature=0.1 if tipo == "corregir" else 0.3,  # Menos creatividad para corrección
            max_completion_tokens=len(texto) + 150  # Límite dinámico basado en input
        )
        
        # Extraer resultado de la respuesta
        resultado = response.choices[0].message.content.strip()
        
        # ═══════════════════════════════════════════════════════════════════
        # 🧹 LIMPIEZA DE RESULTADO
        # ═══════════════════════════════════════════════════════════════════
        # Remover prefijos comunes que la IA podría agregar
        prefijos_a_eliminar = [
            "versión corregida:",
            "texto corregido:",
            "mensaje mejorado:",
            "versión mejorada:",
            "corrección:",
            "resultado:",
            "aquí tienes:",
            "a continuación:",
            "claro!"
        ]
        
        # Verificar y remover prefijos
        resultado_lower = resultado.lower()
        for prefijo in prefijos_a_eliminar:
            if resultado_lower.startswith(prefijo):
                resultado = resultado[len(prefijo):].strip()
                break
        
        # Eliminar comillas que envuelvan todo el texto
        if resultado.startswith('"') and resultado.endswith('"'):
            resultado = resultado[1:-1]
        
        return resultado
    
    def _mostrar_resultados(self, resultados, titulo):
        """
        📋 Muestra los resultados procesados en la interfaz
        
        Parámetros:
        - resultados (list): Lista de textos procesados por la IA
        - titulo (str): Título para mostrar sobre los resultados
        
        Crea elementos visuales para cada resultado con botones
        de copia y restaura el estado normal de la interfaz.
        """
        # Limpiar resultados anteriores
        self._limpiar_correcciones()
        
        # Crear título de la sección de resultados
        titulo_label = ctk.CTkLabel(
            self.correcciones_frame,
            text=titulo,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        titulo_label.grid(row=0, column=0, sticky="w", padx=10, pady=(10,5))
        
        # Crear widget para cada resultado
        for i, resultado in enumerate(resultados, 1):
            self._crear_opcion_resultado(i, resultado)
        
        # Restaurar estado normal de botones
        self.btn_corregir.configure(state="normal", text="✨ Corregir")
        self.btn_mejorar.configure(state="normal", text="🚀 Mejorar")
        
        # Actualizar progreso y estado
        self.progress_bar.set(1.0)
        self.estado_proceso.configure(text="✅ Procesamiento completado")
    
    def _crear_opcion_resultado(self, numero, texto):
        """
        🎨 Crea un widget visual para mostrar una opción de resultado
        
        Parámetros:
        - numero (int): Número de la opción (1, 2, etc.)
        - texto (str): Texto del resultado a mostrar
        
        Crea un frame con header, botón de copia y área de texto
        para cada resultado generado por la IA.
        """
        
        # Frame contenedor para esta opción
        opcion_frame = ctk.CTkFrame(self.correcciones_frame)
        opcion_frame.grid(row=numero, column=0, sticky="ew", padx=10, pady=5)
        opcion_frame.grid_columnconfigure(0, weight=1)
        
        # Header con número de opción y botón copiar
        header_opcion = ctk.CTkFrame(opcion_frame)
        header_opcion.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        header_opcion.grid_columnconfigure(0, weight=1)
        
        # Etiqueta con número de opción
        label_numero = ctk.CTkLabel(
            header_opcion,
            text=f"📄 Opción {numero}:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        label_numero.grid(row=0, column=0, sticky="w", padx=10, pady=5)
        
        # Botón para copiar este resultado
        btn_copiar = ctk.CTkButton(
            header_opcion,
            text="📋 Copiar",
            command=lambda t=texto: self._copiar_texto(t),  # Captura texto actual
            width=80,
            height=25,
            font=ctk.CTkFont(size=10),
            fg_color="#4CAF50",  # Verde
            hover_color="#45A049"
        )
        btn_copiar.grid(row=0, column=1, padx=10, pady=5)
        
        # Área de texto para mostrar el resultado (solo lectura)
        texto_widget = ctk.CTkTextbox(
            opcion_frame,
            height=80,
            font=ctk.CTkFont(size=11),
            wrap="word"
        )
        texto_widget.grid(row=1, column=0, sticky="ew", padx=5, pady=(0,5))
        texto_widget.insert("1.0", texto)
        texto_widget.configure(state="disabled")  # Solo lectura
    
    def _copiar_texto(self, texto):
        """
        📋 Copia texto al portapapeles del sistema
        
        Parámetros:
        - texto (str): Texto a copiar al portapapeles
        
        Usa pyperclip para copiar el texto y actualiza el estado
        para informar al usuario que la copia fue exitosa.
        """
        try:
            pyperclip.copy(texto)  # Copiar al portapapeles
            self.estado_proceso.configure(text="📋 Texto copiado al portapapeles")
        except Exception as e:
            # Error al copiar
            messagebox.showerror("Error", f"Error al copiar: {e}")
    
    def _error_procesamiento(self, error):
        """
        ❌ Maneja errores durante el procesamiento de texto
        
        Parámetros:
        - error (str): Mensaje de error a mostrar
        
        Restaura el estado normal de la interfaz y muestra
        el error al usuario tanto en la interfaz como en un diálogo.
        """
        # Restaurar botones a estado normal
        self.btn_corregir.configure(state="normal", text="✨ Corregir")
        self.btn_mejorar.configure(state="normal", text="🚀 Mejorar")
        
        # Reiniciar progreso y mostrar error
        self.progress_bar.set(0)
        self.estado_proceso.configure(text=f"❌ Error: {error}")
        
        # Mostrar diálogo de error
        messagebox.showerror(
            "Error de Procesamiento", 
            f"No se pudo procesar el texto:\n{error}"
        )
    
    def ejecutar(self):
        """
        🎬 Ejecuta el bucle principal de la aplicación
        
        Inicia el mainloop de tkinter que mantiene la aplicación
        corriendo y respondiendo a eventos del usuario.
        """
        self.ventana.mainloop()


def main():
    """
    🚀 Función principal de entrada de la aplicación
    
    Maneja la inicialización de la aplicación y captura errores
    fatales que puedan ocurrir durante el arranque.
    """
    try:
        # Crear e iniciar la aplicación
        app = AppLlama4Ortografia()
        app.ejecutar()
    except Exception as e:
        # Manejar errores fatales de inicialización
        messagebox.showerror(
            "Error Fatal", 
            f"Error al iniciar la aplicación:\n{e}"
        )


# ═══════════════════════════════════════════════════════════════════════════════
# 🎯 PUNTO DE ENTRADA DE LA APLICACIÓN
# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    main()
