# Architecture

The program is split into small classes, each with one job.

```
            main.py
               |
               v
        DisplayWindow  (src/display.py)
         |      |      \
         v      v       v
 CityCatalog  WeatherAPIClient  TrendPredictor
         \      |       /
          v     v      v
             City  (src/city.py)
```

## Classes

### `City` (`src/city.py`)

Stores the data of one city. It does not contain logic.

| Attribute        | Meaning                                                   |
|------------------|-----------------------------------------------------------|
| `name`           | City name                                                 |
| `lat`, `lon`     | Coordinates                                               |
| `dates`          | `"YYYY-MM-DD"` of each past day, oldest first, up to yesterday |
| `temperatures`   | Daily max temperature (°C) for each date (can contain `None`) |
| `api_prediction` | Open-Meteo forecast for today + 3 days                    |
| `prediction`     | Our model's forecast for today + 3 days                   |

### `CityCatalog` (`src/city_catalog.py`)

Keeps a dictionary `name -> (lat, lon)`.

- `get_city_names()` – list of names for the drop-down menu.
- `create_city(name)` – returns a new `City`, or `None` if the name is unknown.

To add a city, add a line to `available_cities`.

### `WeatherAPIClient` (`src/api_client.py`)

`fetch_temperatures(city)` makes two requests:

1. **Forecast API** (`api.open-meteo.com/v1/forecast`): the last 30 days,
   today and the next 3 days. The first 30 values are the past, the last 4
   are the API forecast.
2. **Archive API** (`archive-api.open-meteo.com/v1/archive`): about two years
   of history (730 days) ending yesterday.

Both lists are joined by date. If a day appears in both, the value from the
forecast API is used, because the archive can be a few days behind.

It returns `True` on success and `False` if there is any error (no internet,
HTTP error, ...).

### `TrendPredictor` (`src/predictor.py`)

- `predict_next_days(city)` – trains the model and fills `city.prediction`.
- `evaluate(city)` – measures the error of the model on the last 60 days.

See [model.md](model.md) for the details.

### `DisplayWindow` (`src/display.py`)

Tkinter window with two screens:

1. **Selection**: drop-down list of cities and a button.
2. **Results**: matplotlib chart and the accuracy text.

When the button is pressed (`on_click`) it calls, in order:
`CityCatalog.create_city` → `WeatherAPIClient.fetch_temperatures` →
`TrendPredictor.predict_next_days` → `TrendPredictor.evaluate` → draws the chart.

On the chart, day `0` is today, negative numbers are past days.
