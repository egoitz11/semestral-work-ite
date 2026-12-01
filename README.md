# Weather Trend Predictor

A simple desktop application that shows where the temperature of a city is
heading over the next few days.

## What it does

You choose a city and the application shows one chart with:

- **The last 7 days**: the real maximum temperature of each day.
- **Professional forecast**: the forecast published by Open-Meteo, a free
  weather service.
- **Our forecast**: a prediction made by our own model, using only the
  temperatures of the past two years.

Both forecasts cover **today and the next 3 days**, so they can be compared
side by side.

Below the chart, the application also shows **how accurate our model has been
recently**, so the user knows how much to trust it.

## Who it is for

Anyone who needs a quick view of the temperature trend in a city, for
example to plan events, deliveries, stock of seasonal products or travel.
No technical knowledge is needed: choose a city and press one button.

21 cities are available, including Madrid, Paris, London, Berlin, Prague,
Tokyo, Washington D.C., Mexico City, Buenos Aires and Canberra.

## How to use it

1. Open the application.
2. Choose a city from the list.
3. Press **Run Prediction & Analytics**.
4. Read the chart. Day **0** is today; negative days are the past.
5. Press **← Back** to choose another city.

### Input and output

- **Input:** the name of a city, chosen from the list. The user doesn't write
  anything else. The program downloads the temperatures by itself.
- **Output:** a chart with three lines (temperature in °C for each day) and a
  text with the average error of our model in the last 60 days. The text is
  green if our model is better than guessing the same as today, red if not.
- If there is no internet or the API fails, the message *"Error fetching data
  from API."* appears in red and no chart is shown.

## How accurate is it?

We measure the accuracy by asking the model to "predict" the last 60 days,
which have already happened, and comparing its answers with the real values.

As a reference, we also measure the simplest possible guess: *"the
temperature will be the same as today"*. A useful model must do better than
that guess.

Results for the 21 cities (November 2026), average error per day:

| Method                  | Average error |
|-------------------------|---------------|
| Our model               | **2.2 °C**    |
| "Same as today" guess   | 2.5 °C        |

Our model is better than the simple guess in all 21 cities, with an error
about 14% lower on average.

### Limitations

- Our model only looks at past temperatures. It cannot see a cold front or a
  storm coming, so sudden changes are missed.
- The professional forecast uses much more information (wind, pressure,
  clouds...) and is usually more accurate. **For important decisions, rely on
  the professional forecast**; use our model to see the general trend and as
  a second opinion.
- An internet connection is needed.

## Data source

All data comes from [Open-Meteo](https://open-meteo.com/), a free and open
weather service. No account or payment is needed.

---

## For the technical team

**Requirements:** Python 3.10 or newer.

**Install:**

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux / macOS
pip install -r requirements.txt
```

**Run the application:**

```bash
python main.py
```

**Run the tests** (no internet needed):

```bash
python test_main.py
```

The testing approach and the test inputs and outputs are explained in
[docs/tests.md](docs/tests.md).

**Project structure:**

```
main.py               Starts the application
src/
  city.py             City data
  city_catalog.py     List of available cities
  api_client.py       Downloads data from Open-Meteo
  predictor.py        Prediction model (linear regression) and accuracy check
  display.py          Window and chart
tests/                Automatic tests
test_main.py          Runs all the tests
docs/                 Tests explanation
```

## License

This project uses the MIT license, see [LICENSE](LICENSE).
