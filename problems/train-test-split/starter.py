
def split(X, y, test_ratio):
    # TODO: n_test = max(1, floor(n * test_ratio)); last n_test rows are test.
    return {"X_train": X, "X_test": [], "y_train": y, "y_test": []}

def solve(payload):
    data = payload
    return split(data["X"], data["y"], data["test_ratio"])
