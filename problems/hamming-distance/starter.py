
def hamming(a, b):
    # TODO: mismatch count + count/len rounded to 4 decimals.
    return {"distance": 0, "normalized": 0.0}

def solve(payload):
    data = payload
    return hamming(data["a"], data["b"])
