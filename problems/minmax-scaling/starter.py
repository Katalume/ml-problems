
def minmax_scale(X):
    # TODO: per column, (x - min) / (max - min); constant columns -> 0.0.
    # Round every value to 4 decimals.
    return X

def solve(payload):
    data = payload
    return minmax_scale(data["X"])
