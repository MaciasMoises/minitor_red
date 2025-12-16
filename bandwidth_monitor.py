from scapy.all import sniff

consumo = {}  # ip -> bytes acumulados

def procesar_paquete(pkt):
    if pkt.haslayer("IP"):
        ip = pkt["IP"].src
        tam = len(pkt)

        if ip not in consumo:
            consumo[ip] = 0
        consumo[ip] += tam

def iniciar_sniffer(interface="Wi-Fi"):
    sniff(iface=interface, prn=procesar_paquete, store=False)
