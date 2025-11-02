from src.search_city import search_city, cities
import pytest
@pytest.mark.parametrize(
    "text,expected_result",
    [
        ("",[]),
        ("a",[]),
        ("VA",["Valencia","Vancouver"]),
        ("Va",["Valencia","Vancouver"]),
        ("vA",["Valencia","Vancouver"]),
        ("va",["Valencia","Vancouver"]),
        ("ape",["Budapest"]),
        ("*",cities)
    ]
)
def test_search_city_text_return_expected(text:str,expected_result:list):
    assert search_city(text) == expected_result