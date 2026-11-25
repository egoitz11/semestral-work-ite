# semestral-work-ite

A desktop tool that forecasts the daily maximum temperature of a city for
today and the next 3 days.

It downloads two years of temperature history from the free
[Open-Meteo](https://open-meteo.com/) API, trains a simple linear regression
model and draws a chart that compares:

- the last 7 days of real temperatures,
- the forecast from the Open-Meteo API,
- the forecast from our own model (ML Forecast).

The window also shows how accurate the model was on the last 60 days.

## Requirements

- Python 3.10 or newer
- Internet connection (to call the Open-Meteo API)

## Installation

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

1. Choose a city from the list.
2. Click **Run Prediction & Analytics**.
3. The chart shows the past week and both forecasts. Click **← Back** to choose another city.

## Running the tests

```bash
python -m pytest
```

The tests do not need internet: the API calls are replaced by fake
responses (`unittest.mock`).

## Project structure

```
main.py               Entry point: creates the objects and opens the window
src/
  city.py             City: name, coordinates and its temperature data
  city_catalog.py     List of available cities and their coordinates
  api_client.py       Downloads data from the Open-Meteo API
  predictor.py        Linear regression model and its evaluation
  display.py          Tkinter window with the matplotlib chart
tests/                Unit tests (pytest)
docs/                 Extra documentation
```

## Documentation

- [docs/architecture.md](docs/architecture.md) – how the classes work together
- [docs/model.md](docs/model.md) – how the prediction model works and how accurate it is
