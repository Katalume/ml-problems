import math

def solve(payload):
    data = payload
    X, y, k = data["X"], data["y"], data["num_classes"]
    n, d = len(X), len(X[0])
    W = [[0.0]*d for _ in range(k)]; b = [0.0]*k
    def probs(x):
        z = [sum(W[c][j]*x[j] for j in range(d)) + b[c] for c in range(k)]
        m = max(z); e = [math.exp(v-m) for v in z]; s = sum(e)
        return [v/s for v in e]
    for _ in range(data["epochs"]):
        gW = [[0.0]*d for _ in range(k)]; gb = [0.0]*k
        for x, t in zip(X, y):
            p = probs(x)
            for c in range(k):
                err = p[c] - (1.0 if t == c else 0.0)
                for j in range(d): gW[c][j] += err*x[j]
                gb[c] += err
        for c in range(k):
            for j in range(d): W[c][j] -= data["lr"]*gW[c][j]/n
            b[c] -= data["lr"]*gb[c]/n
    preds = []
    for x in X:
        p = probs(x)
        best = 0
        for c in range(1, k):
            if p[c] > p[best]: best = c
        preds.append(best)
    return {"preds": preds, "b": [round(v,4) for v in b]}
