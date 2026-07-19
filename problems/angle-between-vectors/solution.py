import math

def solve(payload):
    data = payload
    a, b = data["a"], data["b"]
    dot = sum(x*y for x,y in zip(a,b))
    na = math.sqrt(sum(x*x for x in a)); nb = math.sqrt(sum(y*y for y in b))
    c = max(-1.0, min(1.0, dot/(na*nb)))
    return round(math.degrees(math.acos(c)), 4)
