import collections

def solve(payload):
    data = payload
    v = sorted(data["values"])
    n = len(v)
    med = v[n//2] if n % 2 else (v[n//2-1]+v[n//2])/2
    from collections import Counter
    c = Counter(v)
    best = max(c.values())
    mode = min(k for k, cnt in c.items() if cnt == best)
    return {"median": round(float(med), 4), "mode": mode}
