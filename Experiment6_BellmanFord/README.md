# Experiment 6: Currency Exchange Arbitrage Detection using Bellman-Ford Algorithm

## Aim
To implement the Bellman-Ford algorithm in Python to detect currency exchange arbitrage opportunities by modeling exchange rates as a weighted graph and identifying negative weight cycles.

## Description
Currency arbitrage occurs when a person exchanges one currency through a sequence of other currencies and returns to the original currency with more value than initially invested.

In this experiment, currencies are represented as vertices and exchange rates as directed edges. The negative logarithm of exchange rates is used to convert multiplication into addition. Bellman-Ford is then used to detect negative weight cycles.

## Algorithm
1. Represent currencies as vertices.
2. Represent exchange rates as directed edges.
3. Convert exchange rates into weights using -log(rate).
4. Initialize the distance values.
5. Relax all edges V-1 times.
6. Check for any further possible relaxation.
7. If a negative weight cycle exists, report an arbitrage opportunity.

## Features
- Detects currency exchange arbitrage.
- Uses a weighted directed graph.
- Applies logarithmic transformation.
- Detects negative weight cycles.
- Demonstrates a financial application of graph algorithms.

## Time Complexity
O(V × E)

## Sample Output
```text
Arbitrage opportunity detected!
```

## Conclusion
The Bellman-Ford algorithm was successfully implemented to detect currency exchange arbitrage opportunities. By transforming exchange rates using logarithmic conversion and modeling them as a weighted directed graph, the algorithm identifies negative cycles corresponding to profitable arbitrage paths.
