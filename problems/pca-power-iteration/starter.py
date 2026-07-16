import json
import sys

def first_component(X):
    # TODO:
    # 1) center columns  2) C = X_c^T X_c / n  3) v0 = ones/sqrt(d)
    # 4) 300 power steps with L2 renormalization  5) lam = v^T C v
    # 6) sign: largest-|v| entry (ties -> lower index) must be positive.
    d = len(X[0])
    return {"component": [0.0] * d, "explained_variance": 0.0}

data = json.loads(sys.stdin.read())
print(json.dumps(first_component(data["X"])))
