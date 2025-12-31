def generate_neighbors(state, delta):
    """
    Neighbors(x) = {x + δ, x - δ}
    """
    x = state.x
    return [x + delta, x - delta]
