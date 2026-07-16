
def stationary(P, iterations):
    n = len(P)
    pi = [1.0 / n] * n
    for _ in range(iterations):
        pi = [sum(pi[i] * P[i][j] for i in range(n)) for j in range(n)]
    return [round(v, 4) for v in pi]

def solve(payload):
    data = payload
    return stationary(data["P"], data["iterations"])
