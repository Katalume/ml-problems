
def lag_features(series, lags):
    # TODO: rows for t in [max(lags), n); features in the given lag order.
    return {"X": [], "y": []}

def solve(payload):
    data = payload
    return lag_features(data["series"], data["lags"])
