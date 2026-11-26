import random
import csv
import os

os.makedirs("data", exist_ok = True)

sizes = [5, 8, 10, 12, 20, 50, 100]

for n in sizes:
    random.seed(42)

    with open(f"data/cities_{n}.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["city_id", "x", "y"])

        for i in range(n):
            x = round(random.uniform(0, 100), 2)
            y = round(random.uniform(0, 100), 2)

            writer.writerow([i, x, y])

    print(f"Created cities_{n}.csv")
