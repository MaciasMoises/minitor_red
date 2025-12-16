from plyer import notification
import winsound
import time
from voz import hablar   # ← NUEVO, importamos la voz


def sonido_alerta():
    winsound.Beep(750, 500)
    time.sleep(0.1)
    winsound.Beep(600, 400)


def notificar(mensaje, titulo="Monitor de Red", con_sonido=False, con_voz=False):
    """
    Envía una notificación, sonido y voz opcional.
    """
    print(f"[NOTIFICACIÓN] {mensaje}")

    # Reproduce sonido si está activado
    if con_sonido:
        sonido_alerta()

    # Reproduce voz si está activado
    if con_voz:
        hablar(mensaje)

    # Notificación visual
    try:
        notification.notify(
            title=titulo,
            message=mensaje,
            timeout=5
        )
    except:
        pass
