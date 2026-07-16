import math

def gaussian(x, m, v):
    return math.exp(-((x - m) ** 2) / (2 * v)) / math.sqrt(2 * math.pi * v)

def em(x, mu, var, pi, iterations):
    n = len(x)
    mu, var, pi = list(mu), list(var), list(pi)
    for _ in range(iterations):
        r = []
        for xi in x:
            p0 = pi[0] * gaussian(xi, mu[0], var[0])
            p1 = pi[1] * gaussian(xi, mu[1], var[1])
            r.append(p1 / (p0 + p1))
        for k, weights in enumerate(([1 - ri for ri in r], r)):
            nk = sum(weights)
            mu[k] = sum(w * xi for w, xi in zip(weights, x)) / nk
            var[k] = max(sum(w * (xi - mu[k]) ** 2 for w, xi in zip(weights, x)) / nk, 1e-6)
            pi[k] = nk / n
    return {"mu": [round(v, 4) for v in mu],
            "var": [round(v, 4) for v in var],
            "pi": [round(v, 4) for v in pi]}

def solve(payload):
    data = payload
    return em(data["x"], data["mu"], data["var"], data["pi"], data["iterations"])
