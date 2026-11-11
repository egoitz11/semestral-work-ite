import requests

class WeatherAPIClient:
    def fetch_temperatures(self, city):
        url = f"https://api.open-meteo.com/v1/forecast?latitude={city.lat}&longitude={city.lon}&past_days=7&forecast_days=0&daily=temperature_2m_max&timezone=auto"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                temps = data["daily"]["temperature_2m_max"]
                city.temperatures = [t for t in temps if t is not None]
                return True
            return False
        except Exception:
            return False