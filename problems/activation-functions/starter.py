
def activations(x):
    # TODO: elementwise relu / stable sigmoid / tanh, rounded to 4 decimals.
    return {"relu": [], "sigmoid": [], "tanh": []}

def solve(payload):
    data = payload
    return activations(data["x"])
