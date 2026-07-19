import math

def solve(payload):
    data = payload
    v = data["values"]; n = len(v)
    mu = sum(v)/n
    sd = math.sqrt(sum((x-mu)**2 for x in v)/n)
    z = [(x-mu)/sd for x in v]
    order = sorted(range(n), key=lambda i: (-abs(z[i]), i))[:data["top_k"]]
    return {"indices": order, "zscores": [round(z[i],4) for i in order]}
