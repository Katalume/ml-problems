
def em(x, mu, var, pi, iterations):
    # TODO: soft E-step responsibilities, M-step with NEW-mean variances
    # floored at 1e-6.
    return {"mu": mu, "var": var, "pi": pi}

def solve(payload):
    data = payload
    return em(data["x"], data["mu"], data["var"], data["pi"], data["iterations"])
