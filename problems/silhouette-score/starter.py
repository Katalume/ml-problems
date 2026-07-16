
def silhouette(X, labels):
    # TODO: a = intra mean (excl. self), b = min foreign mean, s = (b-a)/max(a,b).
    return 0.0

def solve(payload):
    data = payload
    return silhouette(data["X"], data["labels"])
