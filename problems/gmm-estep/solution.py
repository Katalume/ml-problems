import math

def solve(payload):
    data = payload
    def pdf(x, m, v):
        return math.exp(-(x-m)**2/(2*v)) / math.sqrt(2*math.pi*v)
    out = []
    for x in data["x"]:
        p0 = data["weights"][0]*pdf(x, data["mu"][0], data["var"][0])
        p1 = data["weights"][1]*pdf(x, data["mu"][1], data["var"][1])
        out.append(round(p1/(p0+p1), 4))
    return out
