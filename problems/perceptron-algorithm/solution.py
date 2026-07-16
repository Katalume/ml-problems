import json
import sys

def train(X, y, lr, epochs):
    d = len(X[0])
    w, b = [0.0] * d, 0.0
    for _ in range(epochs):
        for xi, yi in zip(X, y):
            if yi * (sum(wj * xj for wj, xj in zip(w, xi)) + b) <= 0:
                for j in range(d):
                    w[j] += lr * yi * xi[j]
                b += lr * yi
    preds = [1 if sum(wj * xj for wj, xj in zip(w, xi)) + b >= 0 else -1 for xi in X]
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4), "preds": preds}

data = json.loads(sys.stdin.read())
print(json.dumps(train(data["X"], data["y"], data["lr"], data["epochs"])))
