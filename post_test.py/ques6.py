cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", ]
print("first 4 cities:", cities[:4])
print("last 4 cities:", cities[-4:])
cities.append("tokyo")
cities.pop(0)
city_tuple = tuple(cities)
print(city_tuple)
