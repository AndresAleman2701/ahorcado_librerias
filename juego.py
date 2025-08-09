import tkinter as tk
from tkinter import messagebox
from palabras import obtener_palabra_random
from dibujo import dibujar_base, actualizar_dibujo

class Ahorcado:
    def __init__(self, root):
        self.root = root
        self.root.title("Juego del Ahorcado")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        self.frame_inicio = tk.Frame(root)
        self.frame_juego = tk.Frame(root)

        self.crear_menu_inicio()

    def crear_menu_inicio(self):
        """Crea el menú principal."""
        self.frame_juego.destroy()
        self.frame_juego = tk.Frame(self.root)

        self.frame_inicio.destroy()
        self.frame_inicio = tk.Frame(self.root)
        self.frame_inicio.pack(fill="both", expand=True)

        tk.Label(self.frame_inicio, text="Juego del Ahorcado", font=("Arial", 22)).pack(pady=20)

        tk.Label(self.frame_inicio, text="Longitud de palabra:").pack()
        self.entry_longitud = tk.Entry(self.frame_inicio)
        self.entry_longitud.pack()

        tk.Label(self.frame_inicio, text="Número de vidas (máx 10):").pack()
        self.entry_vidas = tk.Entry(self.frame_inicio)
        self.entry_vidas.pack()

        tk.Button(self.frame_inicio, text="Iniciar Juego", command=self.iniciar_juego).pack(pady=20)

    def iniciar_juego(self):
        """Inicia una partida nueva."""
        try:
            longitud = int(self.entry_longitud.get())
            vidas = int(self.entry_vidas.get())

            if vidas < 1 or vidas > 10:
                messagebox.showerror("Error", "Las vidas deben estar entre 1 y 10.")
                return

            self.palabra = obtener_palabra_random(longitud)
            self.vidas_max = vidas
            self.vidas = vidas
            self.letras_adivinadas = set()

            self.frame_inicio.destroy()
            self.frame_inicio = tk.Frame(self.root)

            self.crear_pantalla_juego()

        except ValueError:
            messagebox.showerror("Error", "Ingresa valores numéricos válidos.")

    def crear_pantalla_juego(self):
        """Crea la interfaz de juego."""
        self.frame_juego.destroy()
        self.frame_juego = tk.Frame(self.root)
        self.frame_juego.pack(fill="both", expand=True)

        self.label_vidas = tk.Label(self.frame_juego, text=f"Vidas: {self.vidas}", font=("Arial", 14))
        self.label_vidas.pack(pady=10)

        self.label_palabra = tk.Label(self.frame_juego, text=self.obtener_palabra_mostrada(), font=("Arial", 20))
        self.label_palabra.pack(pady=10)

        tk.Label(self.frame_juego, text="Ingresa una letra:").pack()
        self.entry_letra = tk.Entry(self.frame_juego)
        self.entry_letra.pack()
        tk.Button(self.frame_juego, text="Adivinar", command=self.adivinar_letra).pack(pady=5)

        self.canvas = tk.Canvas(self.frame_juego, width=200, height=250, bg="white")
        self.canvas.pack(pady=20)
        dibujar_base(self.canvas)

    def obtener_palabra_mostrada(self):
        return " ".join([l if l in self.letras_adivinadas else "_" for l in self.palabra])

    def adivinar_letra(self):
        letra = self.entry_letra.get().lower()
        self.entry_letra.delete(0, tk.END)

        if not letra.isalpha() or len(letra) != 1:
            messagebox.showwarning("Advertencia", "Ingresa solo una letra.")
            return

        if letra in self.letras_adivinadas:
            messagebox.showinfo("Info", "Ya adivinaste esa letra.")
            return

        self.letras_adivinadas.add(letra)

        if letra not in self.palabra:
            self.vidas -= 1
            actualizar_dibujo(self.canvas, self.vidas_max, self.vidas)

        self.label_vidas.config(text=f"Vidas: {self.vidas}")
        self.label_palabra.config(text=self.obtener_palabra_mostrada())

        if all(l in self.letras_adivinadas for l in self.palabra):
            self.mostrar_resultado("🎉 ¡Ganaste! La palabra era: " + self.palabra)
        elif self.vidas == 0:
            self.mostrar_resultado("💀 Perdiste. La palabra era: " + self.palabra)

    def mostrar_resultado(self, mensaje):
        for widget in self.frame_juego.winfo_children():
            widget.destroy()

        tk.Label(self.frame_juego, text=mensaje, font=("Arial", 16)).pack(pady=20)
        tk.Button(self.frame_juego, text="Volver al inicio", command=self.crear_menu_inicio).pack(pady=10)
