import json
import math
import sys

def cluster(X, k):
    n = len(X)
    dist = [[math.dist(X[i], X[j]) for j in range(n)] for i in range(n)]
    clusters = [{i} for i in range(n)]
    while len(clusters) > k:
        best = None  # (distance, min_low, other_low, ia, ib)
        for a in range(len(clusters)):
            for b in range(a + 1, len(clusters)):
                d = min(dist[i][j] for i in clusters[a] for j in clusters[b])
                la, lb = min(clusters[a]), min(clusters[b])
                key = (d, min(la, lb), max(la, lb))
                if best is None or key < best[0]:
                    best = (key, a, b)
        _, a, b = best
        clusters[a] |= clusters[b]
        clusters.pop(b)
    order = sorted(range(len(clusters)), key=lambda i: min(clusters[i]))
    labels = [0] * n
    for new_label, idx in enumerate(order):
        for point in clusters[idx]:
            labels[point] = new_label
    return labels

data = json.loads(sys.stdin.read())
print(json.dumps(cluster(data["X"], data["k"])))
