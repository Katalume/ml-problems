import json
import math
import sys

def predict(X_train, y_train, X_test):
    n, d = len(X_train), len(X_train[0])
    classes = sorted(set(y_train))
    stats = {}
    for c in classes:
        rows = [X_train[i] for i in range(n) if y_train[i] == c]
        means = [sum(r[j] for r in rows) / len(rows) for j in range(d)]
        varis = [max(sum((r[j] - means[j]) ** 2 for r in rows) / len(rows), 1e-9)
                 for j in range(d)]
        stats[c] = (math.log(len(rows) / n), means, varis)

    preds = []
    for x in X_test:
        best_c, best_s = None, -math.inf
        for c in classes:
            prior, means, varis = stats[c]
            s = prior + sum(
                -0.5 * math.log(2 * math.pi * varis[j])
                - (x[j] - means[j]) ** 2 / (2 * varis[j])
                for j in range(d)
            )
            if s > best_s:
                best_c, best_s = c, s
        preds.append(best_c)
    return preds

data = json.loads(sys.stdin.read())
print(json.dumps(predict(data["X_train"], data["y_train"], data["X_test"])))
