
def solve(payload):
    data = payload
    a, b = data["a"], data["b"]
    k = sum(x*y for x,y in zip(a,b)) / sum(y*y for y in b)
    return {"scalar": round(k,4), "vector": [round(k*y,4) for y in b]}
