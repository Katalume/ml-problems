import json
import math
import sys

def split(X, y, test_ratio):
    n = len(X)
    n_test = max(1, math.floor(n * test_ratio))
    cut = n - n_test
    return {
        "X_train": X[:cut],
        "X_test": X[cut:],
        "y_train": y[:cut],
        "y_test": y[cut:],
    }

data = json.loads(sys.stdin.read())
print(json.dumps(split(data["X"], data["y"], data["test_ratio"])))
