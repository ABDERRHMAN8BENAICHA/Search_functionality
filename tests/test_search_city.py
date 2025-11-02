from src.search_city import search_city


def test_search_city_not_data_value_return_not_data():
    assert search_city("") == None