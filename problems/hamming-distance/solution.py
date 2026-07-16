
def hamming(a, b):
    d = sum(1 for x, y in zip(a, b) if x != y)
    return {"distance": d, "normalized": round(d / len(a), 4)}

def solve(payload):
    data = payload
    return hamming(data["a"], data["b"])
