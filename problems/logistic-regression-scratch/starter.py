import json
import sys

def train(X, y, lr, epochs):
    d = len(X[0])
    w, b = [0.0] * d, 0.0
    # TODO: full-batch GD on log-loss; sigmoid with z clipped to [-60, 60];
    # final preds use p >= 0.5 -> 1.
    preds = [0] * len(X)
    return {"weights": [round(v, 4) for v in w], "b": round(b, 4), "preds": preds}

data = json.loads(sys.stdin.read())
print(json.dumps(train(data["X"], data["y"], data["lr"], data["epochs"])))
