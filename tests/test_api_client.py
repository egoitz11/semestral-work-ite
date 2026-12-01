"""Tests for the API client. The internet is not used, requests.get is replaced
with fake answers."""

from unittest.mock import MagicMock, patch

from src.api_client import ARCHIVE_URL, FORECAST_URL, WeatherAPIClient
from src.city import City


def fake_response(times, temps, status=200):
    """Build an object that looks like a requests.Response."""
    response = MagicMock()
    response.status_code = status
    if status != 200:
        response.raise_for_status.side_effect = Exception(f"HTTP {status}")
    response.json.return_value = {"daily": {"time": times, "temperature_2m_max": temps}}
    return response


def days(first_day, count):
    """List of `count` dates in November 2026 starting at `first_day`."""
    return [f"2026-11-{d:02d}" for d in range(first_day, first_day + count)]


FORECAST = fake_response(days(1, 7), [1.0, 2.0, 3.0, 100.0, 101.0, 102.0, 103.0])
ARCHIVE = fake_response(["2026-10-31"] + days(1, 3), [-1.0, 50.0, 50.0, None])


def fake_get(url, params, timeout):
    """Return the fake answer of the forecast or of the archive."""
    return FORECAST if url == FORECAST_URL else ARCHIVE


@patch("src.api_client.PAST_DAYS", 3)
def test_joins_history_and_recent_days():
    """The archive days and the recent days are joined in order."""
    city = City("Test", 1.0, 2.0)
    with patch("src.api_client.requests.get", side_effect=fake_get):
        ok = WeatherAPIClient().fetch_temperatures(city)

    assert ok is True
    assert city.dates == ["2026-10-31", "2026-11-01", "2026-11-02", "2026-11-03"]
    assert city.temperatures == [-1.0, 1.0, 2.0, 3.0]
    assert city.api_prediction == [100.0, 101.0, 102.0, 103.0]


@patch("src.api_client.PAST_DAYS", 3)
def test_archive_request_ends_yesterday():
    """The archive is asked until yesterday, with the city coordinates."""
    city = City("Test", 1.5, -2.5)
    with patch("src.api_client.requests.get", side_effect=fake_get) as get:
        WeatherAPIClient().fetch_temperatures(city)

    archive_call = [c for c in get.call_args_list if c.args[0] == ARCHIVE_URL][0]
    params = archive_call.kwargs["params"]
    assert params["latitude"] == 1.5
    assert params["longitude"] == -2.5
    assert params["end_date"] == "2026-11-03"  # "today" is Nov 4


def test_returns_false_on_http_error():
    """If the server gives an error the function returns False."""
    city = City("Test", 0, 0)
    with patch("src.api_client.requests.get", return_value=fake_response([], [], status=500)):
        assert WeatherAPIClient().fetch_temperatures(city) is False


def test_returns_false_without_internet():
    """Without internet the function returns False and does not crash."""
    city = City("Test", 0, 0)
    with patch("src.api_client.requests.get", side_effect=ConnectionError("offline")):
        assert WeatherAPIClient().fetch_temperatures(city) is False
