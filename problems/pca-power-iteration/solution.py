import json
import math
import sys

def first_component(X):
    n, d = len(X), len(X[0])
    means = [sum(row[j] for row in X) / n for j in range(d)]
    Xc = [[row[j] - means[j] for j in range(d)] for row in X]
    C = [[sum(Xc[i][a] * Xc[i][b] for i in range(n)) / n for b in range(d)] for a in range(d)]

    v = [1.0 / math.sqrt(d)] * d
    for _ in range(300):
        w = [sum(C[a][b] * v[b] for b in range(d)) for a in range(d)]
        norm = math.sqrt(sum(x * x for x in w))
        if norm == 0:
            break
        v = [x / norm for x in w]

    Cv = [sum(C[a][b] * v[b] for b in range(d)) for a in range(d)]
    lam = sum(v[a] * Cv[a] for a in range(d))

    pivot = max(range(d), key=lambda i: (abs(v[i]), -i))
    if v[pivot] < 0:
        v = [-x for x in v]
    return {"component": [round(x, 4) for x in v], "explained_variance": round(lam, 4)}

data = json.loads(sys.stdin.read())
print(json.dumps(first_component(data["X"])))
