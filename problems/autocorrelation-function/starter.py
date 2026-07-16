
def acf(series, max_lag):
    # TODO: biased ACF - full variance sum in every denominator.
    return [1.0] * (max_lag + 1)

def solve(payload):
    data = payload
    return acf(data["series"], data["max_lag"])
