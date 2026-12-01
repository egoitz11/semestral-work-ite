"""Tests for the prediction model. They use made up temperatures where
the correct answer is easy to know."""

import pandas as pd
import pytest

from src.city import City
from src.predictor import TrendPredictor


def make_city(temperatures):
    """Create a city with one temperature per day starting in 2025-01-01."""
    city = City("Test", 0, 0)
    dates = pd.date_range("2025-01-01", periods=len(temperatures))
    city.dates = [str(d.date()) for d in dates]
    city.temperatures = list(temperatures)
    return city


def test_predicts_four_days():
    """The model gives 4 values (today + 3 days)."""
    city = make_city([10 + (i % 5) for i in range(100)])
    TrendPredictor().predict_next_days(city)
    assert len(city.prediction) == 4


def test_constant_temperature_predicts_same_value():
    """If the temperature never changes, the prediction is the same value."""
    city = make_city([15.0] * 100)
    TrendPredictor().predict_next_days(city)
    assert city.prediction == [15.0, 15.0, 15.0, 15.0]


def test_follows_a_linear_trend():
    """If the temperature goes up 0.5 every day, the model continues it."""
    city = make_city([0.5 * i for i in range(100)])
    TrendPredictor().predict_next_days(city)
    assert city.prediction == pytest.approx([50.0, 50.5, 51.0, 51.5], abs=0.1)


def test_missing_values_are_filled():
    """Empty values (None) are filled and do not break the model."""
    temps = [15.0] * 100
    temps[50] = None
    temps[-1] = None
    city = make_city(temps)
    TrendPredictor().predict_next_days(city)
    assert city.prediction == [15.0, 15.0, 15.0, 15.0]


def test_not_enough_data_gives_empty_prediction():
    """With very few days there is no prediction."""
    city = make_city([10, 11, 12, 13, 14])
    TrendPredictor().predict_next_days(city)
    assert city.prediction == []


def test_make_table():
    """The table has the correct lags and the correct target."""
    predictor = TrendPredictor()
    temps = predictor.get_temperatures(make_city(range(20)))
    X, y = predictor.make_table(temps, 2)

    assert len(X) == 14
    assert X["lag_1"].iloc[0] == 6
    assert y.iloc[0] == 8


def test_evaluate_returns_errors():
    """evaluate returns the error of the model and of the simple guess."""
    city = make_city([10 + (i % 5) for i in range(200)])
    errors = TrendPredictor().evaluate(city)
    assert set(errors) == {"model", "same_as_today"}
    assert errors["model"] >= 0


def test_evaluate_is_perfect_on_a_linear_trend():
    """On a straight line the model error is 0."""
    city = make_city([0.5 * i for i in range(200)])
    errors = TrendPredictor().evaluate(city)
    assert errors["model"] == pytest.approx(0, abs=0.01)
    assert errors["same_as_today"] == pytest.approx(1.25)


def test_evaluate_without_enough_data_returns_none():
    """With less than 100 days evaluate returns None."""
    city = make_city([10] * 50)
    assert TrendPredictor().evaluate(city) is None
