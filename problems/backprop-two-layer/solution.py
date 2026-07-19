import math

def solve(payload):
    data = payload
    X, y = data["X"], data["y"]
    W1, b1, W2, b2 = data["W1"], data["b1"], data["W2"], data["b2"]
    hd, d = len(W1), len(W1[0]); n = len(X)
    dW2 = [0.0]*hd; db2 = 0.0
    dW1 = [[0.0]*d for _ in range(hd)]; db1 = [0.0]*hd
    for x, t in zip(X, y):
        z1 = [sum(W1[j][k]*x[k] for k in range(d)) + b1[j] for j in range(hd)]
        h = [1/(1+math.exp(-v)) for v in z1]
        yhat = sum(W2[j]*h[j] for j in range(hd)) + b2
        dy = 2*(yhat - t)
        for j in range(hd):
            dW2[j] += dy*h[j]
            dz1 = dy*W2[j]*h[j]*(1-h[j])
            db1[j] += dz1
            for k in range(d):
                dW1[j][k] += dz1*x[k]
        db2 += dy
    return {"dW2": [round(v/n,6) for v in dW2], "db2": round(db2/n,6),
            "dW1": [[round(v/n,6) for v in row] for row in dW1],
            "db1": [round(v/n,6) for v in db1]}
