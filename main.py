from src.city_catalog import CityCatalog
from src.api_client import WeatherAPIClient
from src.display import DisplayWindow
from src.predictor import TrendPredictor

def main():
    catalog = CityCatalog()
    api = WeatherAPIClient()
    predictor = TrendPredictor()

    app = DisplayWindow(catalog, api, predictor)
    app.run()

if __name__ == "__main__":
    main()