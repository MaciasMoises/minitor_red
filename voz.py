import pyttsx3

# Inicializa el motor de voz
engine = pyttsx3.init()

# Configuración opcional
engine.setProperty('rate', 175)   # Velocidad de la voz
engine.setProperty('volume', 1.0) # Volumen al máximo

def hablar(texto):
    """
    Reproduce voz para el mensaje recibido.
    """
    try:
        engine.say(texto)
        engine.runAndWait()
    except Exception as e:
        print(f"[ERROR VOZ] {e}")
