from scapy.all import ARP, Ether, srp, conf

# ---- Configurar interfaz correcta ----
conf.iface = "Realtek PCIe GbE Family Controller"

def escanear_red(rango="192.168.100.0/24"):
    paquetes = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=rango)
    resultado = srp(paquetes, timeout=2, verbose=0)[0]

    dispositivos = []
    for enviado, recibido in resultado:
        dispositivos.append({
            "ip": recibido.psrc,
            "mac": recibido.hwsrc
        })

    return dispositivos



print("INTERFACES DETECTADAS:")
print(conf.ifaces)

print("\nESCANEANDO RED...")
print(escanear_red())
