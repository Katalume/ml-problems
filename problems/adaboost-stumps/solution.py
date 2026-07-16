import math

def adaboost(X, y, rounds):
    n, d = len(X), len(X[0])
    w = [1.0 / n] * n
    stumps, alphas = [], []
    for _ in range(rounds):
        best = None  # ((error, f, t, polarity_rank), f, t, polarity)
        for f in range(d):
            vals = sorted(set(x[f] for x in X))
            for a, b in zip(vals, vals[1:]):
                t = (a + b) / 2.0
                for rank, polarity in enumerate((1, -1)):
                    err = sum(w[i] for i in range(n)
                              if (polarity if X[i][f] > t else -polarity) != y[i])
                    key = (err, f, t, rank)
                    if best is None or key < best[0]:
                        best = (key, f, t, polarity)
        (err, _, _, _), f, t, polarity = best
        alpha = 0.5 * math.log((1 - err + 1e-12) / (err + 1e-12))
        stumps.append((f, t, polarity))
        alphas.append(alpha)
        for i in range(n):
            h = polarity if X[i][f] > t else -polarity
            w[i] *= math.exp(-alpha * y[i] * h)
        total = sum(w)
        w = [v / total for v in w]
    preds = []
    for x in X:
        score = sum(a * (p if x[f] > t else -p) for a, (f, t, p) in zip(alphas, stumps))
        preds.append(1 if score >= 0 else -1)
    return {"alphas": [round(a, 4) for a in alphas], "preds": preds}

def solve(payload):
    data = payload
    return adaboost(data["X"], data["y"], data["rounds"])
