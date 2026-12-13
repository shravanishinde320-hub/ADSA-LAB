# Experiment 3: Prim's Algorithm for Smart City Network

## Aim
To implement Prim's Algorithm in Python to find the Minimum Spanning Tree (MST) of a weighted undirected graph representing a Smart City network.

## Description
Prim's Algorithm is a greedy algorithm used to find the Minimum Spanning Tree of a connected, weighted, undirected graph.

In this experiment, a smart city network is represented using a weighted graph. The algorithm connects all vertices with minimum total cost without forming cycles.

## Algorithm
1. Start with an initial vertex.
2. Mark the selected vertex as visited.
3. Find the minimum-weight edge connecting a visited vertex to an unvisited vertex.
4. Add the selected edge to the Minimum Spanning Tree.
5. Mark the new vertex as visited.
6. Repeat until all vertices are included.
7. Calculate the total MST cost.

## Features
- Finds the Minimum Spanning Tree.
- Uses a greedy approach.
- Connects all vertices with minimum total cost.
- Avoids cycles.
- Useful for network design and infrastructure planning.

## Time Complexity
For the adjacency matrix implementation: O(V²)

## Sample Output
```text
Minimum Spanning Tree:
Selected edges are displayed
Total cost: 16
```

## Conclusion
Prim's Algorithm was successfully implemented to compute the Minimum Spanning Tree of a weighted undirected graph representing a Smart City network. The algorithm selects edges to connect all nodes with minimum total cost.
