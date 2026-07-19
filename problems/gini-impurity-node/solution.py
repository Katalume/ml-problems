import math
import collections

def solve(payload):
    data = payload
    from collections import Counter
    c = Counter(data["labels"]); n = len(data["labels"])
    gini = 1 - sum((v/n)**2 for v in c.values())
    ent = -sum((v/n)*math.log2(v/n) for v in c.values())
    return {"gini": round(gini,4), "entropy": round(ent,4)}
