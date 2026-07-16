import json
import sys

def metrics(y_true, y_pred):
    # TODO: one pass; round only the final averages to 4 decimals.
    return {"mse": 0.0, "mae": 0.0}

data = json.loads(sys.stdin.read())
print(json.dumps(metrics(data["y_true"], data["y_pred"])))
