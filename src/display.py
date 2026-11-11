import tkinter as tk
from tkinter import ttk

class DisplayWindow:
    def __init__(self, catalog, api, predictor):
        self.catalog = catalog
        self.api = api
        self.predictor = predictor
        
        self.root = tk.Tk()
        self.root.title("Weather Predictor")
        self.root.geometry("600x450") 

        # Screen 1
        self.frame_selection = tk.Frame(self.root)
        self.frame_selection.pack(expand=True, fill="both", pady=40)

        tk.Label(self.frame_selection, text="Select a city to predict:", font=("Arial", 14)).pack(pady=10)

        self.cities = self.catalog.get_city_names()
        self.combo = ttk.Combobox(self.frame_selection, values=self.cities, state="readonly", font=("Arial", 12))
        self.combo.pack(pady=10)
        if self.cities:
            self.combo.current(0)

        self.btn = tk.Button(self.frame_selection, text="🔍 Predict Weather", font=("Arial", 12), command=self.on_click)
        self.btn.pack(pady=20)

        self.loading_label = tk.Label(self.frame_selection, text="", font=("Arial", 10), fg="gray")
        self.loading_label.pack()

        # Screen 2
        self.frame_results = tk.Frame(self.root)

        self.title_label = tk.Label(self.frame_results, text="", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=15)

        self.past_label = tk.Label(self.frame_results, text="", font=("Arial", 12))
        self.past_label.pack(pady=10)
        
        # Compare
        self.api_future_label = tk.Label(self.frame_results, text="", font=("Arial", 12, "bold"), fg="#228B22") # Verde
        self.api_future_label.pack(pady=5)

        self.ml_future_label = tk.Label(self.frame_results, text="", font=("Arial", 12, "bold"), fg="#0055aa") # Azul
        self.ml_future_label.pack(pady=5)

        self.back_btn = tk.Button(self.frame_results, text="⬅ Go Back", font=("Arial", 10), command=self.on_back_click)
        self.back_btn.pack(pady=25)

    def on_click(self):
        selected_name = self.combo.get()
        city = self.catalog.create_city(selected_name)
        
        self.loading_label.config(text="Loading...")
        self.root.update()

        if self.api.fetch_temperatures(city):
            self.predictor.predict_next_days(city)

            past_str = "  |  ".join(f"{t}°C" for t in city.temperatures)
            api_str = "  |  ".join(f"{t}°C" for t in getattr(city, 'api_prediction', []))
            ml_str = "  |  ".join(f"{t}°C" for t in city.prediction)

            self.title_label.config(text=f"Weather Forecast: {city.name}")
            self.past_label.config(text=f"Past 7 days:\n{past_str}")
            self.api_future_label.config(text=f"Official Forecast (Next 3 days):\n{api_str}")
            self.ml_future_label.config(text=f"Machine Learning Forecast (Next 3 days):\n{ml_str}")

            self.frame_selection.pack_forget()
            self.frame_results.pack(expand=True, fill="both", pady=20)
        else:
            self.loading_label.config(text="Error fetching data from API.", fg="red")

    def on_back_click(self):
        self.loading_label.config(text="")
        self.frame_results.pack_forget()
        self.frame_selection.pack(expand=True, fill="both", pady=40)

    def run(self):
        self.root.mainloop()