from src.city_catalog import CityCatalog
from src.api_client import WeatherAPIClient

def main():
    catalog = CityCatalog()
    cities = catalog.get_city_names()

    for i, city in enumerate(cities, 1):
        print(f"{i}. {city}")

    try:
        index = int(input("\nSelect a city number: ")) - 1
        if 0 <= index < len(cities):
            selected_name = cities[index]
            city = catalog.create_city(selected_name)

            api = WeatherAPIClient()
            api.fetch_temperatures(city)

            print(f"\nCity: {city.name}")
            print(f"Past temperatures: {city.temperatures}")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid number.")

if __name__ == "__main__":
    main()