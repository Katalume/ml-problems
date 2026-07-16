import json
import math
import sys

def sigmoid(z):
    z = max(-60.0, min(60.0, z))
    return 1.0 / (1.0 + math.exp(-z))

def train(X, y, lr, epochs):
    n, d = len(X), len(X[0])
    w, b = [0.0] * d, 0.0
    for _ in range(epochs):
        gw = [0.0] * d
        gb = 0.0
        for xi, yi in zip(X, y):
            p = sigmoid(sum(wj * xj for wj, xj in zip(w, xi)) + b)
            err = p - yi
            for j in range(d):
                gw[j] += err * xi[j]
            gb += err
        for j in range(d):
            w[j] -= lr * gw[j] / n
        b -= lr * gb / n
    preds = [1 if sigmoid(sum(wj * xj for wj, xj in zip(w, xi)) + b) >= 0.5 else 0 for xi in X]
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4), "preds": preds}

data = json.loads(sys.stdin.read())
print(json.dumps(train(data["X"], data["y"], data["lr"], data["epochs"])))
