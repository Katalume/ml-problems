import math
import random

def solve(payload):
    data = payload
    rng = random.Random(data["seed"])
    v = data["values"]; n = len(v)
    means = []
    for _ in range(data["n_boot"]):
        s = sum(v[rng.randrange(n)] for _ in range(n))
        means.append(s/n)
    ms = sorted(means)
    def pct(p):
        r = p/100*(len(ms)-1); lo = int(math.floor(r)); hi = int(math.ceil(r))
        return ms[lo] + (ms[hi]-ms[lo])*(r-lo)
    return {"mean": round(sum(means)/len(means),4), "low": round(pct(2.5),4), "high": round(pct(97.5),4)}
