from src.city_catalog import CityCatalog
from src.api_client import WeatherAPIClient
from src.predictor import TrendPredictor

def main():
    print("--- PREDICTOR DEL CLIMA ---")
    catalog = CityCatalog()
    
    ciudades = catalog.get_city_names()
    print("Ciudades disponibles:")
    for i, ciudad in enumerate(ciudades, 1):
        print(f"{i}. {ciudad}")

if __name__ == "__main__":
    main()