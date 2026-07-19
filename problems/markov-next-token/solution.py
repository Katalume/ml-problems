import collections

def solve(payload):
    data = payload
    from collections import Counter, defaultdict
    toks = data["tokens"]
    succ = defaultdict(Counter)
    for a, b in zip(toks, toks[1:]):
        succ[a][b] += 1
    corpus = Counter(toks)
    def best(counter):
        top = max(counter.values())
        return min(t for t, c in counter.items() if c == top)
    fallback = best(corpus)
    out = []
    for q in data["queries"]:
        out.append(best(succ[q]) if q in succ and succ[q] else fallback)
    return out
