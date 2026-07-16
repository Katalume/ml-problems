import math
from collections import defaultdict

def stratified(y, test_ratio):
    groups = defaultdict(list)
    for i, c in enumerate(y):
        groups[c].append(i)
    train, test = [], []
    for c in sorted(groups):
        idxs = groups[c]
        n_test = max(1, math.floor(len(idxs) * test_ratio))
        train.extend(idxs[:-n_test])
        test.extend(idxs[-n_test:])
    return {"train_idx": sorted(train), "test_idx": sorted(test)}

def solve(payload):
    data = payload
    return stratified(data["y"], data["test_ratio"])
