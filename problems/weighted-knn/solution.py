import math

def solve(payload):
    data = payload
    Xt, yt = data["X_train"], data["y_train"]
    out = []
    for q in data["X_test"]:
        order = sorted((math.dist(q, x), i) for i, x in enumerate(Xt))[:data["k"]]
        votes = {}
        for d, i in order:
            votes[yt[i]] = votes.get(yt[i], 0.0) + 1.0/(d + 1e-9)
        best = max(votes.items(), key=lambda kv: (kv[1], -kv[0]))
        out.append(best[0])
    return out
