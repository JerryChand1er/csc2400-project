import random
import time
import csv
import os
import statistics
import math

from utils import load_cities, route_distance
from genetic_algorithm import genetic_algorithm

os.makedirs("results", exist_ok=True)

sizes = [5, 8, 10, 12, 20, 50, 100]
trials = 10

with open("results/genetic_results.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "num_cities",
        "trial",
        "seed",
        "runtime_seconds",
        "route_distance",
        "valid_route",
        "best_route"
    ])

    for n in sizes:
        cities = load_cities(f"data/cities_{n}.csv")

        runtimes = []
        distances = []

        print(f"\nTesting {n} cities...")

        for trial in range(trials):
            seed = 42 + trial
            random.seed(seed)

            start = time.perf_counter()

            route, dist = genetic_algorithm(cities)

            runtime = time.perf_counter() - start

            valid = (
                route[0] == 0
                and sorted(route) == list(range(n))
                and math.isclose(dist, route_distance(route, cities))
            )

            runtimes.append(runtime)
            distances.append(dist)

            writer.writerow([
                n,
                trial + 1,
                seed,
                runtime,
                dist,
                valid,
                route + [0]
            ])

            file.flush()

            print(
                f"Trial {trial + 1}: "
                f"Distance = {dist:.4f}, "
                f"Time = {runtime:.4f}s, "
                f"Valid = {valid}"
            )

        print(f"Average distance: {statistics.mean(distances):.4f}")
        print(f"Average runtime: {statistics.mean(runtimes):.4f}s")
        print(f"Best distance: {min(distances):.4f}")

print("All experiments completed.\n")
print("Results saved to results/genetic_results.csv")
