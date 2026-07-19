import random
import collections

def solve(payload):
    data = payload
    from collections import defaultdict
    groups = defaultdict(list)
    for i, c in enumerate(data["y"]): groups[c].append(i)
    m = min(len(v) for v in groups.values())
    rng = random.Random(data["seed"])
    kept = []
    per = {}
    for c in sorted(groups):
        idx = groups[c]
        chosen = idx if len(idx) <= m else rng.sample(idx, m)
        kept.extend(chosen); per[str(c)] = len(chosen)
    return {"kept": sorted(kept), "per_class": per}
