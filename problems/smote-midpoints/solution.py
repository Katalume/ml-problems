import math

def solve(payload):
    data = payload
    X, y = data["X"], data["y"]
    minority = [i for i, c in enumerate(y) if c == 1]
    out = []
    for i in minority:
        best, bd = None, None
        for j in minority:
            if j == i: continue
            d = math.dist(X[i], X[j])
            if bd is None or d < bd or (d == bd and j < best):
                best, bd = j, d
        out.append([round((a+b)/2, 4) for a, b in zip(X[i], X[best])])
    return out
