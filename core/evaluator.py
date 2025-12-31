from core.objective import objective_function

def evaluate_neighbors(neighbors):
    """
    Evaluates all neighbors and returns the best one.
    """
    best_x = neighbors[0]
    best_value = objective_function(best_x)

    for x in neighbors:
        value = objective_function(x)
        if value > best_value:
            best_x = x
            best_value = value

    return best_x, best_value
