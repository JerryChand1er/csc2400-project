import random
from utils import load_cities, route_distance

def create_route(num_cities):
    route = list(range(1, num_cities))
    random.shuffle(route)

    return [0] + route

def create_population(population_size, num_cities):
    population = []

    for i in range(population_size):
        population.append(create_route(num_cities))

    return population

def fitness(route, cities):
    total_distance = route_distance(route, cities)

    return 1 / total_distance

def selection(population, cities):
    fitness_values = []

    for route in population:
        fitness_values.append(fitness(route, cities))

    selected = random.choices(
        population,
        weights=fitness_values,
        k=1
    )

    return selected[0]

def crossover(parent1, parent2):
    n = len(parent1)

    start, end = sorted(random.sample(range(1, n), 2))

    child = [None] * n
    child[0] = 0

    child[start:end + 1] = parent1[start:end + 1]

    position = end + 1

    for i in range(n):
        city = parent2[(end + 1 + i) % n]

        if city not in child:
            while child[position % n] is not None:
                position += 1

            child[position % n] = city
            position += 1

    return child

def mutation(route, mutation_rate=0.05):
    route = route.copy()

    if random.random() < mutation_rate:
        i, j = random.sample(range(1, len(route)), 2)

        route[i], route[j] = route[j], route[i]

    return route

def genetic_algorithm(cities, population_size=100,
                      generations=500, mutation_rate=0.05):

    population = create_population(
        population_size, len(cities)
    )

    for generation in range(generations):

        fitness_values = [
            fitness(route, cities)
            for route in population
        ]

        best_index = fitness_values.index(max(fitness_values))
        best_route = population[best_index]

        new_population = [best_route.copy()]

        while len(new_population) < population_size:

            parent1, parent2 = random.choices(
                population,
                weights=fitness_values,
                k=2
            )

            child = crossover(parent1, parent2)
            child = mutation(child, mutation_rate)

            new_population.append(child)

        population = new_population

    best_route = min(
        population,
        key=lambda route: route_distance(route, cities)
    )

    best_distance = route_distance(best_route, cities)

    return best_route, best_distance
