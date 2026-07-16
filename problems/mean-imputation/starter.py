
def impute(X):
    # TODO: column means over non-null entries; all-null column -> 0.0.
    return X

def solve(payload):
    data = payload
    return impute(data["X"])
