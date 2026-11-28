
"""
Brute-force Traveling Salesperson Problem (TSP)

Expected CSV filenames: cities_10.csv, cities_50.csv, cities_100.csv
Each CSV must contain columns: city_id, x, y

Run: python brute_force.py
"""

import csv
import itertools
import math
import time
from pathlib import Path


def load_cities(csv_file):
    """Read city IDs and coordinates from the CSV file."""
    cities = []

    with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required_columns = {"city_id", "x", "y"}
        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain the columns: city_id, x, y")

        for row in reader:
            cities.append({
                "id": int(row["city_id"]),
                "x": float(row["x"]),
                "y": float(row["y"]),
            })

    if len(cities) < 2:
        raise ValueError("The dataset must contain at least two cities.")

    if len(cities) != len({city["id"] for city in cities}):
        raise ValueError("Each city_id must be unique.")

    return cities


def calculate_distance(city_a, city_b):
    """Calculate Euclidean distance between two cities."""
    x_difference = city_a["x"] - city_b["x"]
    y_difference = city_a["y"] - city_b["y"]

    return math.sqrt(x_difference ** 2 + y_difference ** 2)


def calculate_tour_distance(route, distance_matrix):
    """Calculate the complete round trip."""
    total_distance = 0.0

    for index in range(len(route) - 1):
        total_distance += distance_matrix[route[index]][route[index + 1]]

    total_distance += distance_matrix[route[-1]][route[0]]

    return total_distance


def brute_force_tsp(cities):
    """Check every route, keeping the first city fixed."""
    city_ids = [city["id"] for city in cities]

    distance_matrix = {}

    for city_a in cities:
        distance_matrix[city_a["id"]] = {}

        for city_b in cities:
            distance_matrix[city_a["id"]][city_b["id"]] = (
                calculate_distance(city_a, city_b)
            )

    start_city = city_ids[0]
    remaining_cities = city_ids[1:]

    shortest_route = None
    shortest_distance = float("inf")
    routes_checked = 0

    for city_order in itertools.permutations(remaining_cities):
        route = (start_city,) + city_order

        route_distance = calculate_tour_distance(
            route, distance_matrix
        )

        routes_checked += 1

        if route_distance < shortest_distance:
            shortest_distance = route_distance
            shortest_route = route

    return (
        list(shortest_route) + [start_city],
        shortest_distance,
        routes_checked
    )


def validate_route(route, cities):
    """Check whether the route visits every city exactly once."""
    city_ids = [city["id"] for city in cities]

    if len(route) != len(cities) + 1:
        return False

    if route[0] != route[-1]:
        return False

    if sorted(route[:-1]) != sorted(city_ids):
        return False

    return True


def run_trials(cities, num_trials):
    """Run the brute-force algorithm multiple times."""
    results = []

    for trial in range(1, num_trials + 1):
        start_time = time.perf_counter()

        best_route, best_distance, routes_checked = brute_force_tsp(cities)

        end_time = time.perf_counter()
        runtime = end_time - start_time

        valid_route = validate_route(best_route, cities)

        results.append({
            "num_cities": len(cities),
            "trial": trial,
            "runtime_seconds": runtime,
            "route_distance": best_distance,
            "routes_checked": routes_checked,
            "valid_route": valid_route,
            "best_route": " -> ".join(map(str, best_route))
        })

        print(
            f"Trial {trial}: Runtime = {runtime:.6f} seconds, "
            f"Distance = {best_distance:.2f}, "
            f"Valid = {valid_route}"
        )

    return results


def calculate_average_performance(results):
    """Calculate average and overall performance."""
    runtimes = [result["runtime_seconds"] for result in results]
    distances = [result["route_distance"] for result in results]

    valid_count = sum(result["valid_route"] for result in results)

    return {
        "total_trials": len(results),
        "average_runtime": sum(runtimes) / len(runtimes),
        "average_distance": sum(distances) / len(distances),
        "best_distance": min(distances),
        "worst_distance": max(distances),
        "average_validity": (valid_count / len(results)) * 100
    }


def save_all_results(trial_results, summary, output_file):
    """Save individual trials and summary information into one CSV."""
    fields = [
        "result_type",
        "num_cities",
        "trial",
        "runtime_seconds",
        "route_distance",
        "routes_checked",
        "valid_route",
        "best_route",
        "total_trials",
        "average_runtime",
        "average_distance",
        "best_distance",
        "worst_distance",
        "average_validity"
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        # Save individual trial results.
        for result in trial_results:
            row = {"result_type": "TRIAL"}
            row.update(result)
            writer.writerow(row)

        # Save average performance.
        summary_row = {"result_type": "SUMMARY"}
        summary_row.update(summary)
        summary_row["num_cities"] = trial_results[0]["num_cities"]

        writer.writerow(summary_row)


def main():
    print("Traveling Salesperson Problem - Brute Force")
    print("Available datasets: 5, 8, 10, 12, 20, 50, or 100 cities")

    # Select dataset
    while True:

        selection = input(
            "How many cities do you want to use? "
        ).strip()

        if selection in {"5", "8", "10", "12", "20", "50", "100"}:
            break

        print("Please enter 5, 8, 10, 12, 20, 50, or 100.")

    csv_file = Path(__file__).with_name(f"cities_{selection}.csv")

    if not csv_file.exists():
        print(f"Error: Could not find {csv_file.name}.")
        print("Place the CSV file in the same folder as brute_force.py.")
        return

    try:
        cities = load_cities(csv_file)

        if len(cities) != int(selection):
            print(
                f"Error: {csv_file.name} contains {len(cities)} cities, "
                f"not {selection}."
            )
            return

        if len(cities) > 12:
            possible_routes = math.factorial(len(cities) - 1)

            print("\nWARNING: Brute force checks (n - 1)! routes.")
            print(f"This dataset requires checking {possible_routes:,} routes.")
            print("The search may take an impractically long time.")

            confirmation = input("Continue anyway? (y/n): ").strip().lower()

            if confirmation != "y":
                print("Search cancelled.")
                return

        num_trials = 10

        print(f"\nRunning {num_trials} trials...\n")

        results = run_trials(cities, num_trials)

        summary = calculate_average_performance(results)

        print("\nBRUTE-FORCE TSP RESULTS")
        print("-----------------------")
        print(f"Dataset: {csv_file.name}")
        print(f"Cities: {len(cities)}")
        print(f"Total trials: {summary['total_trials']}")
        print(f"Average runtime: {summary['average_runtime']:.6f} seconds")
        print(f"Average distance: {summary['average_distance']:.2f}")
        print(f"Best distance: {summary['best_distance']:.2f}")
        print(f"Worst distance: {summary['worst_distance']:.2f}")
        print(f"Valid routes: {summary['average_validity']:.1f}%")

        results_folder = Path(__file__).with_name("results")
        results_folder.mkdir(exist_ok=True)

        output_file = results_folder / "bf_results.csv"

        save_all_results(results, summary, output_file)

        print(f"\nAll results saved to: {output_file}")

    except (ValueError, KeyError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
