"""List of the cities that the user can choose."""

from src.city import City

class CityCatalog:
    """Keeps the cities and their coordinates."""

    def __init__(self):
        """Fill the dictionary with the cities (name: (lat, lon))."""
        self.available_cities ={
            "Madrid": (40.4168, -3.7038),
            "Paris": (48.8566, 2.3522),
            "Berlin": (52.5200, 13.4050),
            "Rome": (41.9028, 12.4964),
            "London": (51.5074, -0.1278),
            "Prague": (50.0755, 14.4378),
            "Vienna": (48.2082, 16.3738),
            "Amsterdam": (52.3676, 4.9041),
            "Brussels": (50.8503, 4.3517),
            "Lisbon": (38.7223, -9.1393),
            "Warsaw": (52.2297, 21.0122),
            "Athens": (37.9838, 23.7275),
            "Dublin": (53.3498, -6.2603),
            "Stockholm": (59.3293, 18.0686),
            "Tokyo": (35.6762, 139.6503),
            "Beijing": (39.9042, 116.4074),
            "Washington D.C.": (38.9072, -77.0369),
            "Mexico City": (19.4326, -99.1332),
            "Buenos Aires": (-34.6037, -58.3816),
            "Cairo": (30.0444, 31.2357),
            "Canberra": (-35.2809, 149.1300)
        }

    def get_city_names(self):
        """Return a list with the names of the cities."""
        return list(self.available_cities.keys())

    def create_city(self, name):
        """Return a City object, or None if the city is not in the list."""
        if name in self.available_cities:
            lat, lon = self.available_cities[name]
            return City(name, lat, lon)
        return None