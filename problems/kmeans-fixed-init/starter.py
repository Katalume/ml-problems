
def kmeans(X, centroids, iterations):
    # TODO: Lloyd's algorithm. Distance ties -> lower centroid index.
    # Empty cluster -> centroid stays. After the loop, assign once more.
    labels = [0] * len(X)
    return {"centroids": [[round(v, 4) for v in c] for c in centroids], "labels": labels}

def solve(payload):
    data = payload
    return kmeans(data["X"], data["initial_centroids"], data["iterations"])
