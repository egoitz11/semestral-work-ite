# Weather Trend Predictor

A desktop program that shows how the temperature of a city will change in the next days.

## What it does

You choose a city and the program shows a chart with three lines:

- The last 7 days, the real maximum temperature of each day.
- The forecast of Open-Meteo, a free weather service.
- The forecast of our own model, made only with the temperatures of the last 2 years.

Both forecasts are for today and the next 3 days, so you can compare them.

## Who it is for

Anyone who wants a quick look at the temperature trend of a city, for example to plan a trip or an event. You do not need any technical knowledge.

There are 21 cities, for example Madrid, Paris, London, Prague, Tokyo and Mexico City.

## Installation

You need Python 3.10 or newer.

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On Linux or macOS use source .venv/bin/activate instead of the second line.

## How to use it

1. Run the program with python main.py
2. Choose a city from the list.
3. Press the button Run Prediction & Analytics.
4. Look at the chart. Day 0 is today and the negative days are the past.
5. Press Back to choose another city.

Input: the name of a city from the list. The user does not write anything.

Output: a chart with three lines, the temperature in °C of each day.

If there is no internet or the API fails, the program shows the message "Error fetching data from API." in red and no chart.

## How it works

1. The user chooses a city and presses the button.
2. The program downloads the maximum temperatures from Open-Meteo, the last 2 years and the forecast of the next days.
3. Our model predicts today and the next 3 days from the past temperatures.
4. The program shows the chart.

![Program flow](docs/diagrams/program_flow.png)

The code has 5 classes and each one has one job.

![Classes](docs/diagrams/class_diagram.png)

## How accurate is it

To measure it, the function evaluate() in predictor.py makes the model predict the last 60 days, which already happened, and compares its answers with the real temperatures. The window does not show this result.

We also measure a very simple guess, that the temperature will be the same as today. A useful model has to be better than this guess.

Average error per day in the 21 cities in November 2026:

- Our model: 2.2 °C
- Same as today guess: 2.5 °C

Our model is better than the simple guess in all 21 cities, with an error about 14% lower on average.

## Limitations

- The model only uses past temperatures, so it cannot see a storm or a cold front coming.
- The forecast of Open-Meteo uses more data like wind and pressure, so it is usually more accurate. For important things use that one.
- You need internet.

## Tests

To run all the tests (no internet needed):

```
python test_main.py
```

The tests are explained in [docs/tests.md](docs/tests.md).

## Project structure

```
main.py               starts the program
src/
  city.py             data of a city
  city_catalog.py     list of cities
  api_client.py       downloads the data from Open-Meteo
  predictor.py        prediction model and accuracy
  display.py          window and chart
tests/                tests
test_main.py          runs all the tests
docs/
  tests.md            explanation of the tests
  diagrams/           flow and class diagrams
```

## Data source

All the data comes from [Open-Meteo](https://open-meteo.com/). It is free and it does not need an account.

## License

MIT license, see [LICENSE](LICENSE).
