import math

def solve(payload):
    data = payload
    X = data["X"]; rows, cols = len(X), len(X[0])
    out = [[0.0]*cols for _ in range(rows)]
    for c in range(cols):
        m = max(abs(X[r][c]) for r in range(rows))
        for r in range(rows):
            out[r][c] = round(X[r][c]/m, 4) if m > 0 else 0.0
    return out
