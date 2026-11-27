
import os
import pandas as pd


# Add new algorithms here when their results are ready.
RESULT_FILES = {
    "Genetic": "results/genetic_results.csv",
    "Monte Carlo": "results/mc_results.csv",

    # uncomment when Brute Force results are ready
    # "Brute Force": "results/bf_results.csv"
}


def load_results():
    all_results = []

    for algorithm, filename in RESULT_FILES.items():
        if not os.path.exists(filename):
            print(f"WARNING: {filename} not found. Skipping {algorithm}.")
            continue

        results = pd.read_csv(filename)

        # Identify which algorithm produced these results.
        results["algorithm"] = algorithm

        all_results.append(results)

    if not all_results:
        raise FileNotFoundError("No result CSV files were found.")

    return pd.concat(all_results, ignore_index=True)

def print_comparison(results):
    print("\n========== BEST ALGORITHM RESULTS ==========")

    for size in sorted(results["num_cities"].unique()):
        print(f"\nResults for {size} Cities")
        print("=" * 100)

        city_results = results[
            (results["num_cities"] == size) &
            (results["valid_route"] == True)
        ]

        best_results = []

        for algorithm in RESULT_FILES:
            algorithm_results = city_results[
                city_results["algorithm"] == algorithm
            ]

            if algorithm_results.empty:
                continue

            best = algorithm_results.loc[
                algorithm_results["route_distance"].idxmin()
            ]

            best_results.append({
                "Algorithm": algorithm,
                "Trial": int(best["trial"]),
                "Distance": best["route_distance"],
                "Runtime (s)": best["runtime_seconds"],
                "Route": best["best_route"]
            })

        if not best_results:
            print("No valid results available.")
            continue

        # Find the shortest route discovered by any algorithm.
        best_overall_distance = min(
            result["Distance"] for result in best_results
        )

        # Calculate route quality for each algorithm.
        for result in best_results:
            result["Route Quality"] = (
                best_overall_distance / result["Distance"]
            ) * 100

        # Display comparison table.
        table = pd.DataFrame(best_results)

        print(
            table.drop(columns=["Route"]).to_string(
                index=False,
                formatters={
                    "Distance": "{:.2f}".format,
                    "Runtime (s)": "{:.4f}".format,
                    "Route Quality": "{:.2f}%".format
                }
            )
        )

       # Find the best route quality.
        best_quality = max(result["Route Quality"] for result in best_results)

        # If multiple algorithms have the same quality,
        # choose the one with the fastest runtime.
        winner = min(
            [
                result for result in best_results
                if abs(result["Route Quality"] - best_quality) < 0.000001
            ],
            key=lambda result: result["Runtime (s)"]
        )

        print("\nBEST OVERALL RESULT")
        print("-" * 100)
        print(f"Algorithm: {winner['Algorithm']}")
        print(f"Trial: {winner['Trial']}")
        print(f"Distance: {winner['Distance']:.2f}")
        print(f"Runtime: {winner['Runtime (s)']:.4f} seconds")
        print(f"Route Quality: {winner['Route Quality']:.2f}%")
        print(f"Route: {winner['Route']}")


def main():
    results = load_results()

    print_comparison(results)

if __name__ == "__main__":
    main()
