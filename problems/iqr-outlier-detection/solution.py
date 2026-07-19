import math

def solve(payload):
    data = payload
    v = sorted(data["values"]); n = len(v)
    def pct(p):
        r = p/100*(n-1); lo=int(math.floor(r)); hi=int(math.ceil(r))
        return v[lo] + (v[hi]-v[lo])*(r-lo)
    q1, q3 = pct(25), pct(75); iqr = q3-q1
    low, high = q1-1.5*iqr, q3+1.5*iqr
    return {"low": round(low,4), "high": round(high,4),
            "outliers": [round(x,4) for x in v if x < low or x > high]}
