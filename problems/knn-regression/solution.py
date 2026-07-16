import math

def predict(X_train, y_train, X_test, k):
    preds = []
    for q in X_test:
        order = sorted((math.dist(q, x), i) for i, x in enumerate(X_train))
        preds.append(round(sum(y_train[i] for _, i in order[:k]) / k, 4))
    return preds

def solve(payload):
    data = payload
    return predict(data["X_train"], data["y_train"], data["X_test"], data["k"])
