# Delivery Route Optimiser

A Python implementation of the **Nearest Neighbour** heuristic and the **2-Opt** improvement algorithm for finding short round-trip delivery routes. It is a practical take on the Travelling Salesperson Problem (TSP): given a depot and a set of customer addresses, build a route that visits each stop once and returns to the start while covering as little distance as possible.

Built as part of the Algorithms and Data Structures module of my BSc Computer Science degree at Coventry University.

## Example

The built-in demo uses four locations (A to D) with these distances:

| | B | C | D |
|---|---|---|---|
| **A** | 4 | 7 | 3 |
| **B** | | 1 | 5 |
| **C** | | | 6 |

```
Nearest Neighbour Route:
['A', 'D', 'B', 'C', 'A']
Distance: 16

Improved Route (2-Opt):
['A', 'D', 'C', 'B', 'A']
Distance: 14
```

The greedy approach goes from A to D first because it is the closest stop, which leaves a long trip back from C. 2-Opt finds the better ordering and saves 2 units of distance.

## Key Features

- Models delivery locations as a fully connected, weighted, undirected graph.
- Builds an initial route quickly with the Nearest Neighbour greedy heuristic.
- Improves that route with 2-Opt local search, repeating until no reversal shortens it.
- Includes a built-in demo, and can be used with your own locations through the `Node` and `Graph` classes.
- Runs on the Python standard library only, with no external dependencies.
- Documents the time and space complexity of each algorithm, including the cost of the 2-Opt implementation as written.

## Technologies and Skills Demonstrated

**Technologies Used**

- Python 3 (no external dependencies)

**Skills Demonstrated**

- Graph modelling
- Greedy and local-search algorithms
- Heuristics for NP-hard problems
- Big O analysis
- Object-oriented design in Python

## The Problem

A delivery driver has to visit several customer addresses exactly once and return to the depot, covering as little distance as possible. Finding the guaranteed best route is NP-hard, because the number of possible routes grows factorially with the number of stops. This project instead uses a fast heuristic to build a good route, then improves it.

## Technical Implementation

1. **Graph model:** locations are `Node` objects held in a `Graph`. The graph is fully connected, weighted and undirected, with each edge storing the distance between two locations.
2. **Nearest Neighbour:** starting from the depot, repeatedly travel to the closest unvisited location, then return to the start. It is fast but greedy, so early short hops can force long ones later.
3. **2-Opt:** takes the Nearest Neighbour route and tries reversing every possible segment of it, keeping the reversal that shortens the route the most. This repeats until no reversal helps.

### Code Structure

| Class | Responsibility |
|---|---|
| `Node` | A location, holding its distances to adjacent nodes |
| `Graph` | Stores nodes and creates edges between them |
| `NearestNeighbour` | Builds the initial route and calculates total route distance |
| `TwoOpt` | Improves an existing route by reversing segments |

### Complexity

With n locations:

| Algorithm | Time | Space |
|---|---|---|
| Nearest Neighbour | O(n²) | O(n) |
| 2-Opt (per pass) | O(n³) as written | O(n) |

Each 2-Opt pass checks O(n²) segment reversals, and each one is scored by recalculating the whole route distance in O(n).

## Installation and Usage

**Prerequisites:** Python 3 (the project was developed and tested with Python 3.13). There are no external dependencies to install.

Run the built-in demo:

```bash
python delivery_routes.py
```

To use your own locations:

1. Create `Node` objects and add them with `graph.add_node()`.
2. Connect every pair of nodes with `graph.add_edge(node_1, node_2, distance)`.
3. Call `NearestNeighbour(graph).find_route(start_node)` to build an initial route.
4. Pass that route to `TwoOpt.improve(route)` to improve it.

## Limitations

- The graph must be fully connected (every pair of locations needs an edge). This is not currently validated before running.
- Nearest Neighbour and 2-Opt are heuristics, so the result is a good route rather than a guaranteed optimal one.
- 2-Opt is O(n³) per pass as currently written, which limits how well it scales to large numbers of stops.

## Future Improvements

- Score each 2-Opt move using only the edges that change (O(1) instead of O(n)), reducing a pass to O(n²).
- Validate that the graph is fully connected before running.
- Try every node as the starting point and keep the best result.
- Compare against an exact brute-force solution on small inputs to measure how close the heuristic gets.
