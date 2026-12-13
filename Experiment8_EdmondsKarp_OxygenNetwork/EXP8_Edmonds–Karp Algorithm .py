from collections import deque

# BFS to find an augmenting path
def bfs(graph, source, sink, parent):

    visited = [False] * len(graph)
    queue = deque([source])

    visited[source] = True
    parent[source] = -1

    while queue:

        u = queue.popleft()

        for v in range(len(graph)):

            if not visited[v] and graph[u][v] > 0:

                queue.append(v)
                parent[v] = u
                visited[v] = True

    return visited[sink]

# Edmonds-Karp Algorithm
def edmonds_karp(graph, source, sink):

    n = len(graph)

    # Create residual graph
    residual = [row[:] for row in graph]

    parent = [-1] * n
    max_flow = 0

    # Find augmenting paths
    while bfs(residual, source, sink, parent):

        path_flow = float('inf')
        v = sink

        # Find minimum capacity in the path
        while v != source:

            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u

        # Update residual capacities
        v = sink

        while v != source:

            u = parent[v]

            residual[u][v] -= path_flow
            residual[v][u] += path_flow

            v = u

        max_flow += path_flow

    return max_flow

# Main Program
vertices = int(input("Enter number of nodes: "))

graph = []

print("Enter oxygen capacity matrix:")

for i in range(vertices):
    row = list(map(int, input().split()))
    graph.append(row)

source, sink = map(
    int, input("Enter source and sink: ").split()
)

if (source < 0 or sink < 0 or
        source >= vertices or sink >= vertices or
        source == sink):
    print("Invalid source or sink.")

else:
    result = edmonds_karp(graph, source, sink)

    print("Maximum Oxygen Flow =", result)
