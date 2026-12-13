# Experiment 5: Dijkstra's Algorithm for GPS / Shortest Path

## Aim
To implement Dijkstra's Algorithm in Python for finding the shortest paths from a source node to all other nodes in a weighted graph.

## Description
Dijkstra's Algorithm is a greedy algorithm used to find the shortest path from a single source vertex to all other vertices in a weighted graph with non-negative edge weights.

In this experiment, a weighted graph represents a simplified GPS-based network of locations and roads.

## Algorithm
1. Initialize the distance of all vertices to infinity.
2. Set the source vertex distance to zero.
3. Select the unvisited vertex with the minimum distance.
4. Mark the selected vertex as visited.
5. Update the distances of its adjacent vertices.
6. Repeat until all vertices are processed.
7. Display the shortest distances from the source vertex.

## Features
- Calculates shortest path distances.
- Uses a weighted graph.
- Supports non-negative edge weights.
- Useful for GPS and route planning.

## Time Complexity
O(V²) for the adjacency matrix implementation.

## Sample Output
```text
Vertex     Distance from Source 0
0          0
1          3
2          1
3          7
4          9
```

## Conclusion
Dijkstra's Algorithm was successfully implemented to calculate the shortest path distances from a source vertex to other vertices in a weighted graph. The experiment demonstrates the practical application of graph algorithms in GPS navigation and network routing.
