# Travelling Salesman Problem using Dynamic Programming

INF = float('inf')
def tsp(dist, n):

    # Total number of subsets
    size = 1 << n

    # Initialize DP table
    dp = [[INF] * n for _ in range(size)]

    # Start from city 0
    dp[1][0] = 0

    # Visit all possible subsets
    for mask in range(size):

        for u in range(n):
            if mask & (1 << u):
                if dp[mask][u] == INF:
                    continue

                # Visit an unvisited city
                for v in range(n):
                    if not (mask & (1 << v)):
                        newMask = mask | (1 << v)

                        newCost = dp[mask][u] + dist[u][v]

                        if newCost < dp[newMask][v]:
                            dp[newMask][v] = newCost

    # All cities have been visited
    fullMask = size - 1

    # Return to starting city
    answer = INF
    for i in range(1, n):
        cost = dp[fullMask][i] + dist[i][0]
        if cost < answer:
            answer = cost
    return answer

# Main Program
n = int(input("Enter number of cities: "))
print("Enter cost matrix:")
dist = []
for i in range(n):
    row = list(map(int, input().split()))
    dist.append(row)
result = tsp(dist, n)
print("\nMinimum travelling cost =", result)
