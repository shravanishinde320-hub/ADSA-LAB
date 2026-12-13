# Dijkstra's Algorithm

# Graph representation using adjacency matrix
graph = [
    [0, 4, 1, 0, 0],
    [4, 0, 2, 5, 0],
    [1, 2, 0, 8, 10],
    [0, 5, 8, 0, 2],
    [0, 0, 10, 2, 0]
]

V = len(graph)

def dijkstra(graph, source):

    dist = [float('inf')] * V
    visited = [False] * V

    dist[source] = 0

    for count in range(V):

        # Find minimum distance vertex
        u = -1

        for i in range(V):
            if not visited[i] and (u == -1 or dist[i] < dist[u]):
                u = i

        # Stop if remaining vertices are unreachable
        if dist[u] == float('inf'):
            break

        visited[u] = True

        # Update adjacent vertices
        for v in range(V):

            if (graph[u][v] > 0 and
                not visited[v] and
                dist[u] + graph[u][v] < dist[v]):

                dist[v] = dist[u] + graph[u][v]

    # Display shortest distances
    print("\nVertex\tDistance from Source", source)

    for i in range(V):
        if dist[i] == float('inf'):
            print(i, "\tUnreachable")
        else:
            print(i, "\t", dist[i])

# Main Program
source = int(input("Enter source vertex (0 to 4): "))

if 0 <= source < V:
    dijkstra(graph, source)
else:
    print("Invalid source vertex!")
