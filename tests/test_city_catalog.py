"""Tests for the list of cities and the City class."""

from src.city import City
from src.city_catalog import CityCatalog


def test_city_names_are_listed():
    """Some known cities are in the list."""
    names = CityCatalog().get_city_names()
    assert "Madrid" in names
    assert "Tokyo" in names


def test_create_known_city():
    """A city from the list is created with its coordinates."""
    city = CityCatalog().create_city("Madrid")
    assert isinstance(city, City)
    assert city.name == "Madrid"
    assert city.lat == 40.4168
    assert city.lon == -3.7038


def test_create_unknown_city_returns_none():
    """A city that is not in the list gives None."""
    assert CityCatalog().create_city("Atlantis") is None


def test_new_city_has_empty_data():
    """A new city has all the lists empty."""
    city = City("Test", 0, 0)
    assert city.dates == []
    assert city.temperatures == []
    assert city.api_prediction == []
    assert city.prediction == []
