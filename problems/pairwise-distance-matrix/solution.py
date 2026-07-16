import math

def distances(X):
    n = len(X)
    D = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = round(math.dist(X[i], X[j]), 4)
            D[i][j] = D[j][i] = d
    return D

def solve(payload):
    data = payload
    return distances(data["X"])
