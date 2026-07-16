import math

def stable_sigmoid(v):
    if v >= 0:
        return 1.0 / (1.0 + math.exp(-v))
    e = math.exp(v)
    return e / (1.0 + e)

def activations(x):
    return {
        "relu": [round(max(0.0, v), 4) for v in x],
        "sigmoid": [round(stable_sigmoid(v), 4) for v in x],
        "tanh": [round(math.tanh(v), 4) for v in x],
    }

def solve(payload):
    data = payload
    return activations(data["x"])
