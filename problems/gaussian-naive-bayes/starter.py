
def predict(X_train, y_train, X_test):
    # TODO: per-class means + population variances (floor 1e-9), log priors,
    # classify by max log-joint; ties -> smaller class index.
    return [0] * len(X_test)

def solve(payload):
    data = payload
    return predict(data["X_train"], data["y_train"], data["X_test"])
