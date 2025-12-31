import random
from core.algorithm import steepest_ascent_hill_climbing

# Configuration
LOWER_BOUND = -10
UPPER_BOUND = 10
DELTA = 0.1
MAX_ITERATIONS = 100

# Random initial state
initial_x = random.uniform(LOWER_BOUND, UPPER_BOUND)

print(f"Initial x: {initial_x:.4f}")

final_state, final_value, history, iterations = steepest_ascent_hill_climbing(
    initial_x,
    DELTA,
    MAX_ITERATIONS
)

print("\n--- Hill Climbing Results ---")
print(f"Final Solution: x = {final_state.x:.4f}")
print(f"Objective Value: f(x) = {final_value:.4f}")
print(f"Iterations: {iterations}")

print("\nConvergence Path:")
for step, (x, fx) in enumerate(history):
    print(f"Step {step+1}: x = {x:.4f}, f(x) = {fx:.4f}")
