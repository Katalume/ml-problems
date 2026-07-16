
def distances(X):
    # TODO: full symmetric Euclidean matrix, round entries to 4 decimals.
    n = len(X)
    return [[0.0] * n for _ in range(n)]

def solve(payload):
    data = payload
    return distances(data["X"])
