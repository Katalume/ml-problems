
def multiclass_f1(y_true, y_pred, k):
    # TODO: one-vs-rest counts per class; macro over ALL k classes; micro pooled.
    return {"macro": 0.0, "micro": 0.0, "per_class": [0.0] * k}

def solve(payload):
    data = payload
    return multiclass_f1(data["y_true"], data["y_pred"], data["num_classes"])
