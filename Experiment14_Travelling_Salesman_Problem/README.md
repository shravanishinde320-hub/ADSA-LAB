# Experiment 14: Travelling Salesman Problem Using Dynamic Programming

## Aim
To implement the Travelling Salesman Problem (TSP) using Dynamic Programming in Python to find the minimum cost tour that visits each city exactly once and returns to the starting city.

## Description
The Travelling Salesman Problem is a classic NP-hard problem in computer science. Given a set of cities and the distances between them, the objective is to find the shortest possible route that visits every city exactly once and returns to the starting city.

This experiment uses Dynamic Programming with the Held-Karp approach and bitmasking to store intermediate results.

## Algorithm
1. Represent city distances using a cost matrix.
2. Initialize the DP table.
3. Start from city 0.
4. Use a bitmask to represent the visited cities.
5. Calculate the minimum cost of reaching each unvisited city.
6. Store intermediate results in the DP table.
7. After visiting all cities, calculate the cost of returning to the starting city.
8. Display the minimum travelling cost.

## Features
- Solves the Travelling Salesman Problem.
- Uses Dynamic Programming.
- Uses bitmasking to represent visited cities.
- Finds the minimum cost Hamiltonian cycle.
- Demonstrates route planning and optimization.

## Time Complexity
O(n² × 2ⁿ)

## Sample Output
```text
Minimum travelling cost: 80
```

## Conclusion
The Travelling Salesman Problem was successfully implemented using Dynamic Programming. The DP-based approach reduces repeated computations compared to brute-force methods and calculates the minimum travelling cost for a small number of cities.
