import math

def predict(X_train, y_train, X_test, k):
    preds = []
    for q in X_test:
        dists = sorted(
            (math.dist(q, x), i) for i, x in enumerate(X_train)
        )
        votes = {}
        for _, i in dists[:k]:
            votes[y_train[i]] = votes.get(y_train[i], 0) + 1
        best = max(votes.items(), key=lambda kv: (kv[1], -kv[0]))
        preds.append(best[0])
    return preds

def solve(payload):
    data = payload
    return predict(data["X_train"], data["y_train"], data["X_test"], data["k"])
