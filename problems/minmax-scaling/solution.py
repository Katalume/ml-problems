import json
import sys

def minmax_scale(X):
    rows, cols = len(X), len(X[0])
    out = [[0.0] * cols for _ in range(rows)]
    for c in range(cols):
        col = [X[r][c] for r in range(rows)]
        lo, hi = min(col), max(col)
        span = hi - lo
        for r in range(rows):
            out[r][c] = round((col[r] - lo) / span, 4) if span > 0 else 0.0
    return out

data = json.loads(sys.stdin.read())
print(json.dumps(minmax_scale(data["X"])))
