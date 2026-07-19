import math

def solve(payload):
    data = payload
    X = data["X"]; n, d = len(X), len(X[0])
    mu = [sum(r[j] for r in X)/n for j in range(d)]
    var = [sum((r[j]-mu[j])**2 for r in X)/n for j in range(d)]
    out = [[round(data["gamma"][j]*((X[i][j]-mu[j])/math.sqrt(var[j]+1e-5))+data["beta"][j], 4)
            for j in range(d)] for i in range(n)]
    return {"out": out, "mean": [round(v,4) for v in mu], "var": [round(v,4) for v in var]}
