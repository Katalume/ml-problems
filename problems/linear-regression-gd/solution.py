import json
import sys

def fit(X, y, lr, epochs):
    w, b = 0.0, 0.0
    n = len(X)
    for _ in range(epochs):
        dw = 0.0
        db = 0.0
        for xi, yi in zip(X, y):
            r = (w * xi + b) - yi
            dw += r * xi
            db += r
        w -= lr * (2.0 / n) * dw
        b -= lr * (2.0 / n) * db
    return {"b": round(b, 4), "w": round(w, 4)}

data = json.loads(sys.stdin.read())
print(json.dumps(fit(data["X"], data["y"], data["lr"], data["epochs"])))
