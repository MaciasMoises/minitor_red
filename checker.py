import socket
import time

def probar_conexion(host="8.8.8.8", port=53, timeout=2, repeticiones=3):
    """
    Realiza varias pruebas de conexión contra un servidor DNS.
    - host: servidor al cual se intentará conectar
    - port: puerto del servicio
    - timeout: tiempo máximo por intento
    - repeticiones: cantidad de intentos
    Retorna una lista con latencias (o None si falló).
    """
    resultados = []

    for _ in range(repeticiones):
        inicio = time.time()  # Marca de tiempo inicial

        try:
            # Configura tiempo máximo
            socket.setdefaulttimeout(timeout)

            # Intenta abrir una conexión TCP
            socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))

            # Calcula latencia en milisegundos
            latencia = (time.time() - inicio) * 1000
            resultados.append(latencia)

        except:
            # Si hubo error (no hay internet, firewall, etc.)
            resultados.append(None)

    return resultados


def evaluar_resultados(resultados):
    """
    Evalúa los resultados de la conexión y clasifica:
    - OK: si todas las pruebas fueron exitosas
    - INestable: si algunas fallaron pero no todas
    - CAIDO: si todas fallaron
    Retorna: (estado, latencia_promedio)
    """
    # Filtra solo los intentos exitosos (latencia distinta de None)
    exitos = [r for r in resultados if r is not None]

    # Caso 1: Todas las pruebas fueron exitosas → Internet activa
    if len(exitos) == len(resultados):
        promedio = sum(exitos) / len(exitos)

        # Si la latencia es baja → OK
        if promedio < 200:
            return "OK", promedio
        else:
            # Si la latencia es muy alta → Inestable
            return "INestable", promedio

    # Caso 2: Algunas pruebas funcionan y otras no → Inestable
    elif len(exitos) >= 1:
        return "INestable", None

    # Caso 3: Todas fallaron → Sin internet
    else:
        return "CAIDO", None
