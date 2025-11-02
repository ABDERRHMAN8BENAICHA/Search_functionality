from src.search_city import search_city


def test_search_city_not_data_value_return_not_data():
    assert search_city("") == []

def test_search_city_single_letter_return_not_data():
    assert search_city("a") == []

def test_search_city_Va_return_Valencia_and_Vancouver():
    assert search_city("Va") == ["Valencia","Vancouver"]

def test_search_city_vA_return_Valencia_and_Vancouver():
    assert search_city("vA") == ["Valencia","Vancouver"]

def test_search_city_VA_return_Valencia_and_Vancouver():
    assert search_city("VA") == ["Valencia","Vancouver"]

def test_search_city_va_return_Valencia_and_Vancouver():
    assert search_city("va") == ["Valencia","Vancouver"]

def test_search_city_ape_return_Budapest():
    assert search_city("ape") == ["Budapest"]