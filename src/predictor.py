"""Predicts the temperature of the next days"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


class TrendPredictor:
    """Linear regression model for the temperature"""

    def predict_next_days(self, city, days=4):
        """Predict today and the next 3 days and save them in the city"""
        temps = self.get_temperatures(city)
        city.prediction = []
        if len(temps) < 40:
            return

        for day in range(1, days + 1):
            X, y = self.make_table(temps, day)
            model = LinearRegression().fit(X[:-day], y[:-day])
            prediction = model.predict(X.tail(1))[0]
            city.prediction.append(round(float(prediction), 1))

    def evaluate(self, city, test_days=60, days=4):
        """Return the mean error of the model on the last days"""
        # mean error on the last days compared with just using today
        temps = self.get_temperatures(city)
        if len(temps) < 100:
            return None

        model_errors = []
        today_errors = []
        for day in range(1, days + 1):
            X, y = self.make_table(temps, day)
            X, y = X[:-day], y[:-day]
            model = LinearRegression().fit(X[:-test_days], y[:-test_days])

            X_test, y_test = X[-test_days:], y[-test_days:]
            model_errors += list(abs(model.predict(X_test) - y_test))
            today_errors += list(abs(X_test["lag_1"] - y_test))

        return {
            "model": round(float(np.mean(model_errors)), 2),
            "same_as_today": round(float(np.mean(today_errors)), 2),
        }

    def make_table(self, temps, day):
        """Make the table to train the model"""
        # one row per day, y is the temperature some days later
        angle = 2 * np.pi * (temps.index.day_of_year + day) / 365
        X = pd.DataFrame({
            "lag_1": temps,
            "lag_2": temps.shift(1),
            "lag_3": temps.shift(2),
            "mean_7": temps.rolling(7).mean(),
            "season_sin": np.sin(angle),
            "season_cos": np.cos(angle),
        })
        y = temps.shift(-day)
        return X[6:], y[6:]

    def get_temperatures(self, city):
        """Return the temperatures as a series without empty values"""
        # fill the empty values
        temps = pd.Series(city.temperatures, index=pd.to_datetime(city.dates), dtype=float)
        return temps.interpolate().bfill()
