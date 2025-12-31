from core.state import State
from core.neighbors import generate_neighbors
from core.objective import objective_function
from core.evaluator import evaluate_neighbors

def steepest_ascent_hill_climbing(initial_x, delta, max_iterations):
    current_state = State(initial_x)
    current_value = objective_function(current_state.x)

    history = []

    for i in range(max_iterations):
        neighbors = generate_neighbors(current_state, delta)

        best_neighbor_x, best_neighbor_value = evaluate_neighbors(neighbors)

        history.append((current_state.x, current_value))

        # Stopping condition: no better neighbor
        if best_neighbor_value <= current_value:
            break

        # Move to best neighbor
        current_state = State(best_neighbor_x)
        current_value = best_neighbor_value

    return current_state, current_value, history, i + 1
