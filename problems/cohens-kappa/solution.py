import collections

def solve(payload):
    data = payload
    a, b = data["rater_a"], data["rater_b"]; n = len(a)
    po = sum(1 for x,y in zip(a,b) if x==y)/n
    from collections import Counter
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[l]/n)*(cb[l]/n) for l in set(ca)|set(cb))
    return 1.0 if abs(1-pe) < 1e-12 else round((po-pe)/(1-pe), 4)
