
def standardize(X):
    # TODO: per column, z = (x - mean) / population_std, constant columns -> 0.0.
    # Round every value to 4 decimals.
    return X

def solve(payload):
    data = payload
    return standardize(data["X"])
