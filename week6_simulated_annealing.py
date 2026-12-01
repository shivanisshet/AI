import math
import random

def cost_function(x):
    return x**2 + 10 * math.sin(x)


def simulated_annealing(initial_solution):
    current_sol = initial_solution
    current_cost = cost_function(current_sol)

    best_sol = current_sol
    best_cost = current_cost

    T = 100.0
    cooling_rate = 0.95
    stopping_temp = 1e-4

    while T > stopping_temp:
        for _ in range(100):
            neighbor_sol = current_sol + random.uniform(-0.5, 0.5)
            neighbor_cost = cost_function(neighbor_sol)

            delta = neighbor_cost - current_cost

            if delta < 0:
                current_sol = neighbor_sol
                current_cost = neighbor_cost
            else:
                probability = math.exp(-delta / T)

                if random.random() < probability:
                    current_sol = neighbor_sol
                    current_cost = neighbor_cost

            if current_cost < best_cost:
                best_sol = current_sol
                best_cost = current_cost

        T = T * cooling_rate

    return best_sol, best_cost


# User input
start_x = float(input("Enter initial solution: "))

optimal_x, min_cost = simulated_annealing(start_x)

print("Initial Solution:", start_x)
print("Optimal Solution:", round(optimal_x, 4))
print("Minimum Cost:", round(min_cost, 4))
