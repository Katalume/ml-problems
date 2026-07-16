
def acf(series, max_lag):
    n = len(series)
    m = sum(series) / n
    dev = [x - m for x in series]
    denom = sum(v * v for v in dev)
    out = []
    for k in range(max_lag + 1):
        num = sum(dev[t] * dev[t + k] for t in range(n - k))
        out.append(round(num / denom, 4))
    return out

def solve(payload):
    data = payload
    return acf(data["series"], data["max_lag"])
