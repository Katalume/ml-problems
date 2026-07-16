
def kfold(n, k):
    base, extra = divmod(n, k)
    folds, start = [], 0
    for i in range(k):
        size = base + (1 if i < extra else 0)
        folds.append(list(range(start, start + size)))
        start += size
    out = []
    for i in range(k):
        test = folds[i]
        train = [idx for j, f in enumerate(folds) if j != i for idx in f]
        out.append({"train": train, "test": test})
    return out

def solve(payload):
    data = payload
    return kfold(data["n"], data["k"])
