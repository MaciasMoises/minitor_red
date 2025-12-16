import tkinter as tk
from tkinter import ttk
from network_scanner import escanear_red
from bandwidth_monitor import consumo

class MonitorDispositivos:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Dispositivos en la Red")
        self.root.geometry("650x400")

        self.tree = ttk.Treeview(
            self.root,
            columns=("total", "ip", "mac", "trafico"),
            show="headings"
        )
        self.tree.heading("total", text="IP")
        self.tree.heading("ip", text="IP")
        self.tree.heading("mac", text="MAC")
        self.tree.heading("trafico", text="Consumo (KB)")

        self.tree.pack(expand=True, fill="both")

        self.actualizar()

        self.root.mainloop()

    def actualizar(self):
        self.tree.delete(*self.tree.get_children())

        dispositivos = escanear_red()

        for d in dispositivos:
            trafico_kb = consumo.get(d["ip"], 0) / 1024

            self.tree.insert(
                "", "end",
                values=(d["ip"], d["mac"], f"{trafico_kb:.1f}")
            )

        self.root.after(2000, self.actualizar)
