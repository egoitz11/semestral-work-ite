from src.city import City
from src.predictor import TrendPredictor


def make_city(temperatures):
    city = City("Test", 0, 0)
    city.temperatures = temperatures
    return city


def test_predicts_four_days_by_default():
    city = make_city([10 + (i % 5) for i in range(30)])
    TrendPredictor().predict_next_days(city)
    assert len(city.prediction) == 4


def test_constant_temperature_predicts_same_value():
    city = make_city([15.0] * 30)
    TrendPredictor().predict_next_days(city)
    assert city.prediction == [15.0, 15.0, 15.0, 15.0]


def test_not_enough_data_gives_empty_prediction():
    city = make_city([10, 11, 12])
    TrendPredictor().predict_next_days(city)
    assert city.prediction == []
