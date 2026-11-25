from unittest.mock import MagicMock, patch

from src.api_client import WeatherAPIClient
from src.city import City


def fake_response(temps, status=200):
    """Build an object that looks like a requests.Response."""
    response = MagicMock()
    response.status_code = status
    response.json.return_value = {"daily": {"temperature_2m_max": temps}}
    return response


def test_splits_past_and_forecast():
    # 30 past days (values 0..29) + 4 forecast days (100..103)
    temps = list(range(30)) + [100, 101, 102, 103]
    city = City("Test", 1.0, 2.0)

    with patch("src.api_client.requests.get", return_value=fake_response(temps)):
        ok = WeatherAPIClient().fetch_temperatures(city)

    assert ok is True
    assert city.temperatures == list(range(30))
    assert city.api_prediction == [100, 101, 102, 103]


def test_sends_city_coordinates():
    city = City("Test", 1.5, -2.5)
    with patch("src.api_client.requests.get", return_value=fake_response([1] * 34)) as get:
        WeatherAPIClient().fetch_temperatures(city)

    params = get.call_args.kwargs["params"]
    assert params["latitude"] == 1.5
    assert params["longitude"] == -2.5


def test_returns_false_on_http_error():
    city = City("Test", 0, 0)
    with patch("src.api_client.requests.get", return_value=fake_response([], status=500)):
        assert WeatherAPIClient().fetch_temperatures(city) is False


def test_returns_false_without_internet():
    city = City("Test", 0, 0)
    with patch("src.api_client.requests.get", side_effect=ConnectionError("offline")):
        assert WeatherAPIClient().fetch_temperatures(city) is False
