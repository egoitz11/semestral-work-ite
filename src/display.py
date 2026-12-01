"""Window of the program, made with tkinter, that shows the chart."""

import tkinter as tk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class DisplayWindow:
    """Main window. It has a screen to choose the city and one for the results."""

    def __init__(self, catalog, api, predictor):
        """Create the window and the two screens (selection and results)."""
        self.catalog = catalog
        self.api = api
        self.predictor = predictor
        
        self.root = tk.Tk()
        self.root.title("Weather Predictor Analytics")
        self.root.geometry("850x650")
        self.root.minsize(800, 600)

        self.style = ttk.Style()
        self.style.theme_use('clam')

        self.root.configure(bg="#f4f6f9")
        self.style.configure('TFrame', background="#f4f6f9")
        self.style.configure('TButton', font=('Segoe UI', 10), padding=6)
        self.style.configure('TLabel', background="#f4f6f9", font=('Segoe UI', 10))

        self.frame_selection = ttk.Frame(self.root, padding=40)
        self.frame_selection.pack(expand=True, fill="both")

        ttk.Label(self.frame_selection, text="Select a City for Weather Analysis", font=('Segoe UI', 18, 'bold')).pack(pady=20)

        self.cities = self.catalog.get_city_names()
        self.combo = ttk.Combobox(self.frame_selection, values=self.cities, state="readonly", font=('Segoe UI', 12), width=25)
        self.combo.pack(pady=15)
        if self.cities:
            self.combo.current(0)

        self.btn = ttk.Button(self.frame_selection, text="Run Prediction & Analytics", command=self.on_click)
        self.btn.pack(pady=20)

        self.loading_label = ttk.Label(self.frame_selection, text="", font=('Segoe UI', 10), foreground="#666")
        self.loading_label.pack(pady=10)

        self.frame_results = ttk.Frame(self.root, padding=20)
        
        header_frame = ttk.Frame(self.frame_results)
        header_frame.pack(fill="x", pady=10)

        self.title_label = ttk.Label(header_frame, text="", font=('Segoe UI', 16, 'bold'))
        self.title_label.pack(side="left")

        self.back_btn = ttk.Button(header_frame, text="← Back", command=self.on_back_click)
        self.back_btn.pack(side="right")

        self.fig = Figure(figsize=(7, 4.5), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.frame_results)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, pady=10)

        self.accuracy_label = ttk.Label(self.frame_results, text="", font=('Segoe UI', 10))
        self.accuracy_label.pack(pady=5)

    def on_click(self):
        """Download the data, run the model and draw the chart."""
        selected_name = self.combo.get()
        city = self.catalog.create_city(selected_name)
        
        self.loading_label.config(text="Fetching data and running ML model...")
        self.root.update()

        if self.api.fetch_temperatures(city):
            self.predictor.predict_next_days(city)
            self.accuracy_label.config(text=self.accuracy_text(city))

            past_temps = city.temperatures[-7:]
            api_pred = city.api_prediction
            ml_pred = city.prediction

            self.title_label.config(text=f"Forecast Analysis: {city.name}")
            
            self.ax.clear()
            
            # day 0 is today, the past days are negative
            x_past = list(range(-len(past_temps), 0))
            x_api = [-1] + list(range(len(api_pred)))
            x_ml = [-1] + list(range(len(ml_pred)))

            y_api = [past_temps[-1]] + api_pred
            y_ml = [past_temps[-1]] + ml_pred

            self.ax.plot(x_past, past_temps, marker='o', color='#333333', linewidth=2, label='Past 7 Days')
            self.ax.plot(x_api, y_api, marker='s', linestyle='--', color='#228B22', linewidth=2, label='API Forecast')
            self.ax.plot(x_ml, y_ml, marker='^', linestyle='--', color='#0055aa', linewidth=2, label='ML Forecast')

            self.ax.set_title("Temperature Evolution (°C)", fontsize=12, fontweight='bold', pad=10)
            self.ax.axvline(0, color='#999999', linewidth=1)
            self.ax.set_xlabel("Days (0 = today)", fontsize=10)
            self.ax.set_ylabel("Temperature (°C)", fontsize=10)
            self.ax.grid(True, linestyle=':', alpha=0.6)
            self.ax.legend(loc='best', frameon=True)
            
            self.canvas.draw()

            self.frame_selection.pack_forget()
            self.frame_results.pack(expand=True, fill="both")
        else:
            self.loading_label.config(text="Error fetching data from API.", foreground="red")

    def accuracy_text(self, city):
        """Return the text with the error of the model and the simple guess."""
        errors = self.predictor.evaluate(city)
        if errors is None:
            return "Not enough data to measure the model accuracy."
        return (f"ML model average error on the last 60 days: {errors['model']} °C  "
                f"(guessing 'same as today': {errors['same_as_today']} °C)")

    def on_back_click(self):
        """Go back to the screen to choose a city."""
        self.loading_label.config(text="")
        self.frame_results.pack_forget()
        self.frame_selection.pack(expand=True, fill="both")

    def run(self):
        """Start the window."""
        self.root.mainloop()