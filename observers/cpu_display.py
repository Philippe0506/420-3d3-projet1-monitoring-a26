import tkinter as tk
from observers.observer import Observateur

class AffichageCPU(Observateur):

    def __init__(self, fenetre_parent: tk.Frame):
        self.frame_cpu = tk.LabelFrame(fenetre_parent, text="CPU", padx=10, pady=10)
        self.frame_cpu.pack(fill=tk.X, padx=10, pady=5)
        self.label_cpu = tk.Label(self.frame_cpu, text="0%", font=("Arial", 24, "bold"))
        self.label_cpu.pack()
        self.canvas_cpu = tk.Canvas(self.frame_cpu, width=300, height=20, bg="white")
        self.canvas_cpu.pack()

    def actualiser(self, sujet) -> None:
        donnees = sujet.get_donnees()
        valeur_cpu = donnees["cpu"]
        self.label_cpu.config(text=f"{valeur_cpu:.1f}%")
        self._dessiner_barre(valeur_cpu)


    def _dessiner_barre(self, valeur_cpu: float) -> None:
        self.canvas_cpu.delete("all")
        largeur_cpu = int(300 * valeur_cpu / 100)
        if valeur_cpu < 50:
            couleur_cpu = "green"
        elif valeur_cpu < 80:
            couleur_cpu = "orange"
        else:
            couleur_cpu = "red"
        self.canvas_cpu.create_rectangle(0, 0, largeur_cpu, 20, fill=couleur_cpu, outline="")