import re
import collections

def solve(payload):
    data = payload
    words = re.findall(r"[a-z0-9]+", data["text"].lower())
    from collections import Counter
    c = Counter(words)
    ranked = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))
    return [[w, n] for w, n in ranked[:data["k"]]]
