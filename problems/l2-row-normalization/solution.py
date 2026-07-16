import math

def normalize_rows(X):
    out = []
    for row in X:
        norm = math.sqrt(sum(v * v for v in row))
        out.append([round(v / norm, 4) if norm > 0 else 0.0 for v in row])
    return out

def solve(payload):
    data = payload
    return normalize_rows(data["X"])
