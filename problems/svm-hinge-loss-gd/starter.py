
def train(X, y, lr, lam, epochs):
    w, b = [0.0] * len(X[0]), 0.0
    # TODO: full-batch subgradient descent; violators y*(w.x+b) < 1 strict;
    # bias unregularized; predict with >= 0 -> +1.
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4), "preds": []}

def solve(payload):
    data = payload
    return train(data["X"], data["y"], data["lr"], data["lam"], data["epochs"])
