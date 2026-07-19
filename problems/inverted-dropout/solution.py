import random

def solve(payload):
    data = payload
    rng = random.Random(data["seed"])
    out, mask = [], []
    for v in data["x"]:
        u = rng.random()
        if u < data["p"]:
            out.append(0.0); mask.append(0)
        else:
            out.append(round(v/(1-data["p"]), 4)); mask.append(1)
    return {"out": out, "mask": mask}
