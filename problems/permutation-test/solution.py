import random

def solve(payload):
    data = payload
    a, b = data["a"], data["b"]
    obs = sum(a)/len(a) - sum(b)/len(b)
    pool = a + b
    rng = random.Random(data["seed"])
    count = 0
    for _ in range(data["n_perm"]):
        rng.shuffle(pool)
        da = sum(pool[:len(a)])/len(a) - sum(pool[len(a):])/len(b)
        if abs(da) >= abs(obs): count += 1
    return {"observed": round(obs,4), "p_value": round(count/data["n_perm"],4)}
