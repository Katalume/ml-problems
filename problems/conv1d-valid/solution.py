
def solve(payload):
    data = payload
    x, w = data["x"], data["w"]
    k, s = len(w), data["stride"]
    out = []
    i = 0
    while i + k <= len(x):
        out.append(round(sum(x[i+j]*w[j] for j in range(k)) + data["bias"], 4))
        i += s
    return out
