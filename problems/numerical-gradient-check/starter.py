
def gradient_check(A, b, x):
    # TODO: f(x) = 0.5 x^T A x + b.x; central differences with h = 1e-5;
    # analytic gradient A x + b.
    return {"numerical": [], "analytical": [], "max_diff": 0.0}

def solve(payload):
    data = payload
    return gradient_check(data["A"], data["b"], data["x"])
