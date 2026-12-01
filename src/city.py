"""City class that keeps the data of one city."""

class City:
    """A city with its position and its temperatures."""

    def __init__(self, name, lat, lon):
        """Save the name and coordinates, the lists start empty."""
        self.name = name
        self.lat = lat
        self.lon = lon
        self.dates = []           # dates of the past days "YYYY-MM-DD"
        self.temperatures = []    # max temperature of each past day
        self.api_prediction = []  # forecast of Open-Meteo
        self.prediction = []      # forecast of our model
