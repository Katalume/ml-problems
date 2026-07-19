import math
import collections

def solve(payload):
    data = payload
    Xt, yt = data["X_train"], data["y_train"]
    from collections import Counter
    def majority(labels):
        c = Counter(labels)
        best = max(c.values())
        return min(l for l, n in c.items() if n == best)
    glob = majority(yt)
    out = []
    for q in data["X_test"]:
        near = [yt[i] for i, x in enumerate(Xt) if math.dist(q, x) <= data["radius"]]
        out.append(majority(near) if near else glob)
    return out
