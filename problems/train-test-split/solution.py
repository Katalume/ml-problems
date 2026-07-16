import math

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

def solve(payload):
    data = payload
    return split(data["X"], data["y"], data["test_ratio"])
