import math

def knn_impute(X, k):
    rows, cols = len(X), len(X[0])

    def dist(u, v):
        shared = [(X[u][c], X[v][c]) for c in range(cols)
                  if X[u][c] is not None and X[v][c] is not None]
        if not shared:
            return math.inf
        return math.sqrt(sum((a - b) ** 2 for a, b in shared) / len(shared))

    col_means = []
    for c in range(cols):
        present = [X[r][c] for r in range(rows) if X[r][c] is not None]
        col_means.append(sum(present) / len(present) if present else 0.0)

    out = [[round(v, 4) if v is not None else None for v in row] for row in X]
    for r in range(rows):
        for c in range(cols):
            if X[r][c] is not None:
                continue
            donors = sorted(
                (dist(r, u), u) for u in range(rows)
                if u != r and X[u][c] is not None
            )
            donors = [(d, u) for d, u in donors if d < math.inf][:k]
            if donors:
                out[r][c] = round(sum(X[u][c] for _, u in donors) / len(donors), 4)
            else:
                out[r][c] = round(col_means[c], 4)
    return out

def solve(payload):
    data = payload
    return knn_impute(data["X"], data["k"])
