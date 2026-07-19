import math
import re
import collections

def solve(payload):
    data = payload
    import_re = re
    docs = [import_re.findall(r"[a-z0-9]+", d.lower()) for d in data["docs"]]
    q = list(dict.fromkeys(import_re.findall(r"[a-z0-9]+", data["query"].lower())))
    N = len(docs)
    avgdl = sum(len(d) for d in docs)/N if N else 0
    k1, bb = 1.5, 0.75
    from collections import Counter
    dfs = Counter()
    for d in docs:
        for t in set(d): dfs[t] += 1
    scores = []
    for d in docs:
        tf = Counter(d)
        s = 0.0
        for t in q:
            if tf[t] == 0: continue
            idf = math.log((N - dfs[t] + 0.5)/(dfs[t] + 0.5) + 1)
            denom = tf[t] + k1*(1 - bb + bb*len(d)/avgdl)
            s += idf * tf[t]*(k1+1)/denom
        scores.append(s)
    order = sorted(range(N), key=lambda i: (-round(scores[i], 6), i))
    return {"ranking": order, "scores": [round(v,4) for v in scores]}
