import random

def solve(payload):
    data = payload
    X, y = data["X"], data["y"]; n = len(X); d = len(X[0])
    rng = random.Random(data["seed"])
    def majority(lab):
        return 1 if sum(lab) > len(lab)-sum(lab) else 0
    def fit(rows, labels):
        best = None
        for f in range(d):
            vals = sorted(set(r[f] for r in rows))
            for a, b in zip(vals, vals[1:]):
                t = (a+b)/2
                ll = [labels[i] for i in range(len(rows)) if rows[i][f] <= t]
                rl = [labels[i] for i in range(len(rows)) if rows[i][f] > t]
                lm, rm = majority(ll), majority(rl)
                err = sum(1 for i in range(len(rows))
                          if (lm if rows[i][f] <= t else rm) != labels[i])
                key = (err, f, t)
                if best is None or key < best[0]:
                    best = (key, f, t, lm, rm)
        if best is None:
            m = majority(labels)
            return (0, float("inf"), m, m)
        _, f, t, lm, rm = best
        return (f, t, lm, rm)
    stumps = []
    for _ in range(data["T"]):
        idx = [rng.randrange(n) for _ in range(n)]
        stumps.append(fit([X[i] for i in idx], [y[i] for i in idx]))
    preds = []
    for x in data["X_test"]:
        votes = sum((lm if x[f] <= t else rm) for f, t, lm, rm in stumps)
        preds.append(1 if votes > data["T"] - votes else 0)
    return preds
