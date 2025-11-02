from src.search_city import search_city


def test_search_city_not_data_value_return_not_data():
    assert search_city("") == None

def test_search_city_single_letter_return_not_data():
    assert search_city("a") == None

def test_search_city_Va_return_Valencia_and_Vancouver():
    assert search_city("Va") == ["Valencia","Vancouver"]