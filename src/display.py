import tkinter as tk
from tkinter import ttk

class DisplayWindow:
    def __init__(self, catalog, api):
        self.catalog = catalog
        self.api = api
        
        # Crear la ventana principal
        self.root = tk.Tk()
        self.root.title("Weather Predictor")
        self.root.geometry("800x350") # Tamaño de la ventana

        # Título
        tk.Label(self.root, text="Select a city:", font=("Arial", 12)).pack(pady=10)

        # Menú desplegable
        self.cities = self.catalog.get_city_names()
        self.combo = ttk.Combobox(self.root, values=self.cities, state="readonly")
        self.combo.pack(pady=5)
        if self.cities:
            self.combo.current(0) # Selecciona la primera por defecto

        # Botón
        self.btn = tk.Button(self.root, text="Get Temperatures", command=self.on_click)
        self.btn.pack(pady=15)

        # Etiqueta para mostrar los resultados
        self.result_label = tk.Label(self.root, text="", font=("Arial", 10))
        self.result_label.pack(pady=10)

    def on_click(self):
        selected_name = self.combo.get()
        city = self.catalog.create_city(selected_name)
        
        self.result_label.config(text="Loading...")
        self.root.update()

        # Descarga los datos
        if self.api.fetch_temperatures(city):
            self.result_label.config(text=f"City: {city.name}\n\nPast 7 days: {city.temperatures}")
        else:
            self.result_label.config(text="Error fetching data.")

    def run(self):
        self.root.mainloop() # Mantiene la ventana abierta