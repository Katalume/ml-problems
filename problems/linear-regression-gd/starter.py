import json
import sys

def fit(X, y, lr, epochs):
    w, b = 0.0, 0.0
    # TODO: full-batch gradient descent on MSE. Compute BOTH gradients from the
    # current (pre-update) parameters each epoch.
    return {"b": round(b, 4), "w": round(w, 4)}

data = json.loads(sys.stdin.read())
print(json.dumps(fit(data["X"], data["y"], data["lr"], data["epochs"])))
