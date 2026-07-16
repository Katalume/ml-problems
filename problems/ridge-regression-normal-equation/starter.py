
def ridge(X, y, alpha):
    # TODO: Z = [1 | X]; solve (Z^T Z + alpha I) beta = Z^T y with Gaussian
    # elimination + partial pivoting. Return beta rounded to 4 decimals.
    return [0.0] * (len(X[0]) + 1)

def solve(payload):
    data = payload
    return ridge(data["X"], data["y"], data["alpha"])
