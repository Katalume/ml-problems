import math

def solve(payload):
    data = payload
    X, y = data["X"], data["y"]; n = len(X)
    nn = []
    for i in range(n):
        best, bd = None, None
        for j in range(n):
            if j == i: continue
            d = math.dist(X[i], X[j])
            if bd is None or d < bd or (d == bd and j < best):
                best, bd = j, d
        nn.append(best)
    out = []
    for i in range(n):
        j = nn[i]
        if j > i and nn[j] == i and y[i] != y[j]:
            out.append([i, j])
    return sorted(out)
