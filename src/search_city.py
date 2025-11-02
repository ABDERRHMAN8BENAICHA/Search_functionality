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
    result_search = []
    if text == "*" :
        return cities
    elif len(text) < 2 :
        return []
    for city in cities:
        if text.lower() in city.lower() :
            result_search.append(city)
    return result_search