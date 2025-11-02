from src.search_city import search_city


def test_search_city_callable():
    search_city()

def test_search_city_null_value_return_not_data():
    assert search_city() == None

def test_search_city_A_value_return_not_data():
    assert search_city("") == None