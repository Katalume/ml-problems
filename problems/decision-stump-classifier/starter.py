
def stump(X_train, y_train, X_test):
    # TODO: search (feature, midpoint) minimizing training error; leaf ties -> 0;
    # stump ties -> smaller feature then threshold.
    return {"feature": 0, "threshold": 0.0, "left": 0, "right": 1, "preds": []}

def solve(payload):
    data = payload
    return stump(data["X_train"], data["y_train"], data["X_test"])
