
def sgd(X, y, lr, epochs):
    w, b = [0.0] * len(X[0]), 0.0
    # TODO: per-sample updates in order; residual computed before updating.
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4)}

def solve(payload):
    data = payload
    return sgd(data["X"], data["y"], data["lr"], data["epochs"])
