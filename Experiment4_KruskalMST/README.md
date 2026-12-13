# Experiment 4: Kruskal's Algorithm for Minimum Spanning Tree

## Aim
To implement Kruskal's Algorithm in Python for constructing a Minimum Spanning Tree of a weighted undirected graph.

## Description
Kruskal's Algorithm is a greedy algorithm used to find the Minimum Spanning Tree (MST) of a weighted undirected graph.

It selects edges in increasing order of weight and uses the Disjoint Set (Union-Find) data structure to avoid cycles.

## Algorithm
1. Initialize each vertex as a separate set.
2. Sort all edges in increasing order of weight.
3. Select the edge with the minimum weight.
4. Check whether the selected edge forms a cycle.
5. If it does not form a cycle, add it to the MST.
6. Merge the two sets using Union-Find.
7. Repeat until V-1 edges are selected or all edges are processed.

## Features
- Finds the Minimum Spanning Tree.
- Uses a greedy approach.
- Sorts edges by weight.
- Uses Union-Find to detect cycles.
- Supports minimum spanning forest for disconnected graphs.

## Time Complexity
O(E log E), where E represents the number of edges.

## Conclusion
Kruskal's Algorithm was successfully implemented to compute the Minimum Spanning Tree of a weighted undirected graph. By sorting edges and using the Union-Find data structure, the algorithm constructs an acyclic graph with minimum total weight.
