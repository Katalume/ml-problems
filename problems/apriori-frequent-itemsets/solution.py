from collections import Counter
from itertools import combinations

def apriori(transactions, min_support):
    tx = [set(t) for t in transactions]
    counts = Counter()
    for t in tx:
        for item in t:
            counts[(item,)] += 1
    frequent = {k: v for k, v in counts.items() if v >= min_support}
    results = sorted(frequent.items())
    prev = sorted(frequent)
    while prev:
        prev_set = set(prev)
        candidates = set()
        for a_i in range(len(prev)):
            for b_i in range(a_i + 1, len(prev)):
                a, b = prev[a_i], prev[b_i]
                if a[:-1] == b[:-1]:
                    cand = tuple(sorted(set(a) | set(b)))
                    if all(tuple(sorted(sub)) in prev_set
                           for sub in combinations(cand, len(cand) - 1)):
                        candidates.add(cand)
        level = {}
        for cand in candidates:
            cs = set(cand)
            support = sum(1 for t in tx if cs <= t)
            if support >= min_support:
                level[cand] = support
        results.extend(sorted(level.items()))
        prev = sorted(level)
    return [{"items": list(items), "support": support} for items, support in results]

def solve(payload):
    data = payload
    return apriori(data["transactions"], data["min_support"])
