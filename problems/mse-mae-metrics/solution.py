
def metrics(y_true, y_pred):
    n = len(y_true)
    se = sum((t - p) ** 2 for t, p in zip(y_true, y_pred))
    ae = sum(abs(t - p) for t, p in zip(y_true, y_pred))
    return {"mse": round(se / n, 4), "mae": round(ae / n, 4)}

def solve(payload):
    data = payload
    return metrics(data["y_true"], data["y_pred"])
