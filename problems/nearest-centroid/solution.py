import math

def solve(payload):
    data = payload
    Xt, yt = data["X_train"], data["y_train"]
    labels = sorted(set(yt))
    cent = {}
    for c in labels:
        rows = [Xt[i] for i in range(len(Xt)) if yt[i] == c]
        cent[c] = [sum(r[j] for r in rows)/len(rows) for j in range(len(rows[0]))]
    preds = []
    for q in data["X_test"]:
        best, bd = None, None
        for c in labels:
            d = math.dist(q, cent[c])
            if bd is None or d < bd:
                best, bd = c, d
        preds.append(best)
    return {"centroids": {str(c): [round(v,4) for v in cent[c]] for c in labels}, "preds": preds}
