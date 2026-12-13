import math

# Currency Exchange Rates
# USD = 0, EUR = 1, GBP = 2

V = 3

edges = [
    (0, 1, 0.9),   # USD to EUR
    (1, 2, 0.8),   # EUR to GBP
    (2, 0, 1.5)    # GBP to USD
]

# Bellman-Ford Algorithm
def detect_arbitrage():

    # Convert exchange rates into weights
    graph = []

    for u, v, rate in edges:
        weight = -math.log(rate)
        graph.append((u, v, weight))

    # Initialize distances
    dist = [0] * V

    # Relax edges V-1 times
    for i in range(V - 1):
        for u, v, w in graph:

            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Check for negative weight cycle
    for u, v, w in graph:

        if dist[u] + w < dist[v]:
            print("Arbitrage opportunity detected!")
            return

    print("No arbitrage opportunity exists.")

# Main Program
detect_arbitrage()
