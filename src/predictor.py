import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

FEATURES = ["lag_1", "lag_2", "lag_3", "mean_7", "season_sin", "season_cos"]
MIN_TRAINING_ROWS = 30


class TrendPredictor:
    """Predicts the daily max temperature with a linear regression.

    For every day we look at:
      - lag_1, lag_2, lag_3: temperature of that day and the 2 days before
      - mean_7: average temperature of the last 7 days
      - season_sin, season_cos: the time of year of the day we want to
        predict, written as a point on a circle so that Dec 31 and Jan 1
        are close to each other.

    We train one model per day ahead: one for "tomorrow", one for
    "in 2 days", and so on.
    """

    def predict_next_days(self, city, days_to_predict=4):
        temps = self._to_series(city)
        predictions = []

        for days_ahead in range(1, days_to_predict + 1):
            X, y = self.build_training_data(temps, days_ahead)
            if len(X) < MIN_TRAINING_ROWS:
                city.prediction = []
                return

            model = LinearRegression()
            model.fit(X, y)

            # Features of the last known day -> prediction `days_ahead` later
            last_row = self.build_features(temps, days_ahead).iloc[[-1]]
            predictions.append(round(float(model.predict(last_row)[0]), 1))

        city.prediction = predictions

    def evaluate(self, city, test_days=60, days_to_predict=4):
        """Check how good the model is on data it has not seen.

        The model is trained without the last `test_days` days and then
        asked to predict them. Returns the mean absolute error in °C of
        the model and of a naive guess ("same temperature as today"),
        or None if there is not enough data.
        """
        temps = self._to_series(city)
        model_errors = []
        naive_errors = []

        for days_ahead in range(1, days_to_predict + 1):
            X, y = self.build_training_data(temps, days_ahead)
            if len(X) < MIN_TRAINING_ROWS + test_days:
                return None

            X_train, y_train = X[:-test_days], y[:-test_days]
            X_test, y_test = X[-test_days:], y[-test_days:]

            model = LinearRegression()
            model.fit(X_train, y_train)

            model_errors.extend(abs(model.predict(X_test) - y_test))
            naive_errors.extend(abs(X_test["lag_1"] - y_test))

        return {
            "model": round(float(np.mean(model_errors)), 2),
            "same_as_today": round(float(np.mean(naive_errors)), 2),
        }

    def build_features(self, temps, days_ahead):
        """One row per day with the values known on that day."""
        target_dates = temps.index + pd.Timedelta(days=days_ahead)
        angle = 2 * np.pi * target_dates.day_of_year / 365.25

        return pd.DataFrame({
            "lag_1": temps,
            "lag_2": temps.shift(1),
            "lag_3": temps.shift(2),
            "mean_7": temps.rolling(7).mean(),
            "season_sin": np.sin(angle),
            "season_cos": np.cos(angle),
        }, index=temps.index)

    def build_training_data(self, temps, days_ahead):
        """Features (X) and the temperature `days_ahead` later (y)."""
        X = self.build_features(temps, days_ahead)
        y = temps.shift(-days_ahead)

        complete = X.notna().all(axis=1) & y.notna()
        return X[complete], y[complete]

    def _to_series(self, city):
        """City data as a pandas Series indexed by date, with gaps filled."""
        temps = pd.Series(city.temperatures, index=pd.to_datetime(city.dates), dtype=float)
        # Fill missing days (None) using the values around them
        return temps.interpolate().bfill()
