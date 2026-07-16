
def r2(y_true, y_pred):
    # TODO: 1 - SS_res / SS_tot, SS_tot around the mean of y_true.
    return 0.0

def solve(payload):
    data = payload
    return r2(data["y_true"], data["y_pred"])
