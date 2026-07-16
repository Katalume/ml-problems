
def pagerank(links, damping, iterations):
    # TODO: damped power iteration with dangling mass spread uniformly;
    # double-buffer each round; round to 4 decimals at the end.
    n = len(links)
    return [round(1.0 / n, 4)] * n

def solve(payload):
    data = payload
    return pagerank(data["links"], data["damping"], data["iterations"])
