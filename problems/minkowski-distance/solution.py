
def solve(payload):
    data = payload
    s = sum(abs(x-y)**data["p"] for x,y in zip(data["a"], data["b"]))
    return round(s ** (1/data["p"]), 4)
