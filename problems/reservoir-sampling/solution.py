import random

def solve(payload):
    data = payload
    rng = random.Random(data["seed"])
    res = []
    for i, item in enumerate(data["stream"]):
        if i < data["k"]:
            res.append(item)
        else:
            j = rng.randrange(i+1)
            if j < data["k"]:
                res[j] = item
    return res
