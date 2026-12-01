# Tests

## How to run them

```
python test_main.py
```

This runs all the tests of the tests folder with pytest. It does not need internet.

## Testing approach

The program has 3 parts that I can test alone, so there is one test file for each:

- test_city_catalog.py tests the list of cities and the City class.
- test_api_client.py tests how the data from the API is downloaded and joined.
- test_predictor.py tests the model and the accuracy check.

I did not write automatic tests for the window (display.py) because it only shows the results of the other parts. I tested it by hand: I opened the program, chose some cities, pressed the button and checked that the chart appears and that the Back button works.

### Why the tests do not use internet

The real API gives different temperatures every day, so I cannot know the correct answer. The tests would also fail without internet. For this reason, in test_api_client.py I replace requests.get with a fake function (unittest.mock.patch) that returns data that I wrote myself.

### Why the predictor tests use made up temperatures

With real temperatures I do not know which prediction is correct. So I use simple data where the answer is easy to know:

- a temperature that never changes, so the prediction has to be the same value
- a temperature that goes up 0.5 every day, so the model has to continue the line

If the model fails in these easy cases, there is a mistake in the code.

I also test some special cases: missing values, very few days of data, no internet and a server error.

## Sample inputs and outputs

City catalog:

- create_city("Madrid") gives a City with lat 40.4168 and lon -3.7038
- create_city("Atlantis") gives None
- get_city_names() gives a list with "Madrid" and "Tokyo"
- City("Test", 0, 0) has all the lists empty

API client with fake answers:

- archive with Oct 31 = -1 and recent days Nov 1 to 3 = 1, 2, 3 gives temperatures = [-1, 1, 2, 3]
- forecast of the next days 100, 101, 102, 103 gives api_prediction = [100, 101, 102, 103]
- if today is Nov 4, the archive is asked until end_date = "2026-11-03"
- server error 500 gives False
- no internet (ConnectionError) gives False

Predictor:

- 100 days of 15 °C gives [15.0, 15.0, 15.0, 15.0]
- 100 days of 15 °C with two missing values gives [15.0, 15.0, 15.0, 15.0]
- 100 days from 0 to 49.5 going up 0.5 gives about [50.0, 50.5, 51.0, 51.5]
- only 5 days (10, 11, 12, 13, 14) gives [], no prediction
- days 0 to 19 and a table for 2 days ahead gives 14 rows, the first lag_1 is 6 and the first y is 8
- 200 days going up 0.5 and evaluate() gives model error 0 and same as today error 1.25
- 50 days and evaluate() gives None because there is not enough data

There are 17 tests and all of them pass.

## What is not tested

- The window and the chart, only tested by hand.
- The real Open-Meteo API. If it changes its format the program can fail and the tests will still pass.
- How good the predictions are with real weather. This is measured with evaluate(), see the README.
