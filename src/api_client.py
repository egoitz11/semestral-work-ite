import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
PAST_DAYS = 30
FORECAST_DAYS = 4  # today + 3 more days


class WeatherAPIClient:
    def fetch_temperatures(self, city):
        """Download the last 30 days and the API forecast for the next 4 days.

        The API returns PAST_DAYS values (up to yesterday) followed by
        FORECAST_DAYS values (today, tomorrow, ...).
        """
        params = {
            "latitude": city.lat,
            "longitude": city.lon,
            "past_days": PAST_DAYS,
            "forecast_days": FORECAST_DAYS,
            "daily": "temperature_2m_max",
            "timezone": "auto",
        }
        try:
            response = requests.get(FORECAST_URL, params=params, timeout=10)
            if response.status_code != 200:
                return False
            temps = response.json()["daily"]["temperature_2m_max"]
        except Exception:
            return False

        past = temps[:PAST_DAYS]
        future = temps[PAST_DAYS:]
        city.temperatures = [t for t in past if t is not None]
        city.api_prediction = [t for t in future if t is not None]
        return True
