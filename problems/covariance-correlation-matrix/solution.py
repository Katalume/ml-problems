import math

def cov_corr(X):
    n, d = len(X), len(X[0])
    means = [sum(row[j] for row in X) / n for j in range(d)]
    Xc = [[row[j] - means[j] for j in range(d)] for row in X]
    cov = [[sum(Xc[i][a] * Xc[i][b] for i in range(n)) / (n - 1)
            for b in range(d)] for a in range(d)]
    stds = [math.sqrt(cov[a][a]) for a in range(d)]
    corr = [[cov[a][b] / (stds[a] * stds[b]) for b in range(d)] for a in range(d)]
    return {"cov": [[round(v, 4) for v in r] for r in cov],
            "corr": [[round(v, 4) for v in r] for r in corr]}

def solve(payload):
    data = payload
    return cov_corr(data["X"])
