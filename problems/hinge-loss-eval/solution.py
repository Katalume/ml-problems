
def solve(payload):
    data = payload
    hs, sq, viol = 0.0, 0.0, 0
    for t, s in zip(data["y_true"], data["scores"]):
        m = t*s
        h = max(0.0, 1 - m)
        hs += h; sq += h*h
        if m < 1: viol += 1
    n = len(data["y_true"])
    return {"hinge": round(hs/n,4), "squared_hinge": round(sq/n,4), "violations": viol}
