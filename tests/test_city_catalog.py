from src.city import City
from src.city_catalog import CityCatalog


def test_city_names_are_listed():
    names = CityCatalog().get_city_names()
    assert "Madrid" in names
    assert "Tokyo" in names


def test_create_known_city():
    city = CityCatalog().create_city("Madrid")
    assert isinstance(city, City)
    assert city.name == "Madrid"
    assert city.lat == 40.4168
    assert city.lon == -3.7038


def test_create_unknown_city_returns_none():
    assert CityCatalog().create_city("Atlantis") is None


def test_new_city_has_empty_data():
    city = City("Test", 0, 0)
    assert city.dates == []
    assert city.temperatures == []
    assert city.api_prediction == []
    assert city.prediction == []
