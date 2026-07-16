import json
import sys

def ridge(X, y, alpha):
    # TODO: Z = [1 | X]; solve (Z^T Z + alpha I) beta = Z^T y with Gaussian
    # elimination + partial pivoting. Return beta rounded to 4 decimals.
    return [0.0] * (len(X[0]) + 1)

data = json.loads(sys.stdin.read())
print(json.dumps(ridge(data["X"], data["y"], data["alpha"])))
