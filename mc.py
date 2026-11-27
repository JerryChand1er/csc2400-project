
import pandas as pd
import math
import random
import time
import csv
import json
import os


def calculate_distance(city1, city2):
    return math.sqrt(
        (city1[0] - city2[0]) ** 2 +
        (city1[1] - city2[1]) ** 2
    )


def calculate_route_distance(route, coordinates):
    total_distance = 0

    for i in range(len(route)):
        current_city = coordinates[route[i]]
        next_city = coordinates[route[(i + 1) % len(route)]]

        total_distance += calculate_distance(current_city, next_city)

    return total_distance


def validate_route(route, num_cities):
    return (
        len(route) == num_cities
        and len(set(route)) == num_cities
        and set(route) == set(range(num_cities))
    )


def monte_carlo_tsp(filename, iterations=100000, seed=None):
    cities = pd.read_csv(filename)

    coordinates = list(zip(cities['x'], cities['y']))

    num_cities = len(coordinates)
    city_indices = list(range(num_cities))

    rng = random.Random(seed)

    best_route = None
    best_distance = float('inf')

    start_time = time.perf_counter()

    for _ in range(iterations):
        route = city_indices.copy()
        rng.shuffle(route)

        distance = calculate_route_distance(route, coordinates)

        if distance < best_distance:
            best_distance = distance
            best_route = route.copy()

    runtime = time.perf_counter() - start_time

    return best_route, best_distance, runtime


# Run the algorithm
city_sizes = [5, 8, 10, 12, 20, 50, 100]
iterations = 100000
trials = 10

os.makedirs("results", exist_ok=True)

output_file = "results/mc_results.csv"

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

        for trial in range(1, trials + 1):

            # generate a random seed for each trial
            #seed = random.SystemRandom().randrange(0, 2**32)
            # benchmark
            seed = 41 + trial

            route, distance, execution_time = monte_carlo_tsp(
                filename,
                iterations=iterations,
                seed=seed
            )

            valid = validate_route(route, size)

            closed_route = route + [route[0]]

            # Save results
            writer.writerow({
                "num_cities": size,
                "trial": trial,
                "seed": seed,
                "runtime_seconds": execution_time,
                "route_distance": distance,
                "valid_route": valid,
                "best_route": json.dumps(closed_route)
            })

            file.flush()

            # Display results
            print(f"\nResults for {size} Cities - Trial {trial}")
            print("Best Route:", closed_route)
            print("Total Distance:", round(distance, 2))
            print("Execution Time:", round(execution_time, 4), "seconds")
            print("Valid Route:", valid)

print("\nResults saved to results/mc_results.csv")
