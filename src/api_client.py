from src.city_catalog import CityCatalog
from src.api_client import WeatherAPIClient

def main():
    print("--- PREDICTOR DEL CLIMA ---")
    catalog = CityCatalog()
    
    ciudades = catalog.get_city_names()
    print("Cities:")
    for i, ciudad in enumerate(ciudades, 1):
        print(f"{i}. {ciudad}")
        
    try:
        opcion = int(input("\nChoose the city number: "))
        if 1 <= opcion <= len(ciudades):
            nombre_elegido = ciudades[opcion - 1]

            mi_ciudad = catalog.get_city(nombre_elegido)
            print(f"\nYou have chosen {mi_ciudad.name} (Lat: {mi_ciudad.lat}, Lon: {mi_ciudad.lon})")
            
            api = WeatherAPIClient()
            exito = api.fetch_temperatures(mi_ciudad)
            
            if exito:
                print(f"Temperaturas históricas (últimos 7 días): {mi_ciudad.temperatures}")
        else:
            print("Invalid option")
    except ValueError:
        print("Select a valid number")

if __name__ == "__main__":
    main()