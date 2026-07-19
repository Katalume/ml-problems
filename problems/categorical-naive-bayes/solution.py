import math
import collections

def solve(payload):
    data = payload
    Xt, yt = data["X_train"], data["y_train"]
    classes = sorted(set(yt)); d = len(Xt[0]); n = len(Xt)
    from collections import Counter, defaultdict
    nc = Counter(yt)
    vocab = [set() for _ in range(d)]
    cnt = defaultdict(int)
    for row, c in zip(Xt, yt):
        for j, v in enumerate(row):
            vocab[j].add(v); cnt[(j, c, v)] += 1
    V = [len(s) for s in vocab]
    preds = []
    for row in data["X_test"]:
        best, bs = None, None
        for c in classes:
            s = math.log(nc[c]/n)
            for j, v in enumerate(row):
                s += math.log((cnt[(j, c, v)]+1)/(nc[c]+V[j]))
            if bs is None or s > bs:
                best, bs = c, s
        preds.append(best)
    return preds
