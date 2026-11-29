
import csv
import itertools
import math
import time
import json
import os


def load_cities(filename):
    cities = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cities.append({
                "id": int(row["city_id"]),
                "x": float(row["x"]),
                "y": float(row["y"])
            })

    return cities


def calculate_distance(city1, city2):
    return math.sqrt(
        (city1["x"] - city2["x"]) ** 2 +
        (city1["y"] - city2["y"]) ** 2
    )


def calculate_route_distance(route, distance_matrix):
    total_distance = 0

    for i in range(len(route)):
        current_city = route[i]
        next_city = route[(i + 1) % len(route)]

        total_distance += distance_matrix[current_city][next_city]

    return total_distance


def validate_route(route, cities):
    city_ids = {city["id"] for city in cities}

    return (
        len(route) == len(cities) + 1
        and route[0] == route[-1]
        and set(route[:-1]) == city_ids
        and len(route[:-1]) == len(city_ids)
    )


def brute_force_tsp(cities):
    city_ids = [city["id"] for city in cities]

    # Build distance matrix before timing the algorithm.
    distance_matrix = {}

    for city1 in cities:
        distance_matrix[city1["id"]] = {}

        for city2 in cities:
            distance_matrix[city1["id"]][city2["id"]] = (
                calculate_distance(city1, city2)
            )

    start_city = city_ids[0]
    remaining_cities = city_ids[1:]

    best_route = None
    best_distance = float("inf")
    routes_checked = 0

    start_time = time.perf_counter()

    # Check every possible ordering of the remaining cities.
    for permutation in itertools.permutations(remaining_cities):
        route = [start_city] + list(permutation)

        distance = calculate_route_distance(
            route, distance_matrix
        )

        routes_checked += 1

        if distance < best_distance:
            best_distance = distance
            best_route = route.copy()

    runtime = time.perf_counter() - start_time

    # Close the route by returning to the starting city.
    best_route.append(start_city)

    return best_route, best_distance, routes_checked, runtime


# Run the algorithm
city_sizes = [5, 8, 10, 12]

trials = 1

os.makedirs("results", exist_ok=True)

output_file = "results/bf_results.csv"

fields = [
    "num_cities",
    "trial",
    "seed",
    "runtime_seconds",
    "route_distance",
    "valid_route",
    "best_route"
]

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for size in city_sizes:
        filename = f"data/cities_{size}.csv"

        print(f"\nLoading {size}-city dataset...")

        cities = load_cities(filename)

        if len(cities) != size:
            print(f"ERROR: Expected {size} cities, found {len(cities)}.")
            continue

        possible_routes = math.factorial(size - 1)

        print(f"Possible routes: {possible_routes:,}")
        print(f"Running Brute Force for {size} cities...")

        for trial in range(1, trials + 1):

            route, distance, routes_checked, execution_time = (
                brute_force_tsp(cities)
            )

            valid = validate_route(route, cities)

            # Save results using the same format as Genetic and MC.
            writer.writerow({
                "num_cities": size,
                "trial": trial,
                "seed": 42,
                "runtime_seconds": execution_time,
                "route_distance": distance,
                "valid_route": valid,
                "best_route": json.dumps(route)
            })

            file.flush()

            print(f"\nResults for {size} Cities - Trial {trial}")
            print("Best Route:", route)
            print("Total Distance:", round(distance, 2))
            print("Execution Time:", round(execution_time, 4), "seconds")
            print("Routes Checked:", routes_checked)
            print("Valid Route:", valid)

print("\nResults saved to results/bf_results.csv")
