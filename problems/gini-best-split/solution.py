import json
import sys
from collections import Counter

def gini(counts, total):
    if total == 0:
        return 0.0
    return 1.0 - sum((c / total) ** 2 for c in counts.values())

def best_split(values, labels):
    pairs = sorted(zip(values, labels))
    n = len(pairs)
    right = Counter(lab for _, lab in pairs)
    left = Counter()
    best_t, best_g = None, float("inf")
    i = 0
    while i < n - 1:
        v = pairs[i][0]
        while i < n and pairs[i][0] == v:
            left[pairs[i][1]] += 1
            right[pairs[i][1]] -= 1
            if right[pairs[i][1]] == 0:
                del right[pairs[i][1]]
            i += 1
        if i == n:
            break
        t = (v + pairs[i][0]) / 2.0
        nl = sum(left.values())
        score = (nl / n) * gini(left, nl) + ((n - nl) / n) * gini(right, n - nl)
        if score < best_g - 1e-12:
            best_g, best_t = score, t
    return {"threshold": round(best_t, 4), "gini": round(best_g, 4)}

data = json.loads(sys.stdin.read())
print(json.dumps(best_split(data["values"], data["labels"])))
