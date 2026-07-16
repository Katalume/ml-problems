
def f1_score(y_true, y_pred):
    # TODO: count TP/FP/FN, compute precision and recall with zero-guards,
    # return the harmonic mean rounded to 4 decimals.
    return 0.0

def solve(payload):
    data = payload
    return f1_score(data["y_true"], data["y_pred"])
