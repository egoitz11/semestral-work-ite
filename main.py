"""Start the Weather Trend Predictor.

Usage:
    python main.py
"""

from src.city_catalog import CityCatalog
from src.api_client import WeatherAPIClient
from src.display import DisplayWindow
from src.predictor import TrendPredictor

def main():
    """Create the objects and open the window."""
    catalog = CityCatalog()
    api = WeatherAPIClient()
    predictor = TrendPredictor()

    app = DisplayWindow(catalog, api, predictor)
    app.run()

if __name__ == "__main__":
    main()