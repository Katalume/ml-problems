import json
import sys

def cluster(X, k):
    # TODO: single-linkage agglomerative clustering with the exact tie rules,
    # then renumber surviving clusters by their smallest member index.
    return [0] * len(X)

data = json.loads(sys.stdin.read())
print(json.dumps(cluster(data["X"], data["k"])))
