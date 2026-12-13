# Kruskal's Algorithm

# Find the parent of a vertex
def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]

# Union of two sets
def union(parent, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)

    if root_u != root_v:
        parent[root_v] = root_u
        return True

    return False

# Kruskal's Algorithm
def kruskal(V, edges):

    # Sort edges by weight
    edges.sort(key=lambda x: x[2])

    parent = list(range(V))

    total_weight = 0
    count = 0

    print("\nEdges in MST:")

    for u, v, weight in edges:

        if union(parent, u, v):
            print(u, "--", v, "==", weight)

            total_weight += weight
            count += 1

        if count == V - 1:
            break

    if count == V - 1:
        print("Total weight of MST:", total_weight)
    else:
        print("Graph is disconnected!")

# Main Program
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

edges = []

print("Enter edges (u v weight):")

for i in range(E):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

kruskal(V, edges)
