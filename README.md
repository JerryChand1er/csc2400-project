CSC 2400 - Design of Algorithms

Elliot Stewart, Jerry Chandler, and Roozbeh Davoodi

About the Project:
For this project, we compared three different algorithms for solving the Traveling Salesman Problem (TSP)
The goal is to find the shortest route that visits every city exactly once and returns to the starting city. We wanted to see how each algorithm performs in terms of runtime and solution quality as the number of cities increases.

Algorithms:

1. Brute Force
Brute Force checks every possible route with a fixed starting city and keeps the one with the shortest total distance. It guarantees an optimal solution when completed, but its runtime increases very quickly as the number of cities increases.

2. Genetic Algorithm
The Genetic Algorithm starts with a population of randomly generated routes and improves them over multiple generations using selection, crossover, mutation, and elitism.
We used the following settings:

- Population size: 100
- Generations: 500
- Mutation rate: 5%
- Selection: Roulette Wheel Selection
- Crossover: Order 1 Crossover (OX1)

3. Monte Carlo
Monte Carlo randomly generates routes, calculates their total distances, and keeps the shortest route it finds. We used 100,000 iterations for each trial.
Data and Testing: We generated our own datasets using randomly generated x and y coordinates between 0 and 100. We used a random seed of 42 so the same datasets could be generated again.
The input sizes were 5, 8, 10, 12, 20, 50, and 100 cities.
All three algorithms used the same datasets. We ran 10 trials per input size for the Genetic Algorithm and Monte Carlo. For Brute Force, we ran one trial per input size and only tested up to 12 cities because of its runtime.
We measured runtime in seconds using time.perf_counter() and calculated route distances using Euclidean distance.
The Genetic Algorithm used random seeds from 42 to 51. Monte Carlo used randomly generated seeds that were saved in the results file.

Project Files:

- generate_data.py: Generates the city datasets.
- utils.py: Contains functions for loading cities and calculating distances.
- brute_force.py: Implements and runs the Brute Force algorithm.
- genetic_algorithm.py: Contains the Genetic Algorithm implementation.
- experiment_genetic.py: Runs the Genetic Algorithm experiments.
- test_genetic.py: Tests the correctness of the Genetic Algorithm on five cities.
- mc.py: Implements and runs the Monte Carlo algorithm.
- compare.py: Compares the results of the three algorithms.
- data/: Contains the generated city datasets.
- results/: Contains the experimental results in CSV format.

How to Run:

Make sure Python 3 is installed and open a terminal in the project folder.

1. Install pandas: python -m pip install pandas

2. Generate the datasets: python generate_data.py

3. Run the Brute Force algorithm: python brute_force.py

4. Run the Genetic Algorithm: python experiment_genetic.py

5. Run the Monte Carlo algorithm: python mc.py

6. Compare the results: python compare.py

To test the Genetic Algorithm on a small dataset, run: python test_genetic.py

If you only want to view the existing results, you can run compare.py without running the experiments again.

The results for each algorithm are saved in the results folder:

1) bf_results.csv
2) genetic_results.csv
3) mc_results.csv

These files contain the number of cities, trial number, random seed, runtime, route distance, route validity, and best route found.

The compare.py file compares the best route found by each algorithm. Average runtimes and route distances can be calculated from the individual CSV files.

Running the experiments again will overwrite the existing individual results files.

Our results showed that Brute Force works well for small inputs but becomes impractical for larger inputs. The Genetic Algorithm and Monte Carlo were able to handle larger datasets, with the Genetic Algorithm generally finding shorter routes.

Limitations:
Brute Force was only tested up to 12 cities, so we could not verify the optimal solutions for the larger datasets.

We also used only one dataset per input size. Runtime can vary depending on the computer used, and the algorithms have slightly different timing methods. Brute Force does not include distance matrix construction in its runtime, while the Genetic Algorithm includes population initialization.

The Genetic Algorithm and Monte Carlo use randomness, so they are not guaranteed to find the optimal solution.
