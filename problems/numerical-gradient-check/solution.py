
def gradient_check(A, b, x):
    d = len(x)

    def f(v):
        quad = sum(v[i] * A[i][j] * v[j] for i in range(d) for j in range(d))
        return 0.5 * quad + sum(b[i] * v[i] for i in range(d))

    h = 1e-5
    numerical = []
    for i in range(d):
        xp = list(x); xp[i] += h
        xm = list(x); xm[i] -= h
        numerical.append((f(xp) - f(xm)) / (2 * h))
    analytical = [sum(A[i][j] * x[j] for j in range(d)) + b[i] for i in range(d)]
    max_diff = max(abs(n - a) for n, a in zip(numerical, analytical))
    return {"numerical": [round(v, 4) for v in numerical],
            "analytical": [round(v, 4) for v in analytical],
            "max_diff": round(max_diff, 6)}

def solve(payload):
    data = payload
    return gradient_check(data["A"], data["b"], data["x"])
