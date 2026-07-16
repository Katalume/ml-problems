import json
import sys

def impute(X):
    rows, cols = len(X), len(X[0])
    out = [[0.0] * cols for _ in range(rows)]
    for c in range(cols):
        present = [X[r][c] for r in range(rows) if X[r][c] is not None]
        mean = sum(present) / len(present) if present else 0.0
        for r in range(rows):
            v = X[r][c] if X[r][c] is not None else mean
            out[r][c] = round(v, 4)
    return out

data = json.loads(sys.stdin.read())
print(json.dumps(impute(data["X"])))
