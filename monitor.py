import time
import threading
from checker import probar_conexion, evaluar_resultados
from notificador import notificar
from iconos import generar_icono
import pystray


COLORES = {
    "OK": (0, 200, 0),
    "INestable": (255, 180, 0),
    "CAIDO": (255, 0, 0)
}

tray_icon = None


def abrir_ventana_dispositivos():
    from gui_dispositivos import MonitorDispositivos
    MonitorDispositivos()


def actualizar_icono(estado):
    if tray_icon:
        color = COLORES.get(estado, (128, 128, 128))
        tray_icon.icon = generar_icono(color)


def loop_monitor(intervalo=5):
    global tray_icon
    ultimo_estado = None

    while True:
        resultados = probar_conexion()
        estado, latencia = evaluar_resultados(resultados)

        actualizar_icono(estado)

        if estado != ultimo_estado:
            if estado == "OK":
                notificar(f"Internet activo. Latencia: {latencia:.0f} ms", con_voz=True)
            elif estado == "INestable":
                notificar("Internet INESTABLE. La conexión está fallando.", con_voz=True)
            elif estado == "CAIDO":
                notificar("Internet CAÍDO. No hay conexión.", con_sonido=True, con_voz=True)

            ultimo_estado = estado

        time.sleep(intervalo)


def iniciar_tray():
    global tray_icon

    tray_icon = pystray.Icon(
        "MonitorRed",
        generar_icono((128, 128, 128)),
        "Monitor de Red",
        menu=pystray.Menu(
            pystray.MenuItem(
                "Ver dispositivos",
                lambda icon, _: threading.Thread(target=abrir_ventana_dispositivos, daemon=True).start()
            ),
            pystray.MenuItem("Salir", lambda icon, _: icon.stop())
        )
    )

    tray_icon.run()


if __name__ == "__main__":
    # ---- MONITOR DE RED EN HILO SECUNDARIO ----
    hilo_monitor = threading.Thread(target=loop_monitor, args=(5,), daemon=True)
    hilo_monitor.start()

    # ---- ICONO EN EL HILO PRINCIPAL (OBLIGATORIO) ----
    iniciar_tray()
