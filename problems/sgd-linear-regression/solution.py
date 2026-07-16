
def sgd(X, y, lr, epochs):
    d = len(X[0])
    w, b = [0.0] * d, 0.0
    for _ in range(epochs):
        for xi, yi in zip(X, y):
            r = sum(wj * xj for wj, xj in zip(w, xi)) + b - yi
            for j in range(d):
                w[j] -= lr * 2 * r * xi[j]
            b -= lr * 2 * r
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4)}

def solve(payload):
    data = payload
    return sgd(data["X"], data["y"], data["lr"], data["epochs"])
