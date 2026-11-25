import pandas as pd
import pytest

from src.city import City
from src.predictor import FEATURES, TrendPredictor


def make_city(temperatures, start="2025-01-01"):
    city = City("Test", 0, 0)
    dates = pd.date_range(start, periods=len(temperatures))
    city.dates = [d.strftime("%Y-%m-%d") for d in dates]
    city.temperatures = list(temperatures)
    return city


def test_predicts_four_days_by_default():
    city = make_city([10 + (i % 5) for i in range(100)])
    TrendPredictor().predict_next_days(city)
    assert len(city.prediction) == 4


def test_constant_temperature_predicts_same_value():
    city = make_city([15.0] * 100)
    TrendPredictor().predict_next_days(city)
    assert city.prediction == [15.0, 15.0, 15.0, 15.0]


def test_follows_a_linear_trend():
    # +0.5 °C every day: the model should continue the line
    city = make_city([0.5 * i for i in range(100)])  # last value is 49.5
    TrendPredictor().predict_next_days(city)
    assert city.prediction == pytest.approx([50.0, 50.5, 51.0, 51.5], abs=0.1)


def test_missing_values_are_filled():
    temps = [15.0] * 100
    temps[50] = None
    temps[-1] = None
    city = make_city(temps)
    TrendPredictor().predict_next_days(city)
    assert city.prediction == [15.0, 15.0, 15.0, 15.0]


def test_not_enough_data_gives_empty_prediction():
    city = make_city([10, 11, 12, 13, 14])
    TrendPredictor().predict_next_days(city)
    assert city.prediction == []


def test_training_data_has_expected_shape():
    temps = TrendPredictor()._to_series(make_city(range(20)))
    X, y = TrendPredictor().build_training_data(temps, days_ahead=2)

    assert list(X.columns) == FEATURES
    # First 6 rows have no 7-day mean, last 2 rows have no target
    assert len(X) == 20 - 6 - 2
    # Target is the temperature 2 days after lag_1
    assert (y - X["lag_1"]).tolist() == [2.0] * len(y)


def test_evaluate_returns_errors():
    city = make_city([10 + (i % 5) for i in range(200)])
    errors = TrendPredictor().evaluate(city)
    assert set(errors) == {"model", "same_as_today"}
    assert errors["model"] >= 0


def test_evaluate_is_perfect_on_a_linear_trend():
    city = make_city([0.5 * i for i in range(200)])
    errors = TrendPredictor().evaluate(city)
    assert errors["model"] == pytest.approx(0, abs=0.01)
    # "same as today" is wrong by 0.5, 1.0, 1.5 and 2.0 -> average 1.25
    assert errors["same_as_today"] == pytest.approx(1.25)


def test_evaluate_without_enough_data_returns_none():
    city = make_city([10] * 50)
    assert TrendPredictor().evaluate(city) is None
