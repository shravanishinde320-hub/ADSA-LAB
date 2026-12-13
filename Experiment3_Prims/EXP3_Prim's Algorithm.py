# Prim's Algorithm

V = 5

# Adjacency Matrix
graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

def prim_mst(graph):
    key = [float('inf')] * V
    parent = [-1] * V
    visited = [False] * V

    key[0] = 0

    for count in range(V):

        # Find minimum key vertex
        u = -1
        for i in range(V):
            if not visited[i] and (u == -1 or key[i] < key[u]):
                u = i

        visited[u] = True

        # Update adjacent vertices
        for v in range(V):
            if (graph[u][v] != 0 and
                not visited[v] and
                graph[u][v] < key[v]):

                key[v] = graph[u][v]
                parent[v] = u

    # Display MST
    total_cost = 0

    print("\nEdge\tWeight")

    for i in range(1, V):
        print(parent[i], "-", i, "\t", graph[i][parent[i]])
        total_cost += graph[i][parent[i]]

    print("Total cost of MST:", total_cost)

# Main Program
prim_mst(graph)
