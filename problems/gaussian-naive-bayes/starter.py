import json
import sys

def predict(X_train, y_train, X_test):
    # TODO: per-class means + population variances (floor 1e-9), log priors,
    # classify by max log-joint; ties -> smaller class index.
    return [0] * len(X_test)

data = json.loads(sys.stdin.read())
print(json.dumps(predict(data["X_train"], data["y_train"], data["X_test"])))
