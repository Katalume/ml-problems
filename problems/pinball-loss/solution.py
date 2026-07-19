
def solve(payload):
    data = payload
    out = []
    for q, ps in zip(data["quantiles"], data["preds"]):
        tot = 0.0
        for yv, p in zip(data["y_true"], ps):
            tot += q*(yv-p) if yv >= p else (1-q)*(p-yv)
        out.append(round(tot/len(data["y_true"]), 4))
    return out
