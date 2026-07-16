
def cluster(X, k):
    # TODO: single-linkage agglomerative clustering with the exact tie rules,
    # then renumber surviving clusters by their smallest member index.
    return [0] * len(X)

def solve(payload):
    data = payload
    return cluster(data["X"], data["k"])
