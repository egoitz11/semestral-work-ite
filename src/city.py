class City:
    def __init__(self, name, lat, lon):
        self.name = name
        self.lat = lat
        self.lon = lon
        self.temperatures = []    # past daily max temperatures (oldest first)
        self.api_prediction = []  # Open-Meteo forecast for the next days
        self.prediction = []      # our own model's forecast for the next days
