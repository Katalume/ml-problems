
def predict(X_train, y_train, X_test, k):
    # TODO: mean target of the k nearest (ties -> smaller train index).
    return []

def solve(payload):
    data = payload
    return predict(data["X_train"], data["y_train"], data["X_test"], data["k"])
