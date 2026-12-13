# 0/1 Knapsack using Dynamic Programming

def knapsack(W, weights, values, n):

    # Create DP table
    dp = [[0 for w in range(W + 1)]
          for i in range(n + 1)]

    # Fill DP table
    for i in range(1, n + 1):

        for w in range(1, W + 1):

            if weights[i - 1] <= w:

                dp[i][w] = max(
                    values[i - 1] +
                    dp[i - 1][w - weights[i - 1]],

                    dp[i - 1][w]
                )

            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][W]

# Main Program
n = int(input("Enter number of items: "))

print("Enter weights of items:")
weights = list(map(int, input().split()))

print("Enter values of items:")
values = list(map(int, input().split()))

W = int(input("Enter knapsack capacity: "))

if n <= 0 or len(weights) != n or len(values) != n:
    print("Invalid input.")

elif W < 0 or any(weight <= 0 for weight in weights):
    print("Invalid weight or capacity.")

else:
    max_profit = knapsack(W, weights, values, n)

    print("Maximum profit =", max_profit)
