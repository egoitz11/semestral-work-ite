"""Window of the program with the city list and the chart"""

import tkinter as tk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

BG = "#f4f6f9"
CARD = "#ffffff"
TEXT = "#1f2937"
GREY = "#6b7280"
BLUE = "#2563eb"
GREEN = "#16a34a"
RED = "#dc2626"
FONT = "Segoe UI"


class DisplayWindow:
    """Main window, one screen to choose the city and one for the results"""

    def __init__(self, catalog, api, predictor):
        """Create the window and both screens"""
        self.catalog = catalog
        self.api = api
        self.predictor = predictor

        self.root = tk.Tk()
        self.root.title("Weather Trend Predictor")
        self.root.geometry("850x650")
        self.root.minsize(800, 600)
        self.root.configure(bg=BG)

        self.set_style()
        self.build_selection_screen()
        self.build_results_screen()
        self.frame_selection.pack(expand=True, fill="both")

    def set_style(self):
        """Colors and fonts of the widgets"""
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("Card.TFrame", background=CARD)
        style.configure("TLabel", background=BG, foreground=TEXT, font=(FONT, 10))
        style.configure("Card.TLabel", background=CARD, foreground=TEXT, font=(FONT, 10))
        style.configure("TButton", font=(FONT, 10), padding=6)
        style.configure("Blue.TButton", font=(FONT, 11, "bold"), padding=10,
                        background=BLUE, foreground="white", borderwidth=0)
        style.map("Blue.TButton", background=[("active", "#1d4ed8"), ("disabled", "#93c5fd")])

    def build_selection_screen(self):
        """Screen with the list of cities and the button"""
        self.frame_selection = ttk.Frame(self.root)

        # white box in the middle of the screen
        card = ttk.Frame(self.frame_selection, style="Card.TFrame", padding=40)
        card.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(card, text="Weather Trend Predictor", style="Card.TLabel",
                  font=(FONT, 20, "bold")).pack()
        ttk.Label(card, text="Choose a city to see the temperature of the next days",
                  style="Card.TLabel", foreground=GREY).pack(pady=(5, 25))

        self.combo = ttk.Combobox(card, values=self.catalog.get_city_names(),
                                  state="readonly", font=(FONT, 12), width=25)
        self.combo.pack(pady=10)
        if self.combo["values"]:
            self.combo.current(0)

        self.btn = ttk.Button(card, text="Run Prediction & Analytics",
                              style="Blue.TButton", command=self.on_click)
        self.btn.pack(pady=20, fill="x")

        self.loading_label = ttk.Label(card, text="", style="Card.TLabel", foreground=GREY)
        self.loading_label.pack()

    def build_results_screen(self):
        """Screen with the chart and the accuracy of the model"""
        self.frame_results = ttk.Frame(self.root, padding=20)

        header = ttk.Frame(self.frame_results)
        header.pack(fill="x", pady=(0, 10))

        self.title_label = ttk.Label(header, text="", font=(FONT, 16, "bold"))
        self.title_label.pack(side="left")

        ttk.Button(header, text="← Back", command=self.on_back_click).pack(side="right")

        card = ttk.Frame(self.frame_results, style="Card.TFrame", padding=10)
        card.pack(fill="both", expand=True)

        self.fig = Figure(figsize=(7, 4.5), dpi=100, facecolor=CARD)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=card)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        self.accuracy_label = ttk.Label(self.frame_results, text="", font=(FONT, 11))
        self.accuracy_label.pack(pady=(10, 0))

    def on_click(self):
        """Download the data, run the model and show the chart"""
        city = self.catalog.create_city(self.combo.get())

        self.loading_label.config(text="Fetching data and running ML model...", foreground=GREY)
        self.btn.state(["disabled"])
        self.root.update()

        ok = self.api.fetch_temperatures(city)
        self.btn.state(["!disabled"])

        if not ok:
            self.loading_label.config(text="Error fetching data from API.", foreground=RED)
            return

        self.predictor.predict_next_days(city)
        self.show_accuracy(city)
        self.title_label.config(text=f"Forecast for {city.name}")
        self.draw_chart(city)

        self.frame_selection.pack_forget()
        self.frame_results.pack(expand=True, fill="both")

    def draw_chart(self, city):
        """Draw the last 7 days and both forecasts"""
        past = city.temperatures[-7:]
        api_pred = city.api_prediction
        ml_pred = city.prediction

        # day 0 is today, the forecasts start from the last real day
        x_past = list(range(-len(past), 0))
        x_api = [-1] + list(range(len(api_pred)))
        x_ml = [-1] + list(range(len(ml_pred)))

        ax = self.ax
        ax.clear()
        ax.set_facecolor(CARD)
        ax.plot(x_past, past, marker="o", color=TEXT, linewidth=2, label="Past 7 days")
        ax.plot(x_api, [past[-1]] + api_pred, marker="s", linestyle="--",
                color=GREEN, linewidth=2, label="API forecast")
        ax.plot(x_ml, [past[-1]] + ml_pred, marker="^", linestyle="--",
                color=BLUE, linewidth=2, label="ML forecast")

        ax.axvline(0, color="#d1d5db", linewidth=1)
        ax.set_xticks(range(-len(past), len(api_pred)))
        ax.set_xlabel("Days, 0 is today", color=GREY)
        ax.set_ylabel("Max temperature °C", color=GREY)
        ax.grid(True, axis="y", color="#e5e7eb")
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["left", "bottom"]].set_color("#d1d5db")
        ax.tick_params(colors=GREY)
        ax.legend(loc="best", frameon=False)

        self.fig.tight_layout()
        self.canvas.draw()

    def show_accuracy(self, city):
        """Show the error of the model, green if it beats the simple guess"""
        errors = self.predictor.evaluate(city)
        if errors is None:
            self.accuracy_label.config(text="Not enough data to measure the model accuracy",
                                       foreground=GREY)
            return

        better = errors["model"] < errors["same_as_today"]
        self.accuracy_label.config(
            text=f"ML model average error on the last 60 days: {errors['model']} °C   "
                 f"vs {errors['same_as_today']} °C if we guess the same as today",
            foreground=GREEN if better else RED,
        )

    def on_back_click(self):
        """Go back to the city list"""
        self.loading_label.config(text="")
        self.frame_results.pack_forget()
        self.frame_selection.pack(expand=True, fill="both")

    def run(self):
        """Start the window"""
        self.root.mainloop()
