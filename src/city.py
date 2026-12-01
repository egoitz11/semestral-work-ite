"""City class with the data of one city"""


class City:
    """A city with its coordinates and temperatures"""

    def __init__(self, name, lat, lon):
        """Save the name and coordinates, the lists start empty"""
        self.name = name
        self.lat = lat
        self.lon = lon
        self.dates = []
        self.temperatures = []  # max temperature of each day
        self.api_prediction = []  # open-meteo forecast
        self.prediction = []  # our model forecast
