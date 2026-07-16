
def poly2(X):
    out = []
    for row in X:
        d = len(row)
        feats = [1.0] + [float(v) for v in row]
        for i in range(d):
            for j in range(i, d):
                feats.append(row[i] * row[j])
        out.append([round(v, 4) for v in feats])
    return out

def solve(payload):
    data = payload
    return poly2(data["X"])
