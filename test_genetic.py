import random
import math
from itertools import permutations
from utils import load_cities, route_distance
from genetic_algorithm import genetic_algorithm

random.seed(42)

cities = load_cities("data/cities_5.csv")

route, dist = genetic_algorithm(cities)

valid = (
    route[0] == 0
    and sorted(route) == list(range(len(cities)))
)

optimal = min(
    route_distance([0] + list(p), cities)
    for p in permutations(range(1, len(cities)))
)

error = (dist - optimal) / optimal * 100

print("Best route:", route + [0])
print("Valid route:", valid)
print("GA distance:", dist)
print("Optimal distance:", optimal)
print("Optimal solution:", math.isclose(dist, optimal))
print(f"Percentage error: {error:.4f}%")
