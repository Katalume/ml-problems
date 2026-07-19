import math

def solve(payload):
    data = payload
    X = data["X"]; n = len(X)
    dist = [[math.dist(X[i], X[j]) for j in range(n)] for i in range(n)]
    clusters = [{i} for i in range(n)]
    while len(clusters) > data["k"]:
        best = None
        for a in range(len(clusters)):
            for b in range(a+1, len(clusters)):
                dmax = max(dist[i][j] for i in clusters[a] for j in clusters[b])
                la, lb = min(clusters[a]), min(clusters[b])
                key = (dmax, min(la,lb), max(la,lb))
                if best is None or key < best[0]:
                    best = (key, a, b)
        _, a, b = best
        clusters[a] |= clusters[b]; clusters.pop(b)
    order = sorted(range(len(clusters)), key=lambda i: min(clusters[i]))
    labels = [0]*n
    for newl, idx in enumerate(order):
        for p in clusters[idx]: labels[p] = newl
    return labels
