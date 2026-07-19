import math

def solve(payload):
    data = payload
    X = data["X"]; rows, cols = len(X), len(X[0])
    out = [[0.0]*cols for _ in range(rows)]
    for c in range(cols):
        v = sorted(X[r][c] for r in range(rows)); n = len(v)
        def pct(p):
            r_ = p/100*(n-1); lo=int(math.floor(r_)); hi=int(math.ceil(r_))
            return v[lo] + (v[hi]-v[lo])*(r_-lo)
        med, iqr = pct(50), pct(75)-pct(25)
        for r in range(rows):
            out[r][c] = round((X[r][c]-med)/iqr, 4) if iqr > 0 else 0.0
    return out
