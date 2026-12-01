# Tests

## How to run them

```bash
python test_main.py
```

This runs all the tests in the `tests/` folder with pytest. Internet is not
needed.

## Testing approach

The program has 3 parts that can be tested alone, so there is one test file
for each one:

| File                    | What it tests                                  |
|-------------------------|------------------------------------------------|
| `test_city_catalog.py`  | The list of cities and the `City` class        |
| `test_api_client.py`    | Downloading and joining the data from the API  |
| `test_predictor.py`     | The prediction model and the accuracy check    |

The window (`display.py`) is not tested automatically. It only shows the
results of the other parts, so I tested it by hand: open the program, choose
some cities, press the button and check that the chart and the error text
appear, and that the Back button works.

### Why the tests don't use internet

The real API gives different temperatures every day, so it is not possible to
know the correct answer. Also the tests would fail without internet. Because
of this, in `test_api_client.py` the function `requests.get` is replaced with
a fake one (`unittest.mock.patch`) that returns data that I wrote myself.

### Why the predictor tests use made up temperatures

With real temperatures we don't know what the "correct" prediction is. So the
tests use simple series where the answer is easy to know:

- a temperature that never changes → the prediction must be the same value
- a temperature that goes up 0.5 °C every day → the model must continue the line

If the model can't do these easy cases, something is wrong in the code.

I also test the limit cases: missing values (`None`), very few days of data,
no internet and a server error.

## Sample inputs and outputs

### City catalog

| Input                        | Expected output                          |
|------------------------------|------------------------------------------|
| `create_city("Madrid")`      | `City` with lat `40.4168`, lon `-3.7038` |
| `create_city("Atlantis")`    | `None`                                   |
| `get_city_names()`           | list that has `"Madrid"` and `"Tokyo"`   |
| `City("Test", 0, 0)`         | all the lists are empty                  |

### API client (fake answers)

| Input                                                         | Expected output                                   |
|---------------------------------------------------------------|---------------------------------------------------|
| archive: Oct 31 = -1; forecast past days: Nov 1-3 = 1, 2, 3   | `temperatures = [-1, 1, 2, 3]`                    |
| forecast next days: 100, 101, 102, 103                        | `api_prediction = [100, 101, 102, 103]`           |
| today is Nov 4                                                | archive is asked until `end_date = "2026-11-03"`  |
| server answers with error 500                                 | `False`                                           |
| no internet (`ConnectionError`)                               | `False`                                           |

### Predictor

| Input (daily temperatures)                  | Expected output                            |
|---------------------------------------------|--------------------------------------------|
| 100 days of 15 °C                           | `[15.0, 15.0, 15.0, 15.0]`                 |
| 100 days of 15 °C with two `None`           | `[15.0, 15.0, 15.0, 15.0]`                 |
| 0, 0.5, 1.0 ... 49.5 (100 days)             | about `[50.0, 50.5, 51.0, 51.5]`           |
| 10, 11, 12, 13, 14 (only 5 days)            | `[]` (no prediction)                       |
| 0, 1, 2 ... 19, table for 2 days ahead      | 14 rows, first `lag_1` = 6, first `y` = 8  |
| 200 days going up 0.5 °C, `evaluate()`      | model error 0, "same as today" error 1.25  |
| 50 days, `evaluate()`                       | `None` (not enough data)                   |

In total there are 17 tests and all of them pass.

## What is not tested

- The window and the chart (tested by hand, see above).
- The real Open-Meteo API. If the API changes its format the program can
  fail, but the tests will still pass.
- How good the predictions are with real weather. This is not a unit test,
  it is measured inside the program with `evaluate()` (see the README).
