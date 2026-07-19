
def solve(payload):
    data = payload
    x = data["series"]; a = data["alpha"]
    s = [float(x[0])]
    for v in x[1:]:
        s.append(a*v + (1-a)*s[-1])
    return {"smoothed": [round(v,4) for v in s], "forecast": round(s[-1],4)}
