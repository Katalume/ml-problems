
def majority(labels):
    ones = sum(labels)
    zeros = len(labels) - ones
    return 1 if ones > zeros else 0

def stump(X_train, y_train, X_test):
    n, d = len(X_train), len(X_train[0])
    best = None  # (error, feature, threshold, left, right)
    for f in range(d):
        vals = sorted(set(x[f] for x in X_train))
        for a, b in zip(vals, vals[1:]):
            t = (a + b) / 2.0
            left_labels = [y for x, y in zip(X_train, y_train) if x[f] <= t]
            right_labels = [y for x, y in zip(X_train, y_train) if x[f] > t]
            l, r = majority(left_labels), majority(right_labels)
            err = sum(1 for x, y in zip(X_train, y_train)
                      if (l if x[f] <= t else r) != y)
            key = (err, f, t)
            if best is None or key < best[0]:
                best = (key, l, r)
    (err, f, t), l, r = best
    preds = [l if x[f] <= t else r for x in X_test]
    return {"feature": f, "threshold": round(t, 4), "left": l, "right": r, "preds": preds}

def solve(payload):
    data = payload
    return stump(data["X_train"], data["y_train"], data["X_test"])
