import random

def ant_colony_optimization():
    n = int(input("Enter number of cities: "))
    cities = [chr(65 + i) for i in range(n)]

    distance = []

    print("Enter distance matrix:")
    for i in range(n):
        row = list(map(float, input().split()))
        distance.append(row)

    ants = 10
    iterations = 100
    alpha = 1
    beta = 2
    evaporation = 0.5
    Q = 100

    pheromone = [[1 for _ in range(n)] for _ in range(n)]

    best_path = None
    best_distance = float('inf')

    for iteration in range(iterations):
        all_paths = []

        for ant in range(ants):
            path = [random.randint(0, n - 1)]

            while len(path) < n:
                current = path[-1]
                unvisited = [i for i in range(n) if i not in path]

                probabilities = [
                    pheromone[current][j] ** alpha *
                    (1 / distance[current][j]) ** beta
                    for j in unvisited
                ]

                total = sum(probabilities)
                probabilities = [p / total for p in probabilities]

                next_city = random.choices(
                    unvisited, weights=probabilities
                )[0]

                path.append(next_city)

            path_distance = sum(
                distance[path[i]][path[i + 1]]
                for i in range(n - 1)
            ) + distance[path[-1]][path[0]]

            all_paths.append((path, path_distance))

            if path_distance < best_distance:
                best_distance = path_distance
                best_path = path

        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - evaporation)

        for path, path_distance in all_paths:
            deposit = Q / path_distance

            for i in range(n):
                a = path[i]
                b = path[(i + 1) % n]
                pheromone[a][b] += deposit
                pheromone[b][a] += deposit

    best_route = [cities[i] for i in best_path]
    best_route.append(best_route[0])

    print("\nBest Path:", " -> ".join(best_route))
    print("Minimum Distance:", best_distance)

ant_colony_optimization()
