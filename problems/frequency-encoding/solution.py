import collections

def solve(payload):
    data = payload
    v = data["values"]; n = len(v)
    from collections import Counter
    c = Counter(v)
    return [round(c[x]/n, 4) for x in v]
