
def train(X, y, lr, lam, epochs):
    n, d = len(X), len(X[0])
    w, b = [0.0] * d, 0.0
    for _ in range(epochs):
        gw = [lam * w[j] for j in range(d)]
        gb = 0.0
        for xi, yi in zip(X, y):
            if yi * (sum(wj * xj for wj, xj in zip(w, xi)) + b) < 1:
                for j in range(d):
                    gw[j] -= yi * xi[j] / n
                gb -= yi / n
        for j in range(d):
            w[j] -= lr * gw[j]
        b -= lr * gb
    preds = [1 if sum(wj * xj for wj, xj in zip(w, xi)) + b >= 0 else -1 for xi in X]
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4), "preds": preds}

def solve(payload):
    data = payload
    return train(data["X"], data["y"], data["lr"], data["lam"], data["epochs"])
