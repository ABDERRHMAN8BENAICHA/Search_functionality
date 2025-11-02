cities = [
    "Paris",
    "Budapest",
    "Skopje",
    "Rotterdam",
    "Valencia",
    "Vancouver",
    "Amsterdam",
    "Vienna",
    "Sydney",
    "New York City",
    "London",
    "Bangkok",
    "Hong Kong",
    "Dubai",
    "Rome",
    "Istanbul"
]


def search_city(text:str)->list:
    if text == "*" :
        return cities
    elif len(text) < 2 :
        return []
    result_search = [
        city for city in cities
        if text.lower() in city.lower()
    ]
    return result_search