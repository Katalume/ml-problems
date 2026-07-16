from collections import Counter

def chi2_select(X, y, top_k):
    n, d = len(X), len(X[0])
    class_counts = Counter(y)
    classes = sorted(class_counts)
    scores = []
    for f in range(d):
        present = sum(X[i][f] for i in range(n))
        obs = Counter()
        for i in range(n):
            if X[i][f] == 1:
                obs[y[i]] += 1
        chi2 = 0.0
        for c in classes:
            exp = present * class_counts[c] / n
            if exp > 0:
                chi2 += (obs[c] - exp) ** 2 / exp
        scores.append(chi2)
    order = sorted(range(d), key=lambda f: (-scores[f], f))[:top_k]
    return {"selected": order, "scores": [round(scores[f], 4) for f in order]}

def solve(payload):
    data = payload
    return chi2_select(data["X"], data["y"], data["top_k"])
