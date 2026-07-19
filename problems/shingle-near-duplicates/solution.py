import re

def solve(payload):
    data = payload
    sets = []
    for doc in data["docs"]:
        toks = re.findall(r"[a-z0-9]+", doc.lower())
        sets.append({tuple(toks[i:i+data["k"]]) for i in range(len(toks)-data["k"]+1)})
    out = []
    for i in range(len(sets)):
        for j in range(i+1, len(sets)):
            u = sets[i] | sets[j]
            sim = len(sets[i] & sets[j])/len(u) if u else 0.0
            if sim >= data["threshold"]:
                out.append([i, j])
    return out
