
def metrics(y_true, y_pred):
    # TODO: one pass; round only the final averages to 4 decimals.
    return {"mse": 0.0, "mae": 0.0}

def solve(payload):
    data = payload
    return metrics(data["y_true"], data["y_pred"])
