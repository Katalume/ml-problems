
def solve(payload):
    data = payload
    x = data["series"]; n = len(x)
    m = sum(x)/n
    num = sum((x[t]-m)*(x[t+1]-m) for t in range(n-1))
    den = sum((x[t]-m)**2 for t in range(n-1))
    phi = num/den
    c = m*(1-phi)
    f = []
    prev = x[-1]
    for _ in range(data["h"]):
        prev = c + phi*prev
        f.append(round(prev,4))
    return {"phi": round(phi,4), "c": round(c,4), "forecasts": f}
