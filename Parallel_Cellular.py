import numpy as np
import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor

AREA = 100
NUM_SENSORS = 10
RADIUS = 20

ROWS = 4
COLS = 5
POP_SIZE = ROWS * COLS
MAX_ITER = 50
PC = 0.8
PM = 0.1

np.random.seed(42)

x, y = np.meshgrid(
    np.arange(0, AREA + 1, 5),
    np.arange(0, AREA + 1, 5)
)

grid = np.column_stack((x.ravel(), y.ravel()))

def fitness(solution):

    distances = np.sqrt(
        (grid[:, None, 0] - solution[None, :, 0])**2 +
        (grid[:, None, 1] - solution[None, :, 1])**2
    )

    covered = np.any(distances <= RADIUS, axis=1)

    return np.sum(covered) / len(grid) * 100

population = np.random.uniform(
    0, AREA, (ROWS, COLS, NUM_SENSORS, 2)
)
def evaluate(pop):
    solutions = [
        pop[i, j]
        for i in range(ROWS)
        for j in range(COLS)
    ]

    with ThreadPoolExecutor() as executor:
        result = list(executor.map(fitness, solutions))

    return np.array(result).reshape(ROWS, COLS)


scores = evaluate(population)

idx = np.unravel_index(np.argmax(scores), scores.shape)

best_solution = population[idx].copy()
best_fitness = scores[idx]
initial_coverage = best_fitness

print("Initial Coverage:", round(initial_coverage, 2), "%")

for iteration in range(MAX_ITER):

    new_population = population.copy()

    for i in range(ROWS):
        for j in range(COLS):

            neighbors = []

            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    ni = (i + di) % ROWS
                    nj = (j + dj) % COLS
                    neighbors.append((ni, nj))

            selected = np.random.choice(
                len(neighbors), 2, replace=False
            )

            p1 = population[neighbors[selected[0]]].copy()
            p2 = population[neighbors[selected[1]]].copy()

            child = p1.copy()

            if np.random.rand() < PC:
                mask = np.random.rand(NUM_SENSORS, 1) < 0.5
                child = np.where(mask, p1, p2)

            for k in range(NUM_SENSORS):
                if np.random.rand() < PM:
                    child[k] += np.random.normal(0, 5, 2)

            child = np.clip(child, 0, AREA)

            new_population[i, j] = child

    new_scores = evaluate(new_population)

    for i in range(ROWS):
        for j in range(COLS):

            if new_scores[i, j] > scores[i, j]:
                population[i, j] = new_population[i, j]
                scores[i, j] = new_scores[i, j]

    idx = np.unravel_index(np.argmax(scores), scores.shape)

    if scores[idx] > best_fitness:
        best_fitness = scores[idx]
        best_solution = population[idx].copy()

    if (iteration + 1) % 10 == 0:
        print("Iteration:", iteration + 1,
              "Coverage:", round(best_fitness, 2), "%")

print("\n--- OPTIMIZED WSN DEPLOYMENT ---")
print("Number of Sensors:", NUM_SENSORS)
print("Sensing Radius:", RADIUS, "meters")
print("Initial Coverage:", round(initial_coverage, 2), "%")
print("Final Coverage:", round(best_fitness, 2), "%")

print("\nOptimized Sensor Positions:")

for i, (sx, sy) in enumerate(best_solution):
    print("Sensor", i+1,
          ":", round(sx, 2), ",", round(sy, 2))

plt.figure(figsize=(8, 8))

for i, (sx, sy) in enumerate(best_solution):

    circle = plt.Circle(
        (sx, sy), RADIUS,
        color='blue', fill=False, alpha=0.5
    )

    plt.gca().add_patch(circle)
    plt.scatter(sx, sy, color='red')
    plt.text(sx+1, sy+1, str(i+1))

plt.xlim(0, AREA)
plt.ylim(0, AREA)
plt.xlabel("X Coordinate (meters)")
plt.ylabel("Y Coordinate (meters)")
plt.title("PCGA Optimized WSN Deployment")
plt.grid(True)
plt.gca().set_aspect('equal')
plt.show()
