#  Hill Climbing Optimization – Mathematical Function Maximization

This project implements a **Steepest-Ascent Hill Climbing algorithm** to solve a continuous mathematical optimization problem. The goal is to maximize a quadratic objective function by iteratively exploring neighboring states and selecting the best possible improvement at each step.

The project is designed using a **clean, modular architecture** to clearly separate the responsibilities of state representation, neighbor generation, evaluation, and search control.

---

##  Problem Definition

We aim to maximize the function:

\[
f(x) = -x^2 + 4x
\]

### Characteristics
- **State:** A real-valued variable \(x\)
- **State Space:** Continuous and bounded
- **Goal:** Maximize \(f(x)\)
- **Initial State:** Randomly selected within a predefined range

The function has a global maximum at:

\[
x = 2,\quad f(2) = 4
\]

---

## Neighbor Definition

Neighbors are generated using a fixed step size \( \delta \):

\[
Neighbors(x) = \{x + \delta, \; x - \delta\}
\]

This makes the search space easy to explore and allows the hill-climbing behavior to be clearly observed.

---

## Algorithm Used  
**Steepest-Ascent Hill Climbing**

At each iteration:
1. All neighboring states are generated.
2. Their objective function values are evaluated.
3. The neighbor with the highest value is selected.
4. The algorithm moves to that neighbor if it improves the solution.
5. The search stops when no better neighbor is found or when a maximum number of iterations is reached.


---

##  Module Overview

| Module | Description |
|--------|-------------|
| `objective.py` | Defines the function \( f(x) = -x^2 + 4x \) |
| `state.py` | Encapsulates the current value of \(x\) |
| `neighbors.py` | Generates neighboring states using ±δ |
| `evaluator.py` | Evaluates all neighbors and selects the best |
| `algorithm.py` | Implements the steepest-ascent hill climbing loop |
| `metrics.py` | Tracks iterations and performance |
| `main.py` | Runs the experiment |

---

##  How to Run

Make sure you have Python 3 installed.

```bash
python main.py

---



The program will:

Randomly select an initial value of x

Run hill climbing

Print the convergence path

Display the final solution, objective value, and iteration count




Performance Metrics

The algorithm reports:

Final solution

Objective function value

Number of iterations

Smaller step sizes improve accuracy but increase iteration count, while larger step sizes may skip the optimal solution.




Limitations

Local optima

Plateaus

Sensitivity to initial state

No mechanism for global exploration


Conclusion

Hill climbing is an effective heuristic for simple optimization problems due to its low computational cost and fast convergence. However, its greedy nature limits its ability to guarantee global optimality.

This project demonstrates the algorithm’s behavior, implementation choices, and inherent limitations. The modular design makes it easy to extend with techniques such as random restarts or simulated annealing.