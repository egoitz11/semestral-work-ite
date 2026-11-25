# Prediction model

## Goal

Predict the **daily maximum temperature** for today and the next 3 days,
using only past temperatures of the city.

## Data

About two years (730 days) of daily maximum temperatures, ending yesterday.
Missing days (`None`) are filled with linear interpolation (the average of
the days around them).

## Features

For each day we build a row with 6 numbers (the *features*):

| Feature      | Meaning                                         |
|--------------|-------------------------------------------------|
| `lag_1`      | Temperature of that day                         |
| `lag_2`      | Temperature 1 day before                        |
| `lag_3`      | Temperature 2 days before                       |
| `mean_7`     | Average temperature of the last 7 days          |
| `season_sin` | Time of year of the target day (sine)           |
| `season_cos` | Time of year of the target day (cosine)         |

**Why sine and cosine?** The day of the year goes from 1 to 365, so
31 December (365) and 1 January (1) look very far apart even though the
weather is similar. Putting the day on a circle fixes that:

```
angle = 2 * pi * day_of_year / 365.25
season_sin = sin(angle)
season_cos = cos(angle)
```

With these two numbers the model can learn that summer is warmer than winter.

## Model

We use `LinearRegression` from scikit-learn. The prediction is a weighted sum:

```
temperature = w1*lag_1 + w2*lag_2 + w3*lag_3 + w4*mean_7 + w5*season_sin + w6*season_cos + b
```

The weights `w1..w6` and `b` are learned from the history.

We train **one model for each day ahead**:

- model 1 learns "temperature 1 day later" (today),
- model 2 learns "temperature 2 days later" (tomorrow),
- ... up to 4 days.

All of them use the features of yesterday, the last day we know.

## Evaluation

`TrendPredictor.evaluate()` checks the model on data it has not seen:

1. Remove the last 60 days from the training data.
2. Train the model with the rest.
3. Predict those 60 days and compare with the real values.
4. Compute the **mean absolute error (MAE)**: the average of
   `|prediction - real value|`, in °C.

The result is compared with a very simple guess, *"the temperature will be
the same as today"*. A useful model must be better than this guess.

## Results

Mean absolute error over the 4 forecast days, measured on the last 60 days
(November 2026):

| City      | Our model | "Same as today" |
|-----------|-----------|-----------------|
| Madrid    | 2.24 °C   | 2.73 °C         |
| Prague    | 2.44 °C   | 2.80 °C         |
| Tokyo     | 2.70 °C   | 3.25 °C         |
| Stockholm | 1.67 °C   | 1.99 °C         |
| Canberra  | 2.21 °C   | 3.24 °C         |

### Comparison with the previous model

The first version used a `RandomForestRegressor` trained on only 30 days,
predicting one day at a time and feeding each prediction back as input.
In a backtest on 5 cities (August–November 2026) its error was **2.71 °C**,
worse than "same as today". The current model reached **2.41 °C** on the
same test.

Reasons for the improvement:

- **More data**: 2 years instead of 30 days (~730 rows instead of ~23).
- **Season features**: the model knows if temperatures should go up or down.
- **Linear regression** can follow a trend; a random forest can only repeat
  values it has already seen.
- **One model per day ahead**: errors are not fed back into the next prediction.

## Limitations

- Only past temperatures are used. The Open-Meteo forecast uses physical
  weather models (wind, pressure, clouds...), so it is usually more accurate.
- Sudden changes (a cold front) cannot be predicted from temperature alone.
