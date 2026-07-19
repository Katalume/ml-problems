import math

def solve(payload):
    data = payload
    n = data["n"]
    nt = max(1, math.floor(n*data["test_ratio"]))
    nv = max(1, math.floor(n*data["val_ratio"]))
    idx = list(range(n))
    return {"train": idx[:n-nv-nt], "val": idx[n-nv-nt:n-nt], "test": idx[n-nt:]}
