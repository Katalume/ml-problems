import math

def solve(payload):
    data = payload
    y, ps = data["y_true"], data["probs"]
    tot = 0.0
    for t, p in zip(y, ps):
        p = min(max(p, 1e-15), 1-1e-15)
        tot += t*math.log(p) + (1-t)*math.log(1-p)
    return round(-tot/len(y), 4)
