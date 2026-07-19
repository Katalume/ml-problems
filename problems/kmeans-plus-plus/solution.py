import random

def solve(payload):
    data = payload
    X = data["X"]; n = len(X)
    rng = random.Random(data["seed"])
    centers = [rng.randrange(n)]
    while len(centers) < data["k"]:
        D2 = []
        for i in range(n):
            D2.append(min(sum((a-b)**2 for a, b in zip(X[i], X[c])) for c in centers))
        r = rng.random() * sum(D2)
        cum = 0.0
        pick = n - 1
        for i in range(n):
            cum += D2[i]
            if cum > r:
                pick = i; break
        centers.append(pick)
    return centers
