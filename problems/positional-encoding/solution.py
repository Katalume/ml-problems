import math

def solve(payload):
    data = payload
    n, d = data["n_pos"], data["d_model"]
    out = []
    for pos in range(n):
        row = []
        for i in range(0, d, 2):
            f = 10000 ** (i / d)
            row.append(round(math.sin(pos/f), 4))
            row.append(round(math.cos(pos/f), 4))
        out.append(row)
    return out
