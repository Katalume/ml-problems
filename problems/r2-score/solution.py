
def r2(y_true, y_pred):
    mean = sum(y_true) / len(y_true)
    ss_res = sum((t - p) ** 2 for t, p in zip(y_true, y_pred))
    ss_tot = sum((t - mean) ** 2 for t in y_true)
    return round(1 - ss_res / ss_tot, 4)

def solve(payload):
    data = payload
    return r2(data["y_true"], data["y_pred"])
