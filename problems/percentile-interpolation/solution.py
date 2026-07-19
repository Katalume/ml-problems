import math

def solve(payload):
    data = payload
    v = sorted(data["values"]); p = data["p"]
    r = p/100*(len(v)-1)
    lo = int(math.floor(r)); hi = int(math.ceil(r))
    val = v[lo] + (v[hi]-v[lo])*(r-lo)
    return round(val, 4)
