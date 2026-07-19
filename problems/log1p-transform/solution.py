import math

def solve(payload):
    data = payload
    return [round(math.copysign(math.log1p(abs(x)), x), 4) for x in data["values"]]
