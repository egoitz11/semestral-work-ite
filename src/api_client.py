from datetime import date, timedelta

import requests

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"

PAST_DAYS = 30       # recent days taken from the forecast API
FORECAST_DAYS = 4    # today + 3 more days
HISTORY_DAYS = 730   # about 2 years of history to train the model


class WeatherAPIClient:
    def fetch_temperatures(self, city):
        """Fill the city with past temperatures and the API forecast.

        After a successful call:
          city.dates          -> list of "YYYY-MM-DD" strings, up to yesterday
          city.temperatures   -> daily max temperature for each date (may contain None)
          city.api_prediction -> Open-Meteo forecast for today + 3 days

        Returns True on success, False if anything went wrong.
        """
        try:
            recent = self._get_daily(FORECAST_URL, {
                "latitude": city.lat,
                "longitude": city.lon,
                "past_days": PAST_DAYS,
                "forecast_days": FORECAST_DAYS,
            })

            # The first PAST_DAYS values are the past, then comes today.
            today = date.fromisoformat(recent["time"][PAST_DAYS])
            history = self._get_daily(ARCHIVE_URL, {
                "latitude": city.lat,
                "longitude": city.lon,
                "start_date": (today - timedelta(days=HISTORY_DAYS)).isoformat(),
                "end_date": (today - timedelta(days=1)).isoformat(),
            })
        except Exception:
            return False

        # Join both sources by date. The recent values from the forecast API
        # replace the archive ones (the archive can be a few days behind).
        temps_by_date = dict(zip(history["time"], history["temperature_2m_max"]))
        recent_past = zip(recent["time"][:PAST_DAYS], recent["temperature_2m_max"][:PAST_DAYS])
        for day, temp in recent_past:
            if temp is not None:
                temps_by_date[day] = temp

        city.dates = sorted(temps_by_date)
        city.temperatures = [temps_by_date[day] for day in city.dates]
        city.api_prediction = [t for t in recent["temperature_2m_max"][PAST_DAYS:] if t is not None]
        return True

    def _get_daily(self, url, params):
        """Call one Open-Meteo endpoint and return its "daily" block."""
        params = dict(params, daily="temperature_2m_max", timezone="auto")
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()["daily"]
