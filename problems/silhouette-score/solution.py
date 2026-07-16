import math
from collections import defaultdict

def silhouette(X, labels):
    n = len(X)
    groups = defaultdict(list)
    for i, c in enumerate(labels):
        groups[c].append(i)
    D = [[math.dist(X[i], X[j]) for j in range(n)] for i in range(n)]
    total = 0.0
    for i in range(n):
        own = labels[i]
        a = sum(D[i][j] for j in groups[own] if j != i) / (len(groups[own]) - 1)
        b = min(sum(D[i][j] for j in groups[c]) / len(groups[c])
                for c in groups if c != own)
        total += (b - a) / max(a, b)
    return round(total / n, 4)

def solve(payload):
    data = payload
    return silhouette(data["X"], data["labels"])
