# Experiment 7: Maximum Flow and Minimum Cut using Ford-Fulkerson Algorithm

## Aim
To implement the Ford-Fulkerson algorithm in Python to calculate the maximum flow in a flow network and understand the concept of minimum cut.

## Description
The Ford-Fulkerson algorithm is used to calculate the maximum possible flow from a source vertex to a sink vertex in a flow network.

The network is represented using vertices and edges with capacity values. The algorithm finds augmenting paths and updates the residual graph until no more augmenting paths are available.

## Algorithm
1. Initialize the maximum flow to zero.
2. Create a residual graph using the original capacity matrix.
3. Find an augmenting path from source to sink.
4. Find the minimum residual capacity along the path.
5. Update the residual capacities.
6. Add the path flow to the total maximum flow.
7. Repeat until no augmenting path exists.
8. Display the maximum flow and minimum cut information.

## Features
- Calculates maximum flow in a network.
- Uses residual graph concepts.
- Finds augmenting paths.
- Updates edge capacities.
- Demonstrates network flow optimization.

## Time Complexity
Depends on the path-selection method. For the Edmonds-Karp implementation using BFS: O(V × E²).

## Sample Output
```text
Maximum Flow: 23
```

## Conclusion
The Ford-Fulkerson method was successfully implemented to calculate the maximum flow in a network. The experiment demonstrates network flow models, graph traversal, residual networks, and practical optimization problems in networking and resource allocation.
