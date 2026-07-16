import math

def farthest_first(X, k, start_index):
    n = len(X)
    chosen = [start_index]
    nearest = [math.dist(X[i], X[start_index]) for i in range(n)]
    while len(chosen) < k:
        best, best_d = 0, -1.0
        for i in range(n):
            if nearest[i] > best_d:
                best, best_d = i, nearest[i]
        chosen.append(best)
        for i in range(n):
            d = math.dist(X[i], X[best])
            if d < nearest[i]:
                nearest[i] = d
    return chosen

def solve(payload):
    data = payload
    return farthest_first(data["X"], data["k"], data["start_index"])
