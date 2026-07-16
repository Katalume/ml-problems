import math

def standardize(X):
    rows, cols = len(X), len(X[0])
    out = [[0.0] * cols for _ in range(rows)]
    for c in range(cols):
        col = [X[r][c] for r in range(rows)]
        mean = sum(col) / rows
        std = math.sqrt(sum((v - mean) ** 2 for v in col) / rows)
        for r in range(rows):
            out[r][c] = round((col[r] - mean) / std, 4) if std > 0 else 0.0
    return out

def solve(payload):
    data = payload
    return standardize(data["X"])
