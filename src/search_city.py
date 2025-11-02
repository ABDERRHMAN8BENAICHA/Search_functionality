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
    for city in cities:
        if city[0:2].lower() == text.lower() :
            result_search.append(city)
    return result_search