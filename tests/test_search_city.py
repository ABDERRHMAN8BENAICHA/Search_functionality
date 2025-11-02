from src.search_city import search_city, cities
import pytest

@pytest.mark.parametrize(
    "text,expected_result",
    [
        ("", []),
        ("a", []),
        ("VA", ["Valencia", "Vancouver"]),
        ("Va", ["Valencia", "Vancouver"]),
        ("vA", ["Valencia", "Vancouver"]),
        ("va", ["Valencia", "Vancouver"]),
        ("ape", ["Budapest"]),
        ("*", cities),
        ("on", ["London", "Hong Kong"]),
        ("yo", ["New York City"]),
        ("am", ["Rotterdam", "Amsterdam"]),
        ("es", ["Budapest"]),
        ("IST", ["Istanbul"]),
        ("ist", ["Istanbul"]),
        ("Ist", ["Istanbul"]),
        ("zzz", []),
        ("abc", []),
        ("new", ["New York City"]),
        ("City", ["New York City"]),
        ("ew ", ["New York City"]),
        ("Pa", ["Paris"]),
        ("sta", ["Istanbul"]),
    ]
)
def test_search_city_text_return_expected(text: str, expected_result: list):
    assert search_city(text) == expected_result
