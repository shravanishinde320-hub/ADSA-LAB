# Experiment 9: 0/1 Knapsack Problem using Dynamic Programming

## Aim
To implement the 0/1 Knapsack problem using Dynamic Programming in Python to determine the maximum achievable profit without exceeding the given knapsack capacity.

## Description
The 0/1 Knapsack problem is an optimization problem in which each item has a weight and a profit (value). A knapsack has a fixed capacity, and each item can either be selected once or not selected.

Dynamic Programming is used to find the maximum profit by storing the results of overlapping subproblems in a table.

## Algorithm
1. Create a DP table of size (n+1) × (W+1).
2. Initialize the first row and first column with zero.
3. Consider each item and each possible capacity.
4. If the item's weight is less than or equal to the current capacity, calculate the maximum of:
   - Including the item.
   - Excluding the item.
5. Otherwise, exclude the item.
6. Return the final DP table value as the maximum profit.

## Features
- Solves the 0/1 Knapsack optimization problem.
- Uses Dynamic Programming.
- Calculates maximum achievable profit.
- Ensures the capacity constraint is not exceeded.
- Demonstrates optimal resource allocation.

## Time Complexity
O(n × W)

## Conclusion
The 0/1 Knapsack problem was successfully implemented using Dynamic Programming. The approach stores intermediate results to avoid repeated calculations and determines the maximum profit for a given set of items and capacity.
