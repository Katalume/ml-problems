import math
from collections import Counter

def entropy(labels):
    n = len(labels)
    h = 0.0
    for c in Counter(labels).values():
        p = c / n
        h -= p * math.log2(p)
    return round(h, 4)

def solve(payload):
    data = payload
    return entropy(data["labels"])
