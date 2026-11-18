import requests

class WeatherAPIClient:
    def fetch_temperatures(self, city):
        url = f"https://api.open-meteo.com/v1/forecast?latitude={city.lat}&longitude={city.lon}&past_days=30&forecast_days=4&daily=temperature_2m_max&timezone=auto"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                temps = data["daily"]["temperature_2m_max"]

                city.temperatures = [t for t in temps[:30] if t is not None]
                city.api_prediction = [t for t in temps[-3:] if t is not None]
                return True
            return False
        except Exception:
            return False