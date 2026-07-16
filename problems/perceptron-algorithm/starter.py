import json
import sys

def train(X, y, lr, epochs):
    d = len(X[0])
    w, b = [0.0] * d, 0.0
    # TODO: in-order sweeps; update on y*(w.x+b) <= 0; predict with >= 0 -> +1.
    preds = [1] * len(X)
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4), "preds": preds}

data = json.loads(sys.stdin.read())
print(json.dumps(train(data["X"], data["y"], data["lr"], data["epochs"])))
