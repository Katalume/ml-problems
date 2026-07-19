
def solve(payload):
    data = payload
    d = [abs(x-y) for x,y in zip(data["a"], data["b"])]
    return {"manhattan": round(sum(d),4), "chebyshev": round(max(d),4)}
