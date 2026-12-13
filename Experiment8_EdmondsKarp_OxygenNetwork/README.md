# Experiment 8: Edmonds-Karp Algorithm for Oxygen Supply Network Optimization

## Aim
To implement the Edmonds-Karp algorithm in Python to compute the maximum flow in an oxygen supply network, ensuring optimal distribution of oxygen from supply sources to demand centers under capacity constraints.

## Description
An oxygen supply system can be represented as a flow network in which vertices represent oxygen plants, storage units, or hospitals, and edges represent pipelines or transportation routes.

The Edmonds-Karp algorithm is a BFS-based implementation of Ford-Fulkerson. It finds the shortest augmenting path in terms of the number of edges and calculates the maximum possible flow.

## Algorithm
1. Initialize the maximum flow to zero.
2. Create a residual graph.
3. Use BFS to find an augmenting path from source to sink.
4. Find the minimum residual capacity along the path.
5. Update the residual capacities.
6. Add the path flow to the total flow.
7. Repeat until BFS cannot find another augmenting path.
8. Return the maximum flow.

## Features
- Models an oxygen supply network.
- Uses BFS to find augmenting paths.
- Calculates maximum flow.
- Handles capacity constraints.
- Uses a residual graph.
- Demonstrates a real-world resource distribution problem.

## Time Complexity
O(V × E²)

## Sample Output
```text
Maximum Oxygen Flow: 19
```

## Conclusion
The Edmonds-Karp algorithm was successfully implemented to calculate the maximum oxygen flow in a supply network. The experiment demonstrates the importance of maximum-flow algorithms in efficient resource distribution and critical infrastructure systems.
