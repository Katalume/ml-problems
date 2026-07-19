import math

def solve(payload):
    data = payload
    ts = data["timestamps"]; n = len(ts)
    order = sorted(range(n), key=lambda k: (ts[k], k))
    nt = max(1, math.floor(n*data["test_ratio"]))
    return {"train": order[:n-nt], "test": order[n-nt:]}
