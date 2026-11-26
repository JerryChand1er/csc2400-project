import csv
import math

def load_cities(filename):
    cities = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            x = float(row["x"])
            y = float(row["y"])
            cities.append((x, y))

    return cities

def distance(city1, city2):
    return math.sqrt(
        (city2[0] - city1[0]) ** 2 +
        (city2[1] - city1[1]) ** 2
    )

def route_distance(route, cities):
    total = 0

    for i in range(len(route)):
        current = cities[route[i]]
        next_city = cities[route[(i + 1) % len(route)]]

        total += distance(current, next_city)

    return total
