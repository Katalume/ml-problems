import math

def forward(W1, b1, W2, b2, X):
    probs, preds = [], []
    h, k = len(W1), len(W2)
    for x in X:
        hidden = [max(0.0, sum(W1[j][i] * x[i] for i in range(len(x))) + b1[j])
                  for j in range(h)]
        logits = [sum(W2[c][j] * hidden[j] for j in range(h)) + b2[c]
                  for c in range(k)]
        m = max(logits)
        exps = [math.exp(v - m) for v in logits]
        s = sum(exps)
        p = [e / s for e in exps]
        best = 0
        for c in range(1, k):
            if p[c] > p[best]:
                best = c
        probs.append([round(v, 4) for v in p])
        preds.append(best)
    return {"probs": probs, "preds": preds}

def solve(payload):
    data = payload
    return forward(data["W1"], data["b1"], data["W2"], data["b2"], data["X"])
