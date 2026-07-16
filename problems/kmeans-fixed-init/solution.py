import json
import math
import sys

def nearest(point, centroids):
    best, best_d = 0, float("inf")
    for i, c in enumerate(centroids):
        d = math.dist(point, c)
        if d < best_d:
            best, best_d = i, d
    return best

def kmeans(X, centroids, iterations):
    k, dims = len(centroids), len(centroids[0])
    centroids = [list(c) for c in centroids]
    labels = [0] * len(X)
    for _ in range(iterations):
        labels = [nearest(p, centroids) for p in X]
        sums = [[0.0] * dims for _ in range(k)]
        counts = [0] * k
        for p, lab in zip(X, labels):
            counts[lab] += 1
            for j in range(dims):
                sums[lab][j] += p[j]
        for i in range(k):
            if counts[i]:
                centroids[i] = [s / counts[i] for s in sums[i]]
    labels = [nearest(p, centroids) for p in X]
    return {"centroids": [[round(v, 4) for v in c] for c in centroids], "labels": labels}

data = json.loads(sys.stdin.read())
print(json.dumps(kmeans(data["X"], data["initial_centroids"], data["iterations"])))
