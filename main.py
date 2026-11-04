from src.city_catalog import CityCatalog
from src.api_client import WeatherAPIClient
from src.display import DisplayWindow

def main():
    catalog = CityCatalog()
    api = WeatherAPIClient()

    app = DisplayWindow(catalog, api)
    app.run()

if __name__ == "__main__":
    main()