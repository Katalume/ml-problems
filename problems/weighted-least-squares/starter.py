
def wls(X, y, weights):
    # TODO: weighted normal equations with bias column; Gaussian elimination
    # with partial pivoting; round to 4 decimals.
    return [0.0] * (len(X[0]) + 1)

def solve(payload):
    data = payload
    return wls(data["X"], data["y"], data["weights"])
