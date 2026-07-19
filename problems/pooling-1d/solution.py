
def solve(payload):
    data = payload
    x, k, s = data["x"], data["k"], data["stride"]
    mx, av = [], []
    i = 0
    while i + k <= len(x):
        win = x[i:i+k]
        mx.append(round(max(win), 4)); av.append(round(sum(win)/k, 4))
        i += s
    return {"max": mx, "avg": av}
