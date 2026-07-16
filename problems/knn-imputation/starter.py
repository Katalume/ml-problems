
def knn_impute(X, k):
    # TODO: scaled distance over co-observed columns; k nearest donors
    # (ties -> smaller row); fallback to column mean.
    return X

def solve(payload):
    data = payload
    return knn_impute(data["X"], data["k"])
