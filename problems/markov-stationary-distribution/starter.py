
def stationary(P, iterations):
    # TODO: pi <- pi P, repeated; start uniform; round at the end.
    n = len(P)
    return [round(1.0 / n, 4)] * n

def solve(payload):
    data = payload
    return stationary(data["P"], data["iterations"])
