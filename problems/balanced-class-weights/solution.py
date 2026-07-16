from collections import Counter

def class_weights(labels):
    n = len(labels)
    counts = Counter(labels)
    k = len(counts)
    return {str(c): round(n / (k * counts[c]), 4) for c in sorted(counts)}

def solve(payload):
    data = payload
    return class_weights(data["labels"])
