
def lag_features(series, lags):
    start = max(lags)
    X, y = [], []
    for t in range(start, len(series)):
        X.append([series[t - lag] for lag in lags])
        y.append(series[t])
    return {"X": X, "y": y}

def solve(payload):
    data = payload
    return lag_features(data["series"], data["lags"])
